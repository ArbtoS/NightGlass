/* Raumseiten haben 2+3+3 Plätze, Geräteseiten 2+2+2. Vorschau und
 * Treffertest benutzen dieselben Seitengrenzen. */
static int ng_start(int i){
    if(i<0||i>=total)i=0;
    return i<rooms?i/8*8:rooms+(i-rooms)/6*6;
}
static int ng_limit(int first){
    int n=first<rooms?first+8:first+6,cap=first<rooms?rooms:total;
    return n<cap?n:cap;
}
static int ng_first(void){return g_browse_dev<0?ng_start(g_browse_sel):0;}
static int ng_end(void){return g_browse_dev>=0?browser_item_count():ng_limit(ng_first());}
static int ng_next(int dx){return dx<0?ng_end():ng_start(ng_first()-1);}
int ng_page(void){return ng_grid() && g_browse_dev<0?ng_first():0;}
bool ng_grid(void){
    if(g_current_view!=VIEW_DEVICE_BROWSER || !ng_ready() || g_browse_ha || browser_options_cmd()>=0)return false;
    if(g_browse_dev<0)return true;
    int pos=ng_pos(g_browse_dev);
    return pos>=0 && tiles[pos].kind!='D' && browser_item_count()<=6;
}
bool ng_internal(int dx){
    if(!ng_grid()||g_browse_dev>=0)return false;
    return dx<0?ng_end()<total:dx>0 && ng_first()>0;
}
bool ng_target(int dx){preview_dx=dx;return ng_internal(dx);}
bool ng_turn(int dx){
    if(!ng_internal(dx))return false;
    g_browse_sel=ng_next(dx);device_confirm_drop();return true;
}
void ng_open_last(void){open_device_browser();if(ng_grid())g_browse_sel=ng_start(total-1);}
int ng_hit(int x,int y){
    bool sub=g_browse_dev>=0;
    int top=sub?SETTINGS_LIST_Y:UI_CONTENT_Y,step=sub?(ng_end()<=4?96:NG_SUB_STEP):NG_TOP_STEP;
    if(y<top||y>=FB_HEIGHT||y>=top+step*3||x<0||x>=FB_WIDTH)return -1;
    int row=ng_first()+2*((y-top)/step)+x/NG_COL;
    if(!sub && ng_first()<rooms && y>=top+step)row=ng_first()+2+3*((y-top)/step-1)+x/NG_NARROW;
    return row<ng_end()?row:-1;
}
static bool ng_open_floor(int n){
    if(g_browse_dev<0||!ng_grid()||n<page_item_count())return false;
    int i=ng_child(n-page_item_count());
    if(i<0)return false;
    device_confirm_drop();selected=i;g_browse_dev=ng_find(i);g_browse_sel=0;return true;
}
static bool ng_floor_back(void){
    if(!ng_ready()||g_browse_dev<0||selected<total||selected>=used||g_browse_ha)return false;
    for(int i=0;i<total;i++)if(tiles[i].kind=='G'&&!strcmp(tiles[selected].parent,g_rf_devices[tiles[i].dev].id)){
        int child=selected;selected=i;g_browse_dev=ng_find(i);g_browse_sel=page_item_count();
        for(int k=0;k<used && ng_child(k)>=0;k++)if(ng_child(k)==child){g_browse_sel+=k;break;}
        return true;
    }
    return false;
}
static bool ng_fan(void){
    return g_browse_dev>=0 && page_item_count()==3 && browser_cmd(0)&&browser_cmd(1)&&browser_cmd(2)
        && !strcmp(browser_cmd(0)->name,"Stufe1")&&!strcmp(browser_cmd(1)->name,"Stufe2")&&!strcmp(browser_cmd(2)->name,"Aus");
}
/* Originale Symbole aus dem Hub-Speicher verwenden, keine zweite Bildersammlung installieren. */
static void ng_render(int start) {
    /* -1 zeichnet die aktuelle Ansicht, sonst beginnt die Vorschau bei der angegebenen Kachel. */
    bool preview=start>=0,sub=!preview && g_browse_dev>=0;
    int first=preview?start:ng_first(),end=preview?ng_limit(first):ng_end();
    int step=sub?NG_SUB_STEP:NG_TOP_STEP;
    int top=sub?SETTINGS_LIST_Y:UI_CONTENT_Y;
    fb_fill_rect(0,UI_CONTENT_Y,FB_WIDTH,FB_HEIGHT-UI_CONTENT_Y,0);
    if(sub)ui_back_heading(selected>=0?tiles[selected].title:g_rf_devices[g_browse_dev].name,FB_WIDTH);
    for(int r=first;r<end;r++){
        int k=r-first,w=(!sub && first<rooms && k>=2)?NG_NARROW:NG_COL;
        int x=(!sub && first<rooms && k>=2)?((k-2)%3)*w:(k%2)*w,y=top+((!sub && first<rooms && k>=2)?1+(k-2)/3:k/2)*step;
        int pos=!sub?r:r>=page_item_count()?ng_child(r-page_item_count()):-1;
        char path[160]={0};
        const char *label="";
        bool confirm=false;
        if(pos>=0){
            int d=ng_find(pos);
            label=tiles[pos].title;
            const rf_dev_cmd_t *light=NULL;
            if(tiles[pos].extra)for(int j=0;j<g_rf_dev_cmd_count;j++){
                const rf_dev_cmd_t *c=&g_rf_dev_cmds[j];
                if(c->dev_idx==d && c->cmd_idx<32 && (tiles[pos].mask&(1u<<c->cmd_idx))){light=c;break;}
            }
            if(light)resolve_button_icon_id(light->icon_id,path,sizeof(path));
            else if(d>=0)resolve_device_icon_ha(g_rf_devices[d].icon_id,g_rf_devices[d].icon,
                g_rf_devices[d].name,g_rf_devices[d].id,remote_ha_group(d),path,sizeof(path));
        }else{
            const rf_dev_cmd_t *c=browser_cmd(r);
            if(!c)continue;
            label=c->name;
            if(ng_fan()){
                if(!strcmp(label,"Stufe1"))label="Stufe 1";
                if(!strcmp(label,"Stufe2"))label="Stufe 2";
            }
            if(selected>=0 && tiles[selected].extra && !strcmp(label,"Balkon"))label="Licht";
            if(!strcmp(label,"Start/Fortsetzen"))label="Start / Weiter";
            if(!strcmp(label,"Kueche"))label="Küche";
            if(!strcmp(label,"Warmweiss"))label="Warmweiß";
            if(!strcmp(label,"Neutralweiss"))label="Neutralweiß";
            if(!strcmp(label,"Kaltweiss"))label="Kaltweiß";
            confirm=(c->flags&RF_BTN_FLAG_CONFIRM) && device_confirm_pending(r);
            if(confirm)label="Bestätigen?";
            if(!resolve_button_icon_id(c->icon_id,path,sizeof(path)))resolve_button_icon(NULL,c->name,path,sizeof(path));
        }
        int size=sub && end>4?66:NG_ICON;
        if(sub && end<=4)y+=(k/2)*12;
        if(!preview && (confirm || (ui_key_focus() && g_browse_sel==r) || ui_pressed(x,y,w,step)))
            fb_draw_rect(x+2,y,w-4,step-1,confirm?RGB_YELLOW:RGB_CYAN);
        bool drawn=path[0] && blit_png_file(x+(w-size)/2,y,size,size,path);
        /* Eine gemeinsame Lüftergrafik spart Flash. Das Zeichen beschreibt
         * die Taste, nicht den momentanen Zustand der beiden Relais. */
        if(sub && ng_fan() && drawn){
            int bx=x+w/2+11,by=y+size-24;
            fb_fill_rect(bx,by,24,24,0);
            if(r==2)fb_fill_rect(bx+4,by+4,16,16,0xf986);
            else{
                fb_fill_rect(bx+5,by+9,6,11,RGB_CYAN);
                if(r==1)fb_fill_rect(bx+14,by+4,6,16,RGB_CYAN);
            }
        }
        int off=drawn?size:0;
        ui_label(x+2,y+off,w-4,step-off+(sub && end<=4?10:0),label,g_theme.font_main_base,confirm?RGB_YELLOW:RGB_WHITE,true);
    }
}

