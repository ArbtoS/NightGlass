"""Reproduzierbarer lokaler Patch für die Harmony-NG Elite 4.1.3, kein Flashvorgang."""
import sys,os,tarfile,subprocess,urllib.request,hashlib,difflib,shutil
from pathlib import Path
os.chdir(Path(__file__).parent)
B=Path('build')
B.mkdir(exist_ok=True)
tag='v4.1.3'
archive=B/'src.tgz'
if not archive.exists():
    urllib.request.urlretrieve('https://codeload.github.com/Harmony-NG/harmony-ng/tar.gz/refs/tags/'+tag,archive)
digest=hashlib.sha256(archive.read_bytes()).hexdigest()
if Path('source.sha256').exists() and Path('source.sha256').read_text().strip()!=digest:
    sys.exit('Abweichender Quellstand. Versionsprüfung erforderlich.')
S=B/'payload/source/remote'
with tarfile.open(archive) as t:
    for m in t:
        if m.isfile() and m.name.startswith('harmony-ng-4.1.3/payload/source/'):
            dest=B/m.name.split('/',1)[1]
            assert B.resolve() in dest.resolve().parents
            dest.parent.mkdir(parents=True,exist_ok=True)
            dest.write_bytes(t.extractfile(m).read())
patch=[]
def change(name,*pairs):
    """Ersetze nur eindeutige Stellen und schreibe einen prüfbaren Unified Diff."""
    p=S/name
    old=s=p.read_text(encoding='utf8')
    for a,b in pairs:
        assert s.count(a)==1,(name,a,s.count(a))
        s=s.replace(a,b)
    p.write_text(s,encoding='utf8',newline='\n')
    path='payload/source/remote/'+name
    patch.extend(difflib.unified_diff(old.splitlines(True),s.splitlines(True),'a/'+path,'b/'+path))
def after(a,b):return a,a+'\n'+b
def before(a,b):return a,b+'\n'+a
# Deutsche Anzeige separat behandeln. Nur vollständige, bekannte Wörter ersetzen,
# damit z. B. „Zuerst“, Fremdsprachen und Formatplatzhalter unverändert bleiben.
def deutsche_texte():
    """Liefert eindeutige Ersetzungen für die deutsche Spalte der UI-Tabelle."""
    import re
    woerter = """Aenderungen Aktivitaet Aktivitaeten Bestaetigen Bestaetigt Empfaenger
        Fuehre Geraet Geraete Haeufigste Loeschen Loescht MENUE Menue Pruefe Pruefung
        Schluessel Ueberall Uebersprungen ZURUECK ZURUECKSETZEN Zeilenhoehe Zurueck
        beschaeftigt bestaetigen bestaetigt druecken fuer geaendert geloest gewaehlt
        laeuft loeschen moeglich naeher pruefen ueber verfuegbar""".split()
    mapping = {"Fussleiste":"Fußleiste","Schriftgroesse":"Schriftgröße","schliessen":"schließen"}
    for wort in woerter:
        neu=wort
        for alt,zeichen in [('ae','ä'),('oe','ö'),('ue','ü'),('Ae','Ä'),('Ue','Ü'),('UE','Ü')]:
            neu=neu.replace(alt,zeichen)
        mapping[wort]=neu
    for line in (S/'remote_i18n.c').read_text('utf8').splitlines():
        m=re.match(r'^\s*\{ "[^"]*", "([^"]+)"',line)
        if not m:continue
        text=re.sub(r'[A-Za-z]+',lambda w:mapping.get(w[0],w[0]),m[1])
        if m[1]!=text:yield line,line[:m.start(1)]+text+line[m.end(1):]
change('remote_i18n.c',*deutsche_texte())
change('remote_fb.c',('bool recolor = strstr(filepath, "/themes/") == NULL;', """/* Nachtglas besitzt schwarze Bildflächen. Nur Strichgrafiken aufhellen. */
    bool recolor = strstr(filepath, "/themes/") == NULL &&
        (strcmp(g_theme.name,"nachtglas") || !strstr(filepath,"/assets/custom/"));"""))
change('remote_ui.h',before('void open_device_browser(void);','const char *ng_title(bool preview);int ng_page(void);bool ng_target(int dx);bool ng_rooms_title(bool preview);\nvoid ng_open_last(void);\nbool ng_grid(void);\nbool ng_parent_grid(void);\nbool ng_internal(int dx);\nbool ng_turn(int dx);\nint ng_hit(int x, int y);\nint ng_test(void);'))
# Nur der Rückweg aus den Einstellungen landet am Ende der Geräteseiten.
change('remote_nav.c',('case VIEW_DEVICE_BROWSER: open_device_browser(); break;',
 'case VIEW_DEVICE_BROWSER: ng_open_last(); break;'))
