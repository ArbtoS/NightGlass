[English](VERSIONS.md) · [Deutsch](VERSIONS.de.md) · [NightGlas](README.de.md)

# Was ändert sich?

| Stand | Hub und Weboberfläche | Elite |
|---|---|---|
| Harmony-NG 4.1.3 | Bestehende Geräte, Befehle und Aktivitäten | Das Aktivitätenraster gehört schon zur Basis. |
| Nachtglas 0.101 | Manuelle Belegung | Feste Raumzuordnung im Programm. Die frühere App musste separat geöffnet werden. |
| NightGlas 0.2 | Webeditor und Funkdienst übertragen optionale Angaben je Slot | Die integrierte Oberfläche nutzt die eigenen Geräte und verteilt bis zu acht Räume oder sechs Geräte je Seite. |
| NightGlas 0.21 | Globaler Zugang, neun Editorsprachen, Rasterschalter je Slot und gespeicherte Seitentitel | Listenansicht ohne Verlust der Zuordnung. Der Standardtitel für Räume folgt der Elite-Sprache. |
| NightGlas 0.22 | Globale Slotwahl, Zurücksetzen je Slot, originaler Gerätefilter | Elite-Programm unverändert gegenüber 0.21. |
| NightGlas 0.23 · Harmony-NG 4.1.3 | Button und Editor zeigen nach der Mod-Version den beim Bau verwendeten Quellstand. | Elite-Programm unverändert gegenüber 0.21. |

## So funktioniert die Auswahl

Wähle NightGlas direkt im Theme-Menü. Die normale Startansicht bleibt gespeichert. NightGlas nutzt automatisch das Aktivitätenraster, außer wenn die Navigationstasten eine Liste erzwingen. Ein anderes Theme stellt die normale Darstellung wieder her. Beim Zurückwechseln stehen die gespeicherten Zuordnungen wieder bereit. Der Editor bleibt unabhängig vom Theme verfügbar.

Der [Editor](nightglass.js) ergänzt die bestehende Zuordnung um `nachtglas2`. Der [Funkdienst](hub_patch.py) überträgt die Daten in Abschnitten der Namensübertragung. Die [Elite](nachtglas.inc) wertet diese beim Zeichnen aus. Ohne Zuordnung erscheinen die synchronisierten Geräte. [Vorschau und Berührung](raster.inc) verwenden dieselben Seitengrenzen. Es ist kein App-Autostart nötig.

## Updates

Die [Updateprüfung](https://github.com/Harmony-NG/harmony-ng/blob/v4.1.3/payload/scripts/update.sh) verlangt ein [signiertes Manifest](https://github.com/Harmony-NG/harmony-ng/blob/v4.1.3/payload/source/ota_verify.c). Die Adresse wählt einen Spiegel. Lasse die offizielle Quelle eingestellt. NightGlas hat keinen von der Originalversion akzeptierten Signaturschlüssel. Ein offizielles Update kann Änderungen ersetzen. Vor einem Versionswechsel die Originale wiederherstellen und die Zuordnung sichern. Auf neuer Basis erst nach erneutem Abgleich von Quellstand, Prüfsummen, Webmodul, Funkformat und Gerätetest installieren. Der private USB-Prüfdienst ist kein Teil des Downloads.

## Prüfstand

Deutsche Oberfläche auf Elite v4, Hub v4-time64 und Funkabgleich mit 15 Einträgen geprüft. Englische Variante kompiliert. Den öffentlichen Hub-Installer mit simuliertem Prozesswechsel und Rückbau getestet. Andere Gerätekombinationen und neuere Versionen sind offen.