/* Identische Seitenkennung bei der Vorschau und nach dem Loslassen. */
bool ng_parent_grid(void){
    if(g_browse_dev<0||g_browse_ha||browser_options_cmd()>=0||!ng_ready())return false;
    int i=ng_pos(g_browse_dev);return i>=0&&i<total;
}
static int ng_preview_start(void){
    if(!ng_ready())return -1;
    if(g_current_view==VIEW_SETTINGS)return ng_start(total-1);
    if(g_current_view!=VIEW_DEVICE_BROWSER)return 0;
    if(g_browse_dev>=0)return ng_parent_grid()?ng_start(ng_pos(g_browse_dev)):-1;
    if(g_browse_ha==1)return ng_start(total-1);
    return ng_internal(preview_dx)?ng_next(preview_dx):-1;
}
bool ng_rooms_title(bool preview){
    int i=preview?ng_preview_start():ng_grid()&&g_browse_dev<0?ng_first():-1;
    return i>=0&&i<rooms;
}
/* Nur Übersichten und deren Vorschau verwenden die benutzerdefinierten Titel. */
#include "remote_i18n.h"
/* Eigene Namen bleiben bei jeder Systemsprachwahl unverändert. */
static const char *ng_room_heading(void){
    if(room_title[0])return room_title;
    switch(g_language){
        case REMOTE_LANG_DE:return "Räume";
        case REMOTE_LANG_FR:return "Pièces";
        case REMOTE_LANG_NL:return "Kamers";
        case REMOTE_LANG_ES:return "Salas";
        case REMOTE_LANG_IT:return "Stanze";
        case REMOTE_LANG_HE:return "חדרים";
        default:return "Rooms";
    }
}
const char *ng_title(bool preview){
    int i=preview?ng_preview_start():ng_grid() && g_browse_dev<0?ng_first():-1;
    if(i<0)return tr(STR_DEVICES);
    if(i<rooms)return ng_room_heading();
    return device_title[0]?device_title:tr(STR_DEVICES);
}
static bool ng_preview(void){
    int i=ng_preview_start();if(i<0)return false;ng_render(i);return true;
}
/* Getrennt vom normalen Start, ohne Funk oder Display. Nutzt die reale Konfiguration. */
#include "remote_i18n.h"
#include "remote_transition.h"
/* Nur im Selbsttest eine Bildschirmkopie anlegen und die Vorschau unterhalb
 * der Statusleiste pixelgenau mit dem späteren Ziel vergleichen. */