# Auch bei gleichem Ansichtstyp muss der Titel der Vorschau zum Zielraster gehören.
change('remote_ui.c',
 ('static void draw_page_title(const header_layout_t *l, ui_view_t page);','static void draw_page_title(const header_layout_t *l, ui_view_t page, bool live);'),
 ('static void draw_page_title(const header_layout_t *l, ui_view_t page) {','static void draw_page_title(const header_layout_t *l, ui_view_t page, bool live) {'),
 ('else draw_page_title(&l, page);','else draw_page_title(&l, page, live);'),
 ('static const char *page_title(ui_view_t page) {','static const char *page_title(ui_view_t page, bool preview) {'),
 ('return page_title(g_current_view);','return page_title(g_current_view, false);'),
 ('const char *title = page_title(page);','const char *title = page_title(page, !live);'),
 ('case VIEW_DEVICE_BROWSER: return tr(STR_DEVICES);','case VIEW_DEVICE_BROWSER: return ng_title(preview);'))
change('remote_state.h',before('} rf_device_t;', '    char ng[96]; /* Optionales Profil, getrennt vom Gerätenamen. */'))
change('remote_config.c',
 after('cJSON_AddStringToObject(d, "name", g_rf_devices[i].name);','        if(g_rf_devices[i].ng[0])cJSON_AddStringToObject(d,"nachtglas",g_rf_devices[i].ng);'),
 after('if (dev_id_str[0] && jname && cJSON_IsString(jname)) {','                const cJSON *ng=cJSON_GetObjectItemCaseSensitive(d,"nachtglas");\n                snprintf(g_rf_devices[g_rf_device_count].ng,96,"%s",cJSON_IsString(ng)?ng->valuestring:"");'))
change('remote_rf_sync.c',
 before('                sanitize_ascii(g_rf_devices[idx].id, sizeof(g_rf_devices[idx].id));','                g_rf_devices[idx].ng[0]=0;'),
 before('            if (f->payload[0] == 2 && f->payload[1] < g_rf_button_count &&',"""            /* UTF-8 erst nach dem letzten Fragment auswerten. Nur lückenlos anhängen. */
            if(f->payload[0]==78 && f->payload[1]<MAX_RF_DEVICES){
                char *ng=g_rf_devices[f->payload[1]].ng;
                size_t off=f->payload[2];
                if(off<95 && off==strlen(ng)){
                    size_t n=95-off;if(n>22)n=22;
                    memcpy(ng+off,f->payload+3,n);ng[off+n]=0;
                }
            }"""))
change('remote_ui_devices.c',
 before('static int devlist_rows(int level, int group, int *devs, int max) {','#include "nachtglas.inc"'),
 after('static int devlist_rows(int level, int group, int *devs, int max) {','    if(level==0 && ng_rows(devs,max))return total;'),
 ('if (c->dev_idx != g_browse_dev) continue;', 'if (!ng_visible(c)) continue;'),
 ('if (g_rf_dev_cmds[i].dev_idx == g_browse_dev) n +=', 'if (ng_visible(&g_rf_dev_cmds[i])) n +='),
 after('void open_device_browser(void) {','    selected=-1;'),
 after('        int dev = devlist_dev(n);','        selected=!g_browse_ha && ng_ready()?n:-1;'),
 after('        g_browse_sel = devlist_row_of(g_browse_ha, dev);','        if(ng_ready() && selected>=0 && ng_find(selected)==dev)g_browse_sel=selected;\n        selected=-1;'),

 after('int browser_item_count(void) {','    if(g_browse_dev>=0 && !g_browse_ha && browser_options_cmd()<0 && ng_child(0)>=0){int k=1;while(ng_child(k)>=0)k++;return page_item_count()+k;}'),
 before('void open_device_browser(void) {','#include "raster.inc"'),
 after('void device_browser_back(void) {\n    device_confirm_drop();','    if(s_card_view<0 && ng_floor_back())return;'),
 after('void device_browser_activate_at(int n, int x) {\n    if (n < 0 || n >= browser_item_count()) return;','    if(ng_open_floor(n))return;'),
 after('void render_device_parent(void) {','    if(ng_preview())return;'),
 after('void render_device_browser_view(void) {\n    device_browser_settle();','    if(ng_grid()){ng_render(-1);return;}'),
 after('    if (g_current_view == VIEW_DEVICE_BROWSER) {\n        if (g_browse_dev < 0) return;','        if(ng_grid())return; /* Raumtasten erst beim Loslassen auslösen. */'))
change('remote_ui_scroll.c',after('int list_item_at(int x, int y) {','    if(ng_grid())return ng_hit(x,y);'),
 after('    l.tracking = l.dragging = l.caught = false;\n    if (!list_can_scroll(&g) || y < g.y || y >= g.y + g.view_h + 6) return;','    if(ng_grid())return;'))
