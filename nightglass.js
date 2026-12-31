/* NightGlas 0.2 – optionale Slot-Belegung in der lokalen Harmony-NG-Weboberfläche. */
(()=>{
"use strict";
const launch=document.createElement("button"), dialog=document.createElement("dialog");
const de=navigator.language.startsWith("de"), t=(a,b)=>de?a:b;
launch.textContent="NightGlas · β 0.2";
launch.style.cssText="margin-right:auto;min-height:48px;flex-shrink:0;background:#082339;color:#acf4ff;border:1px solid #4386a8;border-radius:22px;padding:10px 16px;cursor:pointer";
document.body.append(dialog);
function slot(){return location.hash.match(/^#\/settings\/remotes\/(\d+)(?:[/?]|$)/)?.[1]}
// Die App baut die Leiste beim Wechsel des Slots neu auf.
function dock(){
 const bar=slot()&&document.querySelector("#app .save-bar");
 if(!bar){launch.remove();return}
 if(launch.parentNode!==bar)bar.prepend(launch)
}
new MutationObserver(dock).observe(document.getElementById("app"),{childList:true,subtree:true});
function route(){dock();if(dialog.open)dialog.close()}
window.addEventListener("hashchange",route);route();
dialog.style.cssText="margin:auto;width:min(760px,94vw);max-height:86vh;background:#081421;color:#e5f5ff;padding:18px;border:1px solid #44718b;border-radius:18px;overflow:auto";
const css=document.createElement("style");
dialog.id="nightglass-editor";
css.textContent="#nightglass-editor :is(input,select,button){border:1px solid #3c617b;padding:8px;color:#edfbff;background:#122a40;border-radius:8px;max-width:100%;margin:3px}#nightglass-editor button{cursor:pointer;color:#65efff}#nightglass-editor summary{cursor:pointer;padding:12px 4px;border-top:1px solid #32536a}#nightglass-editor label{display:inline-flex;flex-direction:column;margin:4px;font-size:13px}#nightglass-editor footer{position:sticky;bottom:0;background:#081421;padding:10px 0}#nightglass-editor::backdrop{background:#000a}";
document.head.append(css);
function el(parent,tag,text){const a=document.createElement(tag);a.textContent=text||"";parent.append(a);return a}
function field(parent,title,value,options){
 const a=el(el(parent,"label",title),options?"select":"input");
 if(options)for(const [v,l] of options)el(a,"option",l).value=v;
 a.value=value;return a
}
// Den aktiven Hub-Client der Web-App 4.1.3 verwenden.
async function request(path,data){
 const {Ea:client}=await import("./shared-Bu4fWcWg.js");
 return data?client.post("/api/"+path,data):client.get("/api/"+path)
}
const kinds=[["D",t("Gerät","Device")],["R",t("Raum","Room")],["G",t("Gruppe","Group")],["C",t("Untergerät","Child")],["X",t("Ausblenden","Hide")]];
launch.onclick=async()=>{
 const id=slot();if(!id)return;
 dialog.replaceChildren();dialog.showModal();
 const close=el(dialog,"button",t("Schließen","Close"));close.style.float="right";close.onclick=()=>dialog.close();
 el(dialog,"h2","NightGlas · Slot "+id);
 const status=el(dialog,"p",t("Lade Belegung …","Loading …"));
 try{
 const get=()=>request("rf-mapping?slot="+id), map=await get(), inv=await request("inventory");
 const devices=(inv.devices||inv).filter(x=>x.id!=null), rows=new Map();
 if(!map.devices||!devices.length)throw Error(t("Zuerst Geräte und Slot einrichten.","Configure devices and slot first."));
 status.textContent=t("Klicke auf ein Gerät. Kleine Nummern erscheinen zuerst. Speichere vorher offene Änderungen in anderen Ansichten.","Open a device. Lower numbers appear first. Save pending changes in other views first.");
 const profile=map.nachtglas2||{};
 // Die Titel reisen als optionaler Anhang der Geräteeinträge mit dem Slot.
 const encoded=Object.values(profile).find(v=>typeof v==="string"&&v.includes("|!|"));
 const titles=encoded?.split("|").slice(6,8)||[];
 el(dialog,"h3",t("Seitentitel","Page titles"));
 const roomTitle=field(dialog,t("Räume","Rooms"),titles[0]||"");
 const deviceTitle=field(dialog,t("Geräte","Devices"),titles[1]||"");
 roomTitle.placeholder=t("Räume","Rooms");deviceTitle.placeholder=t("Geräte","Devices");
 for(const input of [roomTitle,deviceTitle])input.maxLength=14;
 el(dialog,"p",t("Leer für Standardtitel. Kurze Namen passen am besten.","Leave blank for default titles. Short names fit best."));
 for(const dev of devices){
  const key=String(dev.id), original=profile[key]||"", [k,rank,title,param,second]=original.split("|");
  const box=el(dialog,"details"), caption=el(box,"summary");
  const type=field(box,t("Anzeige","Display"),k||"D",kinds);
  const order=field(box,t("Reihenfolge","Order"),rank||"999");order.type="number";order.min=0;order.max=999;order.style.width="6em";
  const label=field(box,t("Anzeigename","Label"),title||"");label.placeholder=dev.name;
  const parent=field(box,t("Übergeordnete Gruppe","Parent group"),k==="C"?param:"",[["","–"],...devices.filter(x=>String(x.id)!==key).map(x=>[String(x.id),x.name])]);
  const split=el(box,"div"),extra=field(split,t("Zweiter Raum (optional)","Second room (optional)"),second||"");
  const cmds=map.devices[key]?.screen_buttons;
  const checks=[];
  if(Array.isArray(cmds)&&cmds.length>1&&cmds.length<=32){
   el(split,"p",t("Markierte Bildschirmtasten gehören zum zweiten Raum.","Checked screen buttons belong to the second room."));
   cmds.forEach((c,j)=>{const a=field(split,c.label||c.command||String(j+1),"");a.type="checkbox";a.checked=k==="R"&&!!(parseInt(param,16)&(1<<j));checks.push(a)});
  }else{extra.disabled=true;el(split,"p",t("Für eine Aufteilung zuerst 2 bis 32 Bildschirmtasten im Slot zuweisen.","Assign 2–32 screen buttons in the slot to split rooms."))}
  function update(){
   caption.textContent=(label.value.trim()||dev.name)+"  ·  "+type.selectedOptions[0].textContent+"  ·  "+order.value;
   parent.parentNode.style.display=type.value==="C"?"inline-flex":"none";split.hidden=type.value!=="R"
  }
  box.oninput=update;update();
  rows.set(key,{type,cmds,dev,make(){
   const role=type.value,n=order.valueAsNumber,alias=label.value.trim(),alt=role==="R"?extra.value.trim():"";
   if(!Number.isInteger(n)||n<0||n>999||/[|\x00-\x1f]/.test(alias+alt))throw Error(dev.name+" · "+t("Name oder Reihenfolge prüfen","Check label or order"));
   let arg="";
   if(role==="C"){
    arg=parent.value;
    if(rows.get(arg)?.type.value!=="G")throw Error(dev.name+" · "+t("Übergeordnete Gruppe wählen","Select a parent group"));
   }
   if(role==="R"){
    const picks=checks.filter(x=>x.checked).length;
    if((alt&&!picks)||(!alt&&picks)||(picks&&picks===checks.length))throw Error(dev.name+" · "+t("Jedem Raum mindestens eine Taste zuweisen","Assign a button to each room"));
    if(picks)arg=(checks.reduce((v,a,i)=>a.checked?v|(1<<i):v,0)>>>0).toString(16);
   }
   if(role==="D"&&n===999&&!alias)return "";
   const entry=[role,n,alias,arg,alt,"!"].join("|");
   if(new TextEncoder().encode(entry).length>=96)throw Error(dev.name+" · "+t("Namen kürzen","Shorten labels"));
   return entry
  }});
 }
 const foot=el(dialog,"footer"),msg=el(foot,"div"),save=el(foot,"button",t("Zuordnung speichern","Save layout"));
 save.onclick=async()=>{
  save.disabled=true;
  try{
   const next={};
   const a=roomTitle.value.trim(),b=deviceTitle.value.trim();
   if(/[|\x00-\x1f]/.test(a+b)||[a,b].some(v=>new TextEncoder().encode(v).length>28))throw Error(t("Seitentitel kürzen und | entfernen","Shorten page titles and remove |"));
   for(const [key,val] of Object.entries(profile))if(!rows.has(key))next[key]=val.split("|").slice(0,6).join("|");
   for(const [key,row] of rows){
    const value=row.make();if(value)next[key]=value;else delete next[key];
   }
   for(const [key,row] of rows)if(row.type.value==="G"){
    const children=Object.values(next).filter(v=>v.startsWith("C|")&&v.split("|")[3]===key).length;
    if(children+(row.cmds||row.dev.commands||[]).length>6)throw Error(row.dev.name+" · "+t("Maximal sechs Tasten und Untergeräte zusammen","Max. six buttons and children combined"));
   }
   if(a||b){
    const tail="|"+a+"|"+b+"|!";
    // Alle sichtbaren Geräte können einzeln in einem Slot synchronisiert sein.
    for(const key of rows.keys()){
     const v=(next[key]||"D|999||||!")+tail;
     if(new TextEncoder().encode(v).length>=96)throw Error(t("Titel oder Gerätenamen kürzen","Shorten titles or device labels"));
     next[key]=v;
    }
   }
   if(id!==slot()||JSON.stringify(await get())!==JSON.stringify(map))throw Error(t("Slot geändert. Neu öffnen.","Slot changed. Reopen."));
   const data={...map,nachtglas2:next};
   if(new TextEncoder().encode(JSON.stringify(data)).length>=262144)throw Error(t("Belegung zu groß","Map too large"));
   const result=await request("rf-mapping-save?slot="+id,data);
   if(result?.ok===false||JSON.stringify((await get()).nachtglas2)!==JSON.stringify(next))throw Error(t("Speicherung prüfen","Check save"));
   msg.textContent=t("Gespeichert. Seite neu laden und über Harmony-NG synchronisieren.","Saved. Reload the page and sync in Harmony-NG.");
   dialog.onclose=()=>location.reload();
  }catch(e){msg.textContent=e.message;save.disabled=false}
 }
 }catch(e){status.textContent=e.message}
};
})();