static bool ng_test_slide(int dx) {
    size_t off=FB_WIDTH*UI_CONTENT_Y,bytes=(FB_WIDTH*FB_HEIGHT-off)*sizeof(uint16_t);
    void *pixels=malloc(bytes);
    if(!pixels)return false;
    screen_place_t before=screen_place();
    int selected=g_browse_sel;
    preview_dx=dx;bool isroom=ng_rooms_title(true);
    render_device_parent();
    memcpy(pixels,g_backbuffer+off,bytes);
    bool ok=selected==g_browse_sel && screen_place_same(before,screen_place());
    if(dx==0){if(g_current_view==VIEW_SETTINGS)ng_open_last();else open_device_browser();}
    else if(!ng_turn(dx))ok=false;
    ng_render(-1);
    ok=ok && isroom==(ng_first()<rooms) && !strcmp(ui_page_title(),isroom?(ng_room_heading()):(device_title[0]?device_title:tr(STR_DEVICES)));
    ok=ok && !screen_place_same(before,screen_place()) && !memcmp(pixels,g_backbuffer+off,bytes);
    free(pixels);
    return ok;
}
static void ng_frame(void) {
    /* Im Selbsttest fehlt das Löschen der Kopfzeile durch die normale Bildschleife. */
    fb_fill_rect(0,0,FB_WIDTH,UI_CONTENT_Y,0);
    render_header();
    fwrite(g_backbuffer,2,FB_WIDTH*FB_HEIGHT,stdout);
}
/* Beide Geräteseiten müssen den früheren Balken auch nach einem Wechsel löschen. */
static bool ng_footer_clear(void) {
    for(int y=313;y<317;y++)
        for(int x=105;x<135;x++)
            if(g_backbuffer[y*FB_WIDTH+x]!=0)return false;
    return true;
}
int ng_test(void){
    load_settings_conf();if(getenv("NG_SAMPLE"))g_fs_root="/tmp/ng-test";load_rf_config();
    if(!ng_ready()){
        for(int i=0;i<g_rf_device_count;i++)if(!strcmp(g_rf_devices[i].ng,"X|0||||!|OFF")){
            g_current_view=VIEW_ACTIVITIES;render_activities_screen();ng_frame();return 0;
        }
        return 21;
    }
    g_current_view=VIEW_ACTIVITIES;
    render_activities_screen();ng_frame();
    if(!ng_test_slide(0))return 46;
    for(;;){
        ng_render(-1);ng_frame();
        if(!ng_footer_clear())return 39;
        if(!ng_internal(-100))break;
        if(!ng_test_slide(-100))return 47;
    }
    while(ng_internal(100))if(!ng_test_slide(100))return 48;
    g_current_view=VIEW_SETTINGS;g_settings_subview=SETTINGS_VIEW_CATEGORIES;
    if(!ng_test_slide(0)||ng_first()!=ng_start(total-1))return 49;
    open_device_browser();
    for(int i=0;i<total;i++){
        g_browse_sel=i;
        int k=i-ng_first(),narrow=i<rooms&&k>=2;
        if(ng_hit(narrow?40+80*((k-2)%3):60+120*(k%2),60+91*(narrow?1+(k-2)/3:k/2))!=i)return 22;
        if(ng_find(i)<0)continue;
        device_browser_activate(i);
        if(g_browse_dev!=ng_find(i))return 25;
        if(ng_grid()){
            ng_render(-1);ng_frame();
            int cmds=page_item_count();
            for(int j=0;j<cmds;j++)if(!browser_cmd(j)||!ng_visible(browser_cmd(j)))return 32;
            for(int j=cmds;j<browser_item_count();j++){
                if(!ng_open_floor(j))return 28;
                if(ng_grid()){ng_render(-1);ng_frame();}
                device_browser_back();if(g_browse_dev!=ng_find(i))return 29;
            }
        }
        device_browser_back();if(g_browse_dev>=0||g_browse_sel!=i)return 30;
    }
    return 0;
}