# Die native Animation braucht eine eigene Kennung und das richtige Nachbarbild.
change('remote_transition.c',
 after('            p.section = SECTION_DEVICES;', '            /* Beide Raster liegen auf derselben Ebene. */'),
 after('                 : g_browse_dev >= 0 ? g_browse_dev : -2 - g_browse_ha * 64 - g_browse_ha_group;',
       '            if(ng_page())p.id=-10000-ng_page(); /* Eigene Seitenkennung der Einzelgeräte. */'),
 before('    if (g_current_view == VIEW_DEVICE_BROWSER && device_browser_in_sub()) {',
        '    if(ng_target(delta)){*target=VIEW_DEVICE_BROWSER;return true;}'),
 after('bool transition_track_swipe(bool claimed) {',
       '    if(ng_grid() && g_browse_dev>=0 && !ng_parent_grid())return false; /* Etagen behalten ihr eigenes Untermenü. */'))
change('remote_input.c',
 before('        if (dx > 0 && ui_go_back()) render_screen();','        if(ng_turn(dx)){if(dx<0)transition_hint_forward();else transition_hint_back();render_screen();return;}'),
 after('    } else if (g_current_view == VIEW_DEVICE_BROWSER) {\n        int row = list_item_at(x, y);','        if(ng_grid() && row!=ng_hit(g_touch_down_x,g_touch_down_y))return;'),
 ('bool activities = home_opens_activities() && has_configured_activities();','bool activities = strcmp(g_theme.name,"nachtglas") && home_opens_activities() && has_configured_activities();'))
# Nur der effektive Wert ändert sich. Die gespeicherte Layoutwahl gilt wieder beim Themewechsel.
change('remote_ui_activities.c',after('int home_layout(void) {\n    if (nav_keys_lock_list()) return HOME_LAYOUT_LIST;', '    if (!strcmp(g_theme.name, "nachtglas")) return HOME_LAYOUT_GRID;'))
change('remote_ui_activities.c',before('    if (g_theme.textured_grid &&\n        render_textured_grid_activity(idx, x, y, w, h, active,',"""    if(!strcmp(g_theme.name,"nachtglas")){
        const char *name=g_activities[idx].name;
        if(!strcmp(name,"Konsole"))name="Xbox";
        else if(!strcmp(name,"AppleTV"))name="Apple TV";
        else if(!strcmp(name,"Konsole mit Verstärker"))name="Xbox + AV";
        else if(!strcmp(name,"AppleTV mit Verstärker"))name="Apple TV + AV";
        fb_fill_rect(x,y,w,h,0);
        if(pressed||focused||active||confirm)fb_draw_rect(x,y,w,h,confirm?RGB_YELLOW:active?RGB_GREEN:RGB_CYAN);
        draw_activity_icon(idx,x+(w-72)/2,y,72);
        ui_label(x,y+70,w,h-70,confirm?activity_confirm_prompt():name,detail,confirm?RGB_YELLOW:RGB_WHITE,true);
        return;
    }"""))
change('remote_main.c',after('    if (argc == 2 && strcmp(argv[1], "--check") == 0) return 0;','    if(argc==2 && !strcmp(argv[1],"--nachtglas-test"))return ng_test();'))
p=S/'remote_ui_devices.c'
# Alle Zeilenpuffer bieten Platz für geteilte Geräte und den HA-Einstieg.
v=p.read_text('utf8')
change(p.name,(v,v.replace('MAX_RF_DEVICES + 1','NG_MAX')))
for n in ('nachtglas.inc','raster.inc','atomics.c'):
    shutil.copyfile(n,S/n)
    patch.extend(difflib.unified_diff([],Path(n).read_text(encoding='utf-8-sig').splitlines(True),'/dev/null','b/payload/source/remote/'+n))
Path('Nachtglas.patch').write_text(''.join(patch),encoding='utf8',newline='\n')
extras=['remote_stock_icons','mfg_id','timezone_db','cJSON','remote_plugin_pkg','sha256']
cmd=[sys.executable,'-m','ziglang','cc','-target','arm-linux-musleabi','-mcpu=arm926ej_s','-static','-Os','-s','-DHARMONY_EXTERNAL_TEXT','-ffunction-sections','-fdata-sections','-Wl,--gc-sections','-I..','-I.',*[x.name for x in S.glob('*.c')],*['../'+x+'.c' for x in extras],'-o',str(Path('remote_ui').resolve()),'-lpthread','-lm']
with (B/'log.txt').open('w') as log: rc=subprocess.run(cmd,cwd=S,stderr=log).returncode
if rc:sys.exit((B/'log.txt').read_text()[-1300:])
print(hashlib.sha256(Path('remote_ui').read_bytes()).hexdigest())
