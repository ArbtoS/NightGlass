"""Ergänzt die Funkübertragung der Slot-Belegung im geprüften Harmony-NG-Quellstand."""
from pathlib import Path
import sys
p=Path(sys.argv[1])/'rf_config_push.c'
s=p.read_text('utf8')
anchor='queue_name_tail(&queue[t], target_slot, 1, i, devs[d].name, 16);'
assert s.count(anchor)==1
# Pro Funkgerät ein eigenes Feld. Namen und Befehlsnummern bleiben unverändert.
s=s.replace(anchor,anchor+"""
            /* 78 ist ausschließlich die optionale Nachtglas-Zuordnung dieses Slots. */
            char layout[96]={0};
            pthread_mutex_lock(&g_map_lock);
            const cJSON *profile=cJSON_GetObjectItemCaseSensitive(get_remote_map_unlocked(target_slot),"nachtglas2");
            const cJSON *entry=cJSON_GetObjectItemCaseSensitive(profile,dev_full_ids[d]);
            if(cJSON_IsString(entry) && entry->valuestring && strlen(entry->valuestring)<sizeof layout)
                strcpy(layout,entry->valuestring);
            pthread_mutex_unlock(&g_map_lock);
            if(layout[0])queue_name_tail(&queue[t],target_slot,78,i,layout,0);""")
p.write_text(s,encoding='utf8',newline='\n')
