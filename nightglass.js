/* NightGlass 0.2 – optionale Slot-Belegung in der lokalen Harmony-NG-Weboberfläche. */
(()=>{
"use strict";
const launch=document.createElement("button"), dialog=document.createElement("dialog");
// Beim Öffnen gilt die aktive Websprache. Benutzerdaten werden nie übersetzt.
const translations={
 "de": {
  "device": "Gerät",
  "room": "Raum",
  "group": "Gruppe",
  "child": "Untergerät",
  "hide": "Ausblenden",
  "close": "Schließen",
  "loading": "Lade Belegung …",
  "configure": "Zuerst Geräte und Slot einrichten.",
  "intro": "Klicke auf ein Gerät. Kleine Nummern erscheinen zuerst. Speichere vorher offene Änderungen in anderen Ansichten.",
  "headings": "Seitentitel",
  "rooms": "Räume",
  "devices": "Geräte",
  "defaults": "Leer für Standardtitel. Kurze Namen passen am besten.",
  "display": "Anzeige",
  "order": "Reihenfolge",
  "label": "Anzeigename",
  "parent": "Übergeordnete Gruppe",
  "extra": "Zweiter Raum (optional)",
  "marked": "Markierte Bildschirmtasten gehören zum zweiten Raum.",
  "assign": "Für eine Aufteilung zuerst 2 bis 32 Bildschirmtasten im Slot zuweisen.",
  "invalid": "Name oder Reihenfolge prüfen",
  "select": "Übergeordnete Gruppe wählen",
  "split": "Jedem Raum mindestens eine Taste zuweisen",
  "shorten": "Namen kürzen",
  "save": "Zuordnung speichern",
  "invalidTitle": "Seitentitel kürzen und | entfernen",
  "max": "Maximal sechs Tasten und Untergeräte zusammen",
  "shortenTitle": "Titel oder Gerätenamen kürzen",
  "changed": "Slot geändert. Neu öffnen.",
  "large": "Belegung zu groß",
  "check": "Speicherung prüfen",
  "saved": "Gespeichert. Seite neu laden und über Harmony-NG synchronisieren.",
  "grid": "Raster für Räume und Geräte",
  "slot": "Slot",
  "help": "Wähle auf der Elite NightGlass. Beim Ausschalten des Rasters bleibt die Zuordnung gespeichert.",
  "error": "Hub nicht erreichbar.",
  "auto": "Automatisch",
  "empty": "Leer",
  "screen": "Kein Display",
  "clear": "NightGlass für diesen Slot löschen",
  "confirm": "Nur die NightGlass-Zuordnung und Seitentitel für diesen Slot löschen? Geräte, Aktionen und Tasten bleiben erhalten.",
  "discard": "Ungespeicherte Änderungen verwerfen?",
  "cleared": "Gelöscht. Schließen und diesen Slot synchronisieren.",
  "choose": "Fernbedienung auswählen"
 },
 "en": {
  "device": "Device",
  "room": "Room",
  "group": "Group",
  "child": "Child",
  "hide": "Hide",
  "close": "Close",
  "loading": "Loading …",
  "configure": "Configure devices and slot first.",
  "intro": "Open a device. Lower numbers appear first. Save pending changes in other views first.",
  "headings": "Page titles",
  "rooms": "Rooms",
  "devices": "Devices",
  "defaults": "Leave blank for default titles. Short names fit best.",
  "display": "Display",
  "order": "Order",
  "label": "Label",
  "parent": "Parent group",
  "extra": "Second room (optional)",
  "marked": "Checked screen buttons belong to the second room.",
  "assign": "Assign 2–32 screen buttons in the slot to split rooms.",
  "invalid": "Check label or order",
  "select": "Select a parent group",
  "split": "Assign a button to each room",
  "shorten": "Shorten labels",
  "save": "Save layout",
  "invalidTitle": "Shorten page titles and remove |",
  "max": "Max. six buttons and children combined",
  "shortenTitle": "Shorten titles or device labels",
  "changed": "Slot changed. Reopen.",
  "large": "Map too large",
  "check": "Check save",
  "saved": "Saved. Reload the page and sync in Harmony-NG.",
  "grid": "Room and device grid",
  "slot": "Slot",
  "help": "Select NightGlass on the Elite. Turning off the grid keeps your assignments.",
  "error": "Cannot reach the hub.",
  "auto": "Automatic",
  "empty": "Empty",
  "screen": "No display",
  "clear": "Clear NightGlass for this slot",
  "confirm": "Clear only the NightGlass layout and titles for this slot? Devices, activities and buttons are kept.",
  "discard": "Discard unsaved changes?",
  "cleared": "Cleared. Close and sync this slot.",
  "choose": "Select a remote"
 },
 "fr": {
  "device": "Appareil",
  "room": "Pièce",
  "group": "Groupe",
  "child": "Sous-appareil",
  "hide": "Masquer",
  "close": "Fermer",
  "loading": "Chargement…",
  "configure": "Configurez les appareils et l’emplacement.",
  "intro": "Enregistrez d’abord les autres modifications. Ouvrez un appareil. Les petits numéros apparaissent en premier.",
  "headings": "Titres des pages",
  "rooms": "Pièces",
  "devices": "Appareils",
  "defaults": "Laissez vide pour les titres par défaut. Préférez des noms courts.",
  "display": "Affichage",
  "order": "Ordre",
  "label": "Nom affiché",
  "parent": "Groupe parent",
  "extra": "Deuxième pièce (facultatif)",
  "marked": "Les touches cochées appartiennent à la deuxième pièce.",
  "assign": "Affectez 2 à 32 touches d’écran pour séparer les pièces.",
  "invalid": "Vérifiez le nom ou l’ordre",
  "select": "Choisissez un groupe parent",
  "split": "Affectez une touche à chaque pièce",
  "shorten": "Raccourcissez les noms",
  "save": "Enregistrer la disposition",
  "invalidTitle": "Raccourcissez les titres et supprimez |",
  "max": "Six touches et sous-appareils au total maximum",
  "shortenTitle": "Raccourcissez les titres ou les noms",
  "changed": "Emplacement modifié. Rouvrez la fenêtre.",
  "large": "Configuration trop volumineuse",
  "check": "Vérifiez l’enregistrement",
  "saved": "Enregistré. Rechargez la page et synchronisez via Harmony-NG.",
  "grid": "Grille des pièces et appareils",
  "slot": "Emplacement",
  "help": "Sélectionnez le thème NightGlass sur la télécommande. Désactiver la grille conserve les affectations.",
  "error": "Impossible de joindre le hub.",
  "auto": "Automatique",
  "empty": "Vide",
  "screen": "Sans écran",
  "clear": "Effacer NightGlass pour cet emplacement",
  "confirm": "Effacer uniquement la disposition et les titres NightGlass de cet emplacement ? Les appareils, activités et touches sont conservés.",
  "discard": "Abandonner les modifications non enregistrées ?",
  "cleared": "Effacé. Fermez et synchronisez cet emplacement.",
  "choose": "Sélectionnez une télécommande"
 },
 "es": {
  "device": "Dispositivo",
  "room": "Habitación",
  "group": "Grupo",
  "child": "Subdispositivo",
  "hide": "Ocultar",
  "close": "Cerrar",
  "loading": "Cargando…",
  "configure": "Configura los dispositivos y la ranura.",
  "intro": "Guarda primero los cambios pendientes en otras vistas. Abre un dispositivo. Los números bajos aparecen primero.",
  "headings": "Títulos de página",
  "rooms": "Habitaciones",
  "devices": "Dispositivos",
  "defaults": "Deja en blanco para usar los títulos predeterminados. Usa nombres cortos.",
  "display": "Vista",
  "order": "Orden",
  "label": "Nombre visible",
  "parent": "Grupo principal",
  "extra": "Segunda habitación (opcional)",
  "marked": "Los botones marcados pertenecen a la segunda habitación.",
  "assign": "Asigna de 2 a 32 botones de pantalla para dividir habitaciones.",
  "invalid": "Revisa el nombre o el orden",
  "select": "Elige un grupo principal",
  "split": "Asigna un botón a cada habitación",
  "shorten": "Acorta los nombres",
  "save": "Guardar diseño",
  "invalidTitle": "Acorta los títulos y elimina |",
  "max": "Máximo de seis botones y subdispositivos en total",
  "shortenTitle": "Acorta los títulos o nombres",
  "changed": "La ranura ha cambiado. Vuelve a abrir.",
  "large": "Configuración demasiado grande",
  "check": "Comprueba el guardado",
  "saved": "Guardado. Recarga la página y sincroniza con Harmony-NG.",
  "grid": "Cuadrícula de habitaciones y dispositivos",
  "slot": "Ranura",
  "help": "Elige el tema NightGlass en el mando. Desactivar la cuadrícula conserva las asignaciones.",
  "error": "No se pudo contactar con el hub.",
  "auto": "Automático",
  "empty": "Vacía",
  "screen": "Sin pantalla",
  "clear": "Borrar NightGlass de esta ranura",
  "confirm": "¿Borrar solo el diseño y los títulos de NightGlass de esta ranura? Se conservan dispositivos, actividades y botones.",
  "discard": "¿Descartar cambios sin guardar?",
  "cleared": "Borrado. Cierra y sincroniza esta ranura.",
  "choose": "Selecciona un mando"
 },
 "it": {
  "device": "Dispositivo",
  "room": "Stanza",
  "group": "Gruppo",
  "child": "Dispositivo secondario",
  "hide": "Nascondi",
  "close": "Chiudi",
  "loading": "Caricamento…",
  "configure": "Configura prima dispositivi e slot.",
  "intro": "Salva prima le modifiche nelle altre viste. Apri un dispositivo. I numeri più bassi vengono prima.",
  "headings": "Titoli delle pagine",
  "rooms": "Stanze",
  "devices": "Dispositivi",
  "defaults": "Lascia vuoto per i titoli predefiniti. Usa nomi brevi.",
  "display": "Visualizzazione",
  "order": "Ordine",
  "label": "Nome visualizzato",
  "parent": "Gruppo principale",
  "extra": "Seconda stanza (facoltativa)",
  "marked": "I pulsanti selezionati appartengono alla seconda stanza.",
  "assign": "Assegna da 2 a 32 pulsanti sullo schermo per dividere le stanze.",
  "invalid": "Verifica nome o ordine",
  "select": "Seleziona un gruppo principale",
  "split": "Assegna un pulsante a ogni stanza",
  "shorten": "Accorcia i nomi",
  "save": "Salva disposizione",
  "invalidTitle": "Accorcia i titoli e rimuovi |",
  "max": "Massimo sei pulsanti e dispositivi secondari in totale",
  "shortenTitle": "Accorcia titoli o nomi",
  "changed": "Slot modificato. Riapri la finestra.",
  "large": "Configurazione troppo grande",
  "check": "Verifica il salvataggio",
  "saved": "Salvato. Ricarica la pagina e sincronizza con Harmony-NG.",
  "grid": "Griglia di stanze e dispositivi",
  "slot": "Slot",
  "help": "Scegli il tema NightGlass sul telecomando. Disattivando la griglia mantieni le assegnazioni.",
  "error": "Hub non raggiungibile.",
  "auto": "Automatico",
  "empty": "Vuoto",
  "screen": "Senza schermo",
  "clear": "Cancella NightGlass per questo slot",
  "confirm": "Cancellare solo disposizione e titoli NightGlass di questo slot? Dispositivi, attività e pulsanti restano invariati.",
  "discard": "Scartare le modifiche non salvate?",
  "cleared": "Cancellato. Chiudi e sincronizza lo slot.",
  "choose": "Seleziona un telecomando"
 },
 "nl": {
  "device": "Apparaat",
  "room": "Ruimte",
  "group": "Groep",
  "child": "Subapparaat",
  "hide": "Verbergen",
  "close": "Sluiten",
  "loading": "Laden…",
  "configure": "Stel eerst apparaten en slot in.",
  "intro": "Sla eerst wijzigingen in andere schermen op. Open een apparaat. Lage nummers staan vooraan.",
  "headings": "Paginatitels",
  "rooms": "Ruimtes",
  "devices": "Apparaten",
  "defaults": "Laat leeg voor standaardtitels. Gebruik korte namen.",
  "display": "Weergave",
  "order": "Volgorde",
  "label": "Weergavenaam",
  "parent": "Bovenliggende groep",
  "extra": "Tweede ruimte (optioneel)",
  "marked": "Aangevinkte schermknoppen horen bij de tweede ruimte.",
  "assign": "Wijs 2 tot 32 schermknoppen toe om ruimtes te splitsen.",
  "invalid": "Controleer naam of volgorde",
  "select": "Kies een bovenliggende groep",
  "split": "Wijs elke ruimte een knop toe",
  "shorten": "Kort de namen in",
  "save": "Indeling opslaan",
  "invalidTitle": "Kort de titels in en verwijder |",
  "max": "Maximaal zes knoppen en subapparaten samen",
  "shortenTitle": "Kort titels of namen in",
  "changed": "Slot gewijzigd. Open opnieuw.",
  "large": "Indeling te groot",
  "check": "Controleer of de indeling is opgeslagen",
  "saved": "Opgeslagen. Herlaad de pagina en synchroniseer via Harmony-NG.",
  "grid": "Raster voor ruimtes en apparaten",
  "slot": "Slot",
  "help": "Kies het thema NightGlass op de afstandsbediening. Bij uitschakelen blijven de toewijzingen bewaard.",
  "error": "Hub niet bereikbaar.",
  "auto": "Automatisch",
  "empty": "Leeg",
  "screen": "Geen scherm",
  "clear": "NightGlass voor dit slot wissen",
  "confirm": "Alleen de indeling en titels van NightGlass voor dit slot wissen? Apparaten, activiteiten en knoppen blijven behouden.",
  "discard": "Niet-opgeslagen wijzigingen weggooien?",
  "cleared": "Gewist. Sluit en synchroniseer dit slot.",
  "choose": "Kies een afstandsbediening"
 },
 "nb": {
  "device": "Enhet",
  "room": "Rom",
  "group": "Gruppe",
  "child": "Underenhet",
  "hide": "Skjul",
  "close": "Lukk",
  "loading": "Laster …",
  "configure": "Konfigurer enheter og plass først.",
  "intro": "Lagre først endringer i andre visninger. Åpne en enhet. Lave tall vises først.",
  "headings": "Sidetitler",
  "rooms": "Rom",
  "devices": "Enheter",
  "defaults": "La stå tomt for standardtitler. Bruk korte navn.",
  "display": "Visning",
  "order": "Rekkefølge",
  "label": "Visningsnavn",
  "parent": "Overordnet gruppe",
  "extra": "Andre rom (valgfritt)",
  "marked": "Merkede skjermknapper tilhører det andre rommet.",
  "assign": "Tilordne 2–32 skjermknapper for å dele opp rom.",
  "invalid": "Sjekk navn eller rekkefølge",
  "select": "Velg overordnet gruppe",
  "split": "Tilordne en knapp til hvert rom",
  "shorten": "Forkort navnene",
  "save": "Lagre oppsett",
  "invalidTitle": "Forkort titlene og fjern |",
  "max": "Maksimalt seks knapper og underenheter til sammen",
  "shortenTitle": "Forkort titler eller navn",
  "changed": "Plassen er endret. Åpne på nytt.",
  "large": "Oppsettet er for stort",
  "check": "Kontroller lagringen",
  "saved": "Lagret. Last inn siden på nytt og synkroniser via Harmony-NG.",
  "grid": "Rutenett for rom og enheter",
  "slot": "Plass",
  "help": "Velg NightGlass på fjernkontrollen. Tilordningene beholdes når rutenettet slås av.",
  "error": "Kan ikke nå huben.",
  "auto": "Automatisk",
  "empty": "Tom",
  "screen": "Uten skjerm",
  "clear": "Slett NightGlass fra denne plassen",
  "confirm": "Slett bare oppsettet og titlene for NightGlass på denne plassen? Enheter, aktiviteter og knapper beholdes.",
  "discard": "Forkast ulagrede endringer?",
  "cleared": "Slettet. Lukk og synkroniser denne plassen.",
  "choose": "Velg en fjernkontroll"
 },
 "nn": {
  "device": "Eining",
  "room": "Rom",
  "group": "Gruppe",
  "child": "Undereining",
  "hide": "Gøym",
  "close": "Lukk",
  "loading": "Lastar …",
  "configure": "Set opp einingar og plass først.",
  "intro": "Lagre først endringar i andre visingar. Opne ei eining. Låge tal kjem først.",
  "headings": "Sidetitlar",
  "rooms": "Rom",
  "devices": "Einingar",
  "defaults": "La stå tomt for standardtitlar. Bruk korte namn.",
  "display": "Vising",
  "order": "Rekkjefølgje",
  "label": "Visingsnamn",
  "parent": "Overordna gruppe",
  "extra": "Andre rom (valfritt)",
  "marked": "Merka skjermknappar høyrer til det andre rommet.",
  "assign": "Tildel 2–32 skjermknappar for å dele opp rom.",
  "invalid": "Sjekk namn eller rekkjefølgje",
  "select": "Vel overordna gruppe",
  "split": "Tildel ein knapp til kvart rom",
  "shorten": "Kort ned namna",
  "save": "Lagre oppsett",
  "invalidTitle": "Kort ned titlane og fjern |",
  "max": "Maksimalt seks knappar og undereiningar til saman",
  "shortenTitle": "Kort ned titlar eller namn",
  "changed": "Plassen er endra. Opne på nytt.",
  "large": "Oppsettet er for stort",
  "check": "Kontroller lagringa",
  "saved": "Lagra. Last inn sida på nytt og synkroniser via Harmony-NG.",
  "grid": "Rutenett for rom og einingar",
  "slot": "Plass",
  "help": "Vel NightGlass på fjernkontrollen. Tilordningane blir verande når du slår av rutenettet.",
  "error": "Får ikkje kontakt med huben.",
  "auto": "Automatisk",
  "empty": "Tom",
  "screen": "Utan skjerm",
  "clear": "Slett NightGlass frå denne plassen",
  "confirm": "Slett berre oppsettet og titlane til NightGlass på denne plassen? Einingar, aktivitetar og knappar blir verande.",
  "discard": "Forkast ulagra endringar?",
  "cleared": "Sletta. Lukk og synkroniser denne plassen.",
  "choose": "Vel ei fjernkontroll"
 },
 "he": {
  "device": "מכשיר",
  "room": "חדר",
  "group": "קבוצה",
  "child": "מכשיר משנה",
  "hide": "הסתרה",
  "close": "סגירה",
  "loading": "בטעינה…",
  "configure": "יש להגדיר מכשירים ומיקום תחילה.",
  "intro": "יש לשמור שינויים במסכים אחרים תחילה. פתחו מכשיר. מספרים נמוכים מופיעים קודם.",
  "headings": "כותרות עמודים",
  "rooms": "חדרים",
  "devices": "מכשירים",
  "defaults": "השאירו ריק לכותרות ברירת המחדל. מומלץ לבחור שמות קצרים.",
  "display": "תצוגה",
  "order": "סדר",
  "label": "שם לתצוגה",
  "parent": "קבוצת אב",
  "extra": "חדר שני (לא חובה)",
  "marked": "לחצני המסך שסומנו שייכים לחדר השני.",
  "assign": "יש להקצות 2–32 לחצני מסך לפיצול לחדרים.",
  "invalid": "בדקו את השם או הסדר",
  "select": "בחרו קבוצת אב",
  "split": "הקצו לחצן לכל חדר",
  "shorten": "קצרו את השמות",
  "save": "שמירת הפריסה",
  "invalidTitle": "קצרו את הכותרות והסירו את התו |",
  "max": "עד שישה לחצנים ומכשירי משנה יחד",
  "shortenTitle": "קצרו את הכותרות או השמות",
  "changed": "המיקום השתנה. יש לפתוח מחדש.",
  "large": "הפריסה גדולה מדי",
  "check": "בדקו את השמירה",
  "saved": "נשמר. טענו מחדש את הדף וסנכרנו דרך Harmony-NG.",
  "grid": "רשת חדרים ומכשירים",
  "slot": "מיקום",
  "help": "בחרו בערכת NightGlass בשלט. כיבוי הרשת שומר את ההקצאות.",
  "error": "אין אפשרות להתחבר לרכזת.",
  "auto": "אוטומטי",
  "empty": "ריק",
  "screen": "ללא מסך",
  "clear": "מחיקת NightGlass במיקום זה",
  "confirm": "למחוק רק את פריסת NightGlass ואת הכותרות במיקום זה? המכשירים, הפעילויות והלחצנים יישמרו.",
  "discard": "לוותר על שינויים שלא נשמרו?",
  "cleared": "נמחק. יש לסגור ולסנכרן את המיקום הזה.",
  "choose": "בחירת שלט"
 }
};
const language=()=>document.documentElement.lang.split("-")[0].toLowerCase();
let locale="en";
const t=key=>translations[locale][key];
// Die Originalzeile ist in 4.1.3 je Sprache eindeutig. Bei unbekannter Ansicht bleibt der Zugang über die Leiste.
const anchors=["Startbildschirm-Layout","Home layout","Diseño de inicio","Disposition de l’accueil","Layout della home","Indeling van het beginscherm","Oppsett for startskjermen"];
const entry=document.createElement("button");
entry.type="button";entry.textContent="NightGlass";
entry.style.cssText="display:flex;align-items:center;justify-content:space-between;width:100%;padding:16px;min-height:60px;font:inherit;color:inherit;background:transparent;border:0;border-top:1px solid #ffffff14;cursor:pointer";
const arrow=document.createElement("span");arrow.textContent="›";arrow.setAttribute("aria-hidden","true");arrow.style.cssText="font-size:24px;opacity:.65";entry.append(arrow);
entry.onclick=()=>launch.click();
// Die Basis wird bei der Erstellung aus dem Harmony-NG-Quelltag übernommen.
const version="NightGlass · β 0.23",base="Harmony-NG @HARMONY_BASE@";
launch.textContent=version;
const badge=document.createElement("span");badge.textContent=" · "+base;launch.append(badge);
launch.style.cssText="margin-right:auto;min-height:48px;flex-shrink:0;background:#082339;color:#acf4ff;border:1px solid #4386a8;border-radius:22px;padding:10px 16px;cursor:pointer";
document.body.append(dialog);
function slot(){return location.hash.match(/^#\/settings\/remotes\/(\d+)(?:[/?]|$)/)?.[1]}
// Die App baut die Leiste beim Wechsel des Slots neu auf.
// Auf kleinen Bildschirmen über der unteren Navigation bleiben. Nur im passenden Slot bearbeiten.
launch.type="button";launch.id="nightglas-global";
function dock(){
 const bar=document.querySelector("#app .save-bar");
 const host=bar||document.querySelector("#app .shell__content")||document.body;
 const small=bar && bar.clientWidth>0 && bar.clientWidth<670;
 launch.classList.toggle("ng-floating",!bar||small);
 // Auf der schmalen Navigationsleiste steht die Basis in der zweiten Zeile.
 const compact=!bar||small;
 if(badge.style.display!==(compact?"block":"inline")){
  badge.style.display=compact?"block":"inline";
  badge.style.fontSize=compact?"12px":"inherit";
  badge.textContent=compact?base:" · "+base;
  launch.style.padding=compact?"4px 10px":"9px 16px";
 }
 if(launch.parentNode!==host){if(bar)bar.prepend(launch);else host.append(launch)}
 const title=slot()&&Array.from(document.querySelectorAll("#app .list-row .title")).find(x=>anchors.includes(x.textContent.trim()));
 const row=title&&title.closest(".list-row");
 if(row){if(row.nextElementSibling!==entry)row.after(entry)}else entry.remove();
}
window.addEventListener("resize",dock);
new MutationObserver(dock).observe(document.getElementById("app"),{childList:true,subtree:true,characterData:true});
function route(){dock();if(dialog.open)dialog.close()}
window.addEventListener("hashchange",route);route();
dialog.style.cssText="margin:auto;width:min(760px,94vw);max-height:86vh;background:#081421;color:#e5f5ff;padding:18px;border:1px solid #44718b;border-radius:18px;overflow:auto";
const css=document.createElement("style");
dialog.id="nightglass-editor";
css.textContent="#nightglass-editor :is(input,select,button){border:1px solid #3c617b;padding:8px;color:#edfbff;background:#122a40;border-radius:8px;max-width:100%;margin:3px}#nightglass-editor button{cursor:pointer;color:#65efff}#nightglass-editor summary{cursor:pointer;padding:12px 4px;border-top:1px solid #32536a}#nightglass-editor label{display:inline-flex;flex-direction:column;margin:4px;font-size:13px}#nightglass-editor footer{position:sticky;bottom:0;background:#081421;padding:10px 0}#nightglass-editor::backdrop{background:#000a}";
css.textContent+="#nightglas-global{white-space:nowrap;cursor:pointer;padding:9px 16px}#nightglas-global.ng-floating{position:fixed;left:12px;bottom:calc(var(--shell-bottom-inset,0px) + 12px);z-index:15;box-shadow:0 2px 6px #0005}.save-bar #nightglas-global.ng-floating{bottom:calc(var(--shell-bottom-inset,0px) + 82px)}#nightglass-editor input[role=switch]{appearance:none;border-radius:20px;padding:2px;background:#627489}#nightglass-editor input[role=switch]:checked{background:#45cfff}#nightglass-editor input[role=switch]::before{content:'';display:block;width:18px;height:18px;border-radius:50%;background:#081421}#nightglass-editor input[role=switch]:checked::before{margin-inline-start:auto}";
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
// Jede Auswahl hat eine eigene Generation. Verspätete Antworten dürfen keinen anderen Slot füllen.
let generation=0,refreshOnClose=false;
const eligible=r=>r?.active && r.has_screen!==false && r.model!=="usb_dongle";
const identity=r=>JSON.stringify([r.slot,r.address,r.rf_address,r.model,r.equad_id]);
launch.onclick=()=>openEditor(slot());
async function openEditor(wanted){
 const token=++generation;
 let dirty=false,busy=false;
 dialog.oninput=null;
 dialog.oncancel=e=>{if(busy || (dirty && !confirm(t("discard"))))e.preventDefault()};
 dialog.replaceChildren();
 locale=Object.hasOwn(translations,language())?language():"en";
 dialog.lang=locale;dialog.dir=locale==="he"?"rtl":"ltr";
 if(!dialog.open)dialog.showModal();
 const kinds=[["D",t("device")],["R",t("room")],["G",t("group")],["C",t("child")],["X",t("hide")]];

 dialog.onclose=()=>{if(refreshOnClose)location.reload()};
 const close=el(dialog,"button",t("close"));close.style.float="right";close.onclick=()=>{if(!busy&&(!dirty||confirm(t("discard"))))dialog.close()};
 el(dialog,"h2",version+" · "+base);
 const status=el(dialog,"p",t("loading"));
 try{
 const statusData=await request("rf/status");
 if(token!==generation||!dialog.open)return;
 const slots=Array.from({length:6},(_,i)=>statusData.slots.find(x=>x.slot===i+1)||{slot:i+1});
 const enabled=slots.filter(eligible);
 const active=enabled.find(x=>String(x.slot)===wanted)||(enabled.length===1?enabled[0]:null);
 const id=active?String(active.slot):"";
 const options=[["",t("choose")],...slots.map(r=>[String(r.slot),t("slot")+" "+r.slot+" · "+(!r.active?t("empty"):eligible(r)?r.name||r.model_name||r.model||"Harmony":t("screen"))])];
 const pick=field(dialog,t("slot"),id,options);
 for(const option of pick.options)option.disabled=!eligible(slots[Number(option.value)-1]);
 pick.onchange=()=>{
  if(busy||(dirty&&!confirm(t("discard")))){pick.value=id;return}
  openEditor(pick.value)
 };
 if(!active){status.textContent=t("choose");return}
 const get=()=>request("rf-mapping?slot="+id), map=await get(), inv=await request("inventory");
 if(token!==generation||!dialog.open)return;
 dialog.oninput=e=>{if(e.target!==pick)dirty=true};
 // Gleiche Auswahl wie Harmony-NG 4.1.3 in device-order.ts. Verborgene Hub-Helfer unverändert lassen.
 const devices=(inv.devices||inv).filter(x=>x.id!=null && x.hideOnRemote!==true && !(x.type==="HomeAssistant"&&x.ha?.key)), rows=new Map();
 if(!map.devices||!devices.length)throw Error(t("configure"));
 status.textContent=t("intro");
 const profile=map.nightglasPaused??map.nachtglas2??{};
 const grid=field(dialog,t("grid"),"");grid.type="checkbox";grid.setAttribute("role","switch");
 grid.checked=map.nightglasPaused==null;grid.style.cssText="width:42px;height:24px;accent-color:#36c4f7;cursor:pointer";
 el(dialog,"p",t("help"));
 // Die Titel reisen als optionaler Anhang der Geräteeinträge mit dem Slot.
 const encoded=devices.map(x=>profile[String(x.id)]).find(v=>typeof v==="string"&&v.includes("|!|"));
 const titles=encoded?.split("|").slice(6,8)||[];
 el(dialog,"h3",t("headings"));
 const roomTitle=field(dialog,t("rooms"),titles[0]||"");
 const deviceTitle=field(dialog,t("devices"),titles[1]||"");
 roomTitle.placeholder=t("rooms");deviceTitle.placeholder=t("devices");
 for(const input of [roomTitle,deviceTitle])input.maxLength=14;
 el(dialog,"p",t("defaults"));
 for(const dev of devices){
  const key=String(dev.id), original=profile[key]||"", [k,rank,title,param,second]=original.split("|");
  const box=el(dialog,"details"), caption=el(box,"summary");
  const type=field(box,t("display"),k||"D",kinds);
  const order=field(box,t("order"),rank==="999"?"":rank||"");order.placeholder=t("auto");order.type="number";order.min=0;order.max=999;order.style.width="10em";
  const label=field(box,t("label"),title||"");label.placeholder=dev.name;
  const parent=field(box,t("parent"),k==="C"?param:"",[["","–"],...devices.filter(x=>String(x.id)!==key).map(x=>[String(x.id),x.name])]);
  const split=el(box,"div"),extra=field(split,t("extra"),second||"");
  const cmds=map.devices[key]?.screen_buttons;
  const checks=[];
  if(Array.isArray(cmds)&&cmds.length>1&&cmds.length<=32){
   el(split,"p",t("marked"));
   cmds.forEach((c,j)=>{const a=field(split,c.label||c.command||String(j+1),"");a.type="checkbox";a.checked=k==="R"&&!!(parseInt(param,16)&(1<<j));checks.push(a)});
  }else{extra.disabled=true;el(split,"p",t("assign"))}
  function update(){
   caption.textContent=(label.value.trim()||dev.name)+"  ·  "+type.selectedOptions[0].textContent+"  ·  "+(!order.value||order.value==="999"?t("auto"):order.value);
   parent.parentNode.style.display=type.value==="C"?"inline-flex":"none";split.hidden=type.value!=="R"
  }
  box.oninput=update;update();
  rows.set(key,{type,cmds,dev,make(){
   const role=type.value,n=order.value===""?999:order.valueAsNumber,alias=label.value.trim(),alt=role==="R"?extra.value.trim():"";
   if(!Number.isInteger(n)||n<0||n>999||/[|\x00-\x1f]/.test(alias+alt))throw Error(dev.name+" · "+t("invalid"));
   let arg="";
   if(role==="C"){
    arg=parent.value;
    if(rows.get(arg)?.type.value!=="G")throw Error(dev.name+" · "+t("select"));
   }
   if(role==="R"){
    const picks=checks.filter(x=>x.checked).length;
    if((alt&&!picks)||(!alt&&picks)||(picks&&picks===checks.length))throw Error(dev.name+" · "+t("split"));
    if(picks)arg=(checks.reduce((v,a,i)=>a.checked?v|(1<<i):v,0)>>>0).toString(16);
   }
   if(role==="D"&&n===999&&!alias)return "";
   const entry=[role,n,alias,arg,alt,"!"].join("|");
   if(new TextEncoder().encode(entry).length>=96)throw Error(dev.name+" · "+t("shorten"));
   return entry
  }});
 }
 const foot=el(dialog,"footer"),msg=el(foot,"div"),save=el(foot,"button",t("save"));
 const clear=el(foot,"button",t("clear"));clear.style.color="#ffaba8";
 const hasProfile=Object.hasOwn(map,"nachtglas2")||Object.hasOwn(map,"nightglasPaused");
 clear.disabled=!hasProfile;
 // Funkadresse und aktuelle Belegung vor jedem Schreibvorgang erneut abgleichen.
 async function commit(data,removing){
   const current=(await request("rf/status")).slots.find(r=>String(r.slot)===id);
   if(!eligible(current)||identity(current)!==identity(active)||JSON.stringify(await get())!==JSON.stringify(map)||
      token!==generation||!dialog.open||pick.value!==id)throw Error(t("changed"));
   if(new TextEncoder().encode(JSON.stringify(data)).length>=262144)throw Error(t("large"));
   const result=await request("rf-mapping-save?slot="+id,data);
   const actual=await get();
   if(result?.ok===false||JSON.stringify(actual)!==JSON.stringify(data))throw Error(t("check"));
   dirty=false;
   msg.textContent=t(removing?"cleared":"saved");
   if(slot()===id)refreshOnClose=true;
   // Nach einer Änderung erst die Werte erneut vom Hub laden.
   for(const input of dialog.querySelectorAll("input,select,details button"))if(input!==pick)input.disabled=true;
 }
 clear.onclick=()=>write(true);
 save.onclick=()=>write(false);
 async function write(removing){
  if(busy)return;
  if(removing&&!confirm(t("slot")+" "+id+" · "+(active.name||active.model_name||"Harmony")+" — "+t("confirm")))return;
  busy=save.disabled=clear.disabled=pick.disabled=close.disabled=true;
  try{
   if(removing){
    const data={...map};
    delete data.nachtglas2;delete data.nightglasPaused;
    await commit(data,true);return;
   }
   const next={};
   const a=roomTitle.value.trim(),b=deviceTitle.value.trim();
   if(/[|\x00-\x1f]/.test(a+b)||[a,b].some(v=>new TextEncoder().encode(v).length>28))throw Error(t("invalidTitle"));
   for(const [key,val] of Object.entries(profile))if(!rows.has(key))next[key]=val;
   for(const [key,row] of rows){
    const value=row.make();if(value)next[key]=value;else delete next[key];
   }
   for(const [key,row] of rows)if(row.type.value==="G"){
    const children=Object.values(next).filter(v=>v.startsWith("C|")&&v.split("|")[3]===key).length;
    if(children+(row.cmds||row.dev.commands||[]).length>6)throw Error(row.dev.name+" · "+t("max"));
   }
   if(a||b){
    const tail="|"+a+"|"+b+"|!";
    // Alle sichtbaren Geräte können einzeln in einem Slot synchronisiert sein.
    for(const key of rows.keys()){
     const v=(next[key]||"D|999||||!")+tail;
     if(new TextEncoder().encode(v).length>=96)throw Error(t("shortenTitle"));
     next[key]=v;
    }
   }

   // Pausierte Zuordnung bleibt auf dem Hub. Der Marker erzwingt die normale Geräteliste.
   const data={...map,nachtglas2:next};
   delete data.nightglasPaused;
   if(!grid.checked){
    data.nightglasPaused=next;
    data.nachtglas2=Object.fromEntries([...rows.keys()].map(key=>[key,"X|0||||!|OFF"]));
   }
   await commit(data,false);
  }catch(e){msg.textContent=Object.values(translations[locale]).some(x=>e.message?.endsWith(x))?e.message:t("error");save.disabled=false;clear.disabled=!hasProfile}
  finally{busy=pick.disabled=close.disabled=false}
 }
 }catch(e){status.textContent=e.message===t("configure")?e.message:t("error")}
};
})();
