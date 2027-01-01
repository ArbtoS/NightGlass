[English](VERSIONS.md) · [Deutsch](VERSIONS.de.md) · [NightGlass](https://github.com/ArbtoS/NightGlass/#deutsch)

# Was ändert sich?

| Stand | Hub und Weboberfläche | Elite |
|---|---|---|
| Harmony-NG 4.1.3 | Bestehende Geräte, Befehle und Aktivitäten | Das Aktivitätenraster gehört schon zur Basis. |
| Nachtglas 0.101 | Manuelle Belegung | Feste Raumzuordnung im Programm. Die frühere App musste separat geöffnet werden. |
| NightGlass 0.2 | Webeditor und Funkdienst übertragen optionale Angaben je Slot | Die integrierte Oberfläche nutzt die eigenen Geräte und verteilt bis zu acht Räume oder sechs Geräte je Seite. |
| NightGlass 0.21 | Globaler Zugang, neun Editorsprachen, Rasterschalter je Slot und gespeicherte Seitentitel | Listenansicht ohne Verlust der Zuordnung. Der Standardtitel für Räume folgt der Elite-Sprache. |
| NightGlass 0.22 | Globale Slotwahl, Zurücksetzen je Slot, originaler Gerätefilter | Elite-Programm unverändert gegenüber 0.21. |
| NightGlass 0.23 · Harmony-NG 4.1.3 | Button und Editor zeigen nach der Mod-Version den beim Bau verwendeten Quellstand. | Elite-Programm unverändert gegenüber 0.21. |
| NightGlass Setup 0.3 · Harmony-NG 4.1.3 | Windows und Linux, Geräteauswahl, Prüfung und Konfigurationsexport | Slotprüfung und lokale Sicherung. Kein Firmwarewechsel. |
| NightGlass Setup 0.31 · Harmony-NG 4.1.3 | Offizielles SSH-Deployment mit Vorprüfung und Sicherung | Prüfung von Plattform und Slot, vollständiger Entwicklerstand erforderlich. |
| NightGlass 0.4 · Harmony-NG 4.1.3 | Installer mit Hub-Anwendung für v4-time64 und Webeditor | Enthält die Elite-Anwendung für v4 in Englisch und Deutsch. |

**Praxistest** · Das Raster läuft auf Hub und Elite. Seit dem letzten Test wurden im Betrieb keine weiteren Fehler beobachtet. Die Basis von Beta 0.4 ist bereits im Einsatz.

[Build 53144848377](https://github.com/ArbtoS/NightGlass/actions/runs/53144848377) · Sechs Installer für Windows, Linux und macOS (x64 und ARM64) im Selbsttest geprüft. Beide Gerätepakete und der SSH-Probelauf am Hub wurden geprüft. Installation und Rückbau auf Hardware stehen aus.

[Setup bauen und prüfen](setup/README.de.md)

[Setup 0.31 · Build 53143035231](https://github.com/ArbtoS/NightGlass/actions/runs/53143035231) · Windows und Linux x64 gebaut und im Selbsttest geprüft. Der SSH-Probelauf mit dem Originalpaket auf dem Hub war erfolgreich. Das Setup lehnt dieses Paket als NightGlass-Stand ab. Vollständige NightGlass-Gerätepakete fehlen. Keine Installation mit dem neuen Setup auf Hardware geprüft. Die Elite benötigt hier `v4`, das geprüfte Elite-Release enthält `v4-time64`.

[Setup 0.3 · Build 53140909612](https://github.com/ArbtoS/NightGlass/actions/runs/53140909612) · Beide x64-Pakete in Deutsch und Englisch verdeckt gestartet, Archive und Programmprüfsummen geprüft. Das Windows-Paket startete zusätzlich lokal. Hub 4.1.3 über manuelle Adresse geprüft und Sicherung zurückgelesen. Die automatische Suche fand diesen Hub nicht. Elite und Gerätewechsel mit Testdaten geprüft. Die USB-Prüfung an der Elite und der Linux-Gerätetest stehen aus.

## So funktioniert die Auswahl

Wähle NightGlass direkt im Theme-Menü. Die normale Startansicht bleibt gespeichert. NightGlass nutzt automatisch das Aktivitätenraster, außer wenn die Navigationstasten eine Liste erzwingen. Ein anderes Theme stellt die normale Darstellung wieder her. Beim Zurückwechseln stehen die gespeicherten Zuordnungen wieder bereit. Der Editor bleibt unabhängig vom Theme verfügbar.

Der [Editor](nightglass.js) ergänzt die bestehende Zuordnung um `nachtglas2`. Der [Funkdienst](hub_patch.py) überträgt die Daten in Abschnitten der Namensübertragung. Die [Elite](nachtglas.inc) wertet diese beim Zeichnen aus. Ohne Zuordnung erscheinen die synchronisierten Geräte. [Vorschau und Berührung](raster.inc) verwenden dieselben Seitengrenzen. Es ist kein App-Autostart nötig.

## Updates

Die [Updateprüfung](https://github.com/Harmony-NG/harmony-ng/blob/v4.1.3/payload/scripts/update.sh) verlangt ein [signiertes Manifest](https://github.com/Harmony-NG/harmony-ng/blob/v4.1.3/payload/source/ota_verify.c). Die Adresse wählt einen Spiegel. Lasse die offizielle Quelle eingestellt. NightGlass hat keinen von der Originalversion akzeptierten Signaturschlüssel. Ein offizielles Update kann Änderungen ersetzen. Vor einem Versionswechsel die Originale wiederherstellen und die Zuordnung sichern. Auf neuer Basis erst nach erneutem Abgleich von Quellstand, Prüfsummen, Webmodul, Funkformat und Gerätetest installieren. Der private USB-Prüfdienst ist kein Teil des Downloads.

## Prüfstand

Deutsche Oberfläche auf Elite v4, Hub v4-time64 und Funkabgleich mit 15 Einträgen geprüft. Englische Variante kompiliert. Den öffentlichen Hub-Installer mit simuliertem Prozesswechsel und Rückbau getestet. Andere Gerätekombinationen und neuere Versionen sind offen.

## Rückkehr

Vor dem Rückbau den gewünschten Zielzustand festlegen. Für den Wechsel zur normalen Harmony-NG-Oberfläche genügt der Rückbau auf [Elite](GUIDE.de.md) und [Hub](BUILD.de.md). Bei fehlendem Zugriff zuerst die gerätespezifischen Wiederherstellungsanweisungen prüfen.

Der [Harmony-NG-Installer](https://github.com/Harmony-NG/harmony-ng/tree/v4.1.3/app/installer) kann bei der Erstinstallation die Originaldateien sichern. Für die Rückkehr zu Logitech die zum Gerät gehörende Sicherung bereithalten. Beim Hub in der Weboberfläche „Zur Originalfirmware zurückkehren“ auswählen, Zielgerät und Warnhinweise prüfen. Bei fehlender Oberfläche die [Hub-Anleitung zur Originalfirmware](https://github.com/Harmony-NG/harmony-ng/blob/v4.1.3/docs/FIRST_INSTALL_HUB.md) verwenden. Für die Elite gilt der [separate Rückweg](https://github.com/Harmony-NG/harmony-ng/blob/v4.1.3/docs/FIRST_INSTALL_REMOTE.md). Ein Werksreset kann die Einrichtung löschen. Ohne passende Originalsicherung abbrechen.


## GitHub-Prüfung

Täglich gleicht der [Workflow](.github/workflows/nightglas.yml) das signierte Manifest mit dem stabilen Release ab. Kompatible neuere 4.1.x-Stände werden für Hub und Elite gebaut. Eine neue Versionsreihe, ein geänderter Webclient oder ein fehlgeschlagener Bau stoppen die Freigabe. **Untested** gilt nur für automatisch an eine neue Harmony-NG-Version angepasste Stände bis zum Praxistest. Eine aktualisierte Anleitung ändert den Status nicht. Für **Stable** unter Actions → NightGlass → Run workflow auf main den Modus stable, den Tag und die vollständige Commit-ID angeben und den bestandenen Hardwaretest bestätigen. GitHub meldet beide Stände und Fehler als zugewiesenes Issue. Es erfolgt keine Geräteinstallation.

## Automatische Updatepflege

Bei neuen 4.1.x-Versionen prüft der [Workflow](.github/workflows/nightglas.yml) zunächst beide Patcher. Fehlt eine einzelne Suchzeile, kann die [Updatepflege](.github/updatepflege.py) bis zu drei eindeutige Ersetzungen vorschlagen. Das Modell wählt auf dem isolierten GitHub-Runner aus vorhandenen Quellzeilen. Die [geprüften Downloads](.github/inference.json) stammen von [llama.cpp](https://github.com/ggml-org/llama.cpp) und [Qwen](https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF). Die Inferenz läuft ohne externen KI-Dienst.

Nach einer Korrektur entstehen nur ein Entwurf und getrennte Prüfbauten. Unter **Actions → NightGlass → Lauf → Artifacts → nightglas-review** stehen Änderungsvorschlag und zweisprachige Release-Notizen 14 Tage bereit. Nach erfolgreichem Bau meldet ein Issue die Prüfsummen. Ein offener Entwurf pausiert weitere Versuche für diese Version. Nach Prüfung und Übernahme das Issue schließen und **scan** erneut starten. Mehrdeutige Treffer, größere Umbauten, neue Webmodule und Signaturfehler erfordern eine separate Prüfung.

**repair-test** simuliert eine veraltete Deklaration. Auf Basis 4.1.3 müssen nach der Reparatur die drei Referenzprüfsummen übereinstimmen. Der Test erzeugt keinen Release.
