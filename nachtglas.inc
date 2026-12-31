/* Nachtglas 0.2. Die Tabelle entsteht aus der synchronisierten Slot-Belegung.
 * Zusätzliche Kacheln teilen nur die Anzeige, nie die Funknummerierung. */
enum { NG_MAX=MAX_RF_DEVICES*2+1, NG_NARROW=80, NG_COL=120,
       NG_TOP_STEP=91, NG_SUB_STEP=84, NG_ICON=72 };
typedef struct { int dev,rank; char kind,title[96],parent[8]; unsigned mask; bool extra; } ng_tile;
static ng_tile tiles[NG_MAX];
static int rooms,total,used,selected=-1,preview_dx;
static rf_device_t snapshot[MAX_RF_DEVICES];
static char room_title[29],device_title[29];
static int saved_count=-1;
static int ng_find(int i){return i>=0 && i<used?tiles[i].dev:-1;}
static int ng_pos(int dev){
    if(selected>=0 && ng_find(selected)==dev)return selected;
    for(int i=0;i<used;i++)if(tiles[i].dev==dev)return i;
    return -1;
}
static bool ng_room(char k){return k=='R'||k=='G';}
/* Stabile Sortierung bei gleichen Prioritäten erhält die Reihenfolge des Hubs. */
static void ng_add(ng_tile t){
    int i=used++;
    while(i>0 && tiles[i-1].rank>t.rank){tiles[i]=tiles[i-1];i--;}
    tiles[i]=t;
}
static void ng_load(void){
    if(saved_count==g_rf_device_count && !memcmp(snapshot,g_rf_devices,sizeof snapshot))return;
    saved_count=g_rf_device_count;
    memcpy(snapshot,g_rf_devices,sizeof snapshot);
    used=rooms=total=0;selected=-1;room_title[0]=device_title[0]=0;
    /* Die Slot-Einstellung gilt auch bei eingeblendetem Home-Assistant-Eintrag. */
    for(int i=0;i<saved_count;i++)if(!strcmp(snapshot[i].ng,"X|0||||!|OFF"))return;
    bool ha=false;
    for(int i=0;i<saved_count;i++){
        rf_device_t *d=&snapshot[i];
        if(remote_ha_is_device(i)){ha=true;continue;}
        ng_tile t={.dev=i,.kind='D',.rank=999};
        char buf[96], *p=buf,*f[6]={0};
        snprintf(buf,sizeof buf,"%s",d->ng);
        for(int j=0;j<6;j++)f[j]=strsep(&p,"|");
        bool valid=f[5] && !strcmp(f[5],"!") && strlen(f[0])==1 && strchr("RDGCX",*f[0]);
        /* Der abschließende Marker schützt vor abgeschnittenen Funkfragmenten. */
        if(valid && p && !room_title[0] && !device_title[0]){
            char *rt=strsep(&p,"|"),*dt=strsep(&p,"|");
            if(rt && dt && p && !strcmp(p,"!") && strlen(rt)<sizeof room_title && strlen(dt)<sizeof device_title){
                strcpy(room_title,rt);strcpy(device_title,dt);
            }
        }
        if(valid){
            t.kind=*f[0];t.rank=atoi(f[1]);if(t.rank<0 || t.rank>999)t.rank=999;
            if(t.kind=='X')continue;
            if(t.kind=='C')snprintf(t.parent,sizeof t.parent,"%s",f[3]);
            if(t.kind=='R' && *f[4])t.mask=strtoul(f[3],NULL,16);
        }
        snprintf(t.title,sizeof t.title,"%s",valid && *f[2]?f[2]:d->name);
        ng_add(t);
        if(t.mask){t.extra=true;snprintf(t.title,sizeof t.title,"%s",f[4]);ng_add(t);}
    }
    /* Verwaiste Kinder als Gerät erhalten. Gruppen mit mehr als sechs Zeilen
     * behalten die normale Befehlsliste und zeigen Kinder auf der Geräteebene. */
    for(int i=0;i<used;i++)if(tiles[i].kind=='C'){
        int parent=-1,n=0;
        for(int j=0;j<used;j++)if(tiles[j].kind=='G'&&!strcmp(snapshot[tiles[j].dev].id,tiles[i].parent))parent=tiles[j].dev;
        for(int j=0;j<used;j++)if(*tiles[j].parent&&!strcmp(tiles[j].parent,tiles[i].parent))n++;
        for(int j=0;j<g_rf_dev_cmd_count;j++)if(g_rf_dev_cmds[j].dev_idx==parent)n++;
        if(parent<0||n>6)tiles[i].kind='D';
    }
    if(ha)ng_add((ng_tile){.dev=-1,.rank=999,.kind='D',.title="Home Assistant"});
    static ng_tile sorted[NG_MAX];
    for(int j=0;j<used;j++)if(ng_room(tiles[j].kind))sorted[rooms++]=tiles[j];
    total=rooms;
    for(int j=0;j<used;j++)if(tiles[j].kind=='D')sorted[total++]=tiles[j];
    int n=total;
    for(int j=0;j<used;j++)if(tiles[j].kind=='C')sorted[n++]=tiles[j];
    memcpy(tiles,sorted,n*sizeof *tiles);
}
static bool ng_ready(void){
    if(strcmp(g_theme.name,"nachtglas")||g_is_syncing_config)return false;
    ng_load();return total>0;
}
static bool ng_rows(int *devs,int max){
    if(!ng_ready() || max<total)return false;
    for(int i=0;i<total;i++)devs[i]=tiles[i].dev;
    return true;
}
static bool ng_visible(const rf_dev_cmd_t *c){
    if(c->dev_idx!=g_browse_dev)return false;
    if(selected<0||!ng_ready()||ng_find(selected)!=g_browse_dev)return true;
    ng_tile *t=&tiles[selected];
    bool second=c->cmd_idx<32 && (t->mask & (1u<<c->cmd_idx));
    return t->extra==second;
}
static int ng_child(int k){
    if(g_browse_dev<0 || !ng_ready() || g_browse_ha)return -1;
    for(int i=total;i<used;i++)if(!strcmp(tiles[i].parent,g_rf_devices[g_browse_dev].id)&&k--==0)return i;
    return -1;
}
