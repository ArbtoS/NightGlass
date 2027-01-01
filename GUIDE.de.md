[English](GUIDE.md) · [Deutsch](GUIDE.de.md) · [NightGlass](https://github.com/ArbtoS/NightGlass/#deutsch) · [Lokale Installation Schritt für Schritt](LOCAL.de.md)

# Vom Quellcode zur Elite

[Hub](HUB.de.md) · [NightGlass](ROOMS.de.md)

## 1. Referenz bauen

- Windows x64 mit PowerShell, OpenSSH und Python 3.14 mit dem Launcher `py`. Getestet mit Python 3.14.10 und ziglang 0.14.1.
- PowerShell im entpackten Ordner mit `make.py` öffnen. Einen kurzen lokalen Pfad wählen.
- Die Befehle erstellen eine eigene Python-Umgebung außerhalb des Projekts und laden die benötigten Dateien aus dem Internet.

```powershell
$envDir = Join-Path $env:LOCALAPPDATA 'AI_Projekte\Python\NachtglasReference02'
py -3.14 -m venv $envDir
$python = Join-Path $envDir 'Scripts\python.exe'
& $python -V
& $python -m pip install -r requirements.txt
& $python -B -X utf8 make.py de
& $python -B -X utf8 make.py en
```

[make.py](make.py) baut beide Varianten getrennt. [build.py](build.py) lädt den [Tag 4.1.3](https://github.com/Harmony-NG/harmony-ng/tree/v4.1.3), prüft [SHA-256](source.sha256), ersetzt nur eindeutige Stellen und kompiliert für ARMv5. [atomics.c](atomics.c) ergänzt drei 32-Bit-Operationen. Bei Prüffehlern anhalten, alte Ausgaben nicht verwenden. Die Vergleichswerte gelten für den geprüften Windows-Build. Andere Dateireihenfolgen oder Compiler können abweichen.

Jeder erfolgreiche Lauf erzeugt unter `out/reference/de/` bzw. `out/reference/en/` die Dateien `remote_ui`, `remote_ui.sha256`, `Nachtglas.patch` und `nachtglas.tar.gz`. Der Patch dokumentiert die Änderungen und ist bereits im Programm enthalten. Die Prüfsumme gilt für das Programm. Das komprimierte Design kann andere Zeitstempel haben. Vergleiche mit [DE](remote_ui.sha256) oder [EN](remote_ui.en.sha256). Der Sprachparameter übersetzt die zusätzlichen Rastertexte. Stelle die Systemsprache der Elite separat passend ein. Hub-Namen und Funkbefehle bleiben erhalten.

## 2. Belegung prüfen

Die [Elite](https://github.com/Harmony-NG/harmony-ng/blob/v4.1.3/docs/REMOTE.md) über USB-Ethernet verbinden. `harmony-remote` steht für die eigene Elite. Einen SSH-Alias einrichten oder den Namen in allen Befehlen durch `Benutzer@Adresse` ersetzen. Geräteidentität und SSH-Fingerabdruck prüfen. Für jeden Versuch einen neuen privaten Sicherungsordner verwenden.

```powershell
$backup = Join-Path $env:LOCALAPPDATA ("Nachtglas-Backup-" + (Get-Date -Format yyyyMMdd-HHmmss))
New-Item -ItemType Directory -Path $backup -ErrorAction Stop
ssh harmony-remote 'cd /data && cat platform && grep "Starting Harmony" /tmp/remote_ui.log | tail -1 && df -k /data && sha256sum remote_ui remote_settings.conf remote_rf_config.json'
foreach ($file in 'remote_ui','remote_settings.conf','remote_rf_config.json') {
    scp -O "harmony-remote:/data/$file" $backup
    if ($LASTEXITCODE) { throw $file }
    Get-FileHash (Join-Path $backup $file)
}

```

Vergleiche alle drei Hashes mit der Elite. Nur bei Übereinstimmung, Plattform v4, Version 4.1.3, mindestens 4096 KiB frei und funktionierendem Rückweg fortfahren. Sichere auch die Hub-Konfiguration und eigene Symbole vor Änderungen.

**Hier anhalten.** PowerShell geöffnet lassen. Jetzt unter Linux den [Hub vorbereiten](BUILD.de.md). Nach der Meldung `ACTIVE` hier mit Abschnitt 3 fortfahren.

## 3. Design und Test

Erst nach `ACTIVE` auf dem [Hub](BUILD.de.md#2-hub-installieren) fortfahren. Für die englische Variante unten `out/reference/en` wählen.

Installiere das [Design](https://github.com/Harmony-NG/harmony-ng/blob/v4.1.3/docs/REMOTE_THEMES.md) aus dem Paket. Wenn der Zielordner bereits existiert, sichere und prüfe ihn zuerst. Die Befehle brechen bei vorhandenem Ordner ab. Führe die Blöcke einzeln aus und stoppe bei jedem Fehler. Kein paralleles Update, kein USB-Wächter, keine Synchronisierung.

```powershell
$dir = 'out/reference/de'
scp -O "$dir/nachtglas.tar.gz" harmony-remote:/tmp/nachtglas.tar.gz
if ($LASTEXITCODE) { throw 'SCP' }
ssh harmony-remote 'cd /data/themes && mkdir nachtglas && cd nachtglas && tar xzf /tmp/nachtglas.tar.gz && ls'
```

Erwartet werden manifest.json und theme.json. Wähle auf der Elite das Design NightGlass. Synchronisiere die Belegung, wecke die Elite auf und warte auf einen stabilen Funkkontakt. Gibt es bereits einen Arbeitsordner, kläre erst dessen Herkunft. Die Programme bleiben für den Test im temporären Speicher.

```powershell
ssh harmony-remote 'mkdir /tmp/nachtglas-usb && grep -E "^(slot|theme|layout)=" /data/remote_settings.conf'
if ($LASTEXITCODE) { throw 'SSH' }
Get-FileHash "$dir/remote_ui", './apply.sh'
scp -O "$dir/remote_ui" harmony-remote:/tmp/nachtglas-usb/ui
if ($LASTEXITCODE) { throw 'SCP' }
scp -O apply.sh harmony-remote:/tmp/nachtglas-usb/apply.sh
if ($LASTEXITCODE) { throw 'SCP' }
ssh harmony-remote 'cd /tmp/nachtglas-usb && sha256sum ui apply.sh && sh -n apply.sh'
```

Die angezeigte Slotnummer muss zur ausgewählten Elite im Hub passen. Die interne Kennung bleibt `theme=nachtglas`. Beide Prüfsummen vergleichen.

```powershell
ssh harmony-remote 'cd /tmp/nachtglas-usb && chmod 700 ui && timeout 15 ./ui --check && timeout 25 ./ui --nachtglas-test > frames && wc -c frames'
if ($LASTEXITCODE) { throw 'Self-test' }
```

Erforderlich sind ein erfolgreicher Test und ein positives Vielfaches von 153600 Bytes (240 × 320 × 2 je Bild). Die Bildanzahl hängt von deiner Belegung ab.

## 4. Wechsel und Rückbau

Das [Installationsskript](apply.sh) prüft beide Programme und die Prozess-ID. Es hält die bisherige Datei als Hardlink vor und erwartet einen neuen stabilen Prozess, eine gemeldete Anzahl von Aktionen, Touchscreen und Funkbericht. Bei ausbleibender Bestätigung stellt es nach der Prüffrist die alte Version wieder her. Ein Abbruch der Stromversorgung oder ein konkurrierendes Update kann den Rückbau verhindern. Halte USB angeschlossen. Nutze die folgenden Befehle nur bei geprüftem Backup und funktionsfähigem Harmony-NG-Supervisor.

```powershell
$old = (Get-FileHash "$backup/remote_ui").Hash.ToLowerInvariant()
$new = (Get-FileHash "$dir/remote_ui").Hash.ToLowerInvariant()
$proc = ssh harmony-remote 'pidof remote_ui'
if ($LASTEXITCODE -or "$proc" -notmatch '^[0-9]+$' -or $old -eq $new) { throw 'Check state' }
ssh harmony-remote "cd /tmp/nachtglas-usb && test ! -e result && sh apply.sh $old $new $proc"
$applyExit = $LASTEXITCODE
$result = ssh harmony-remote 'cat /tmp/nachtglas-usb/result'
if ($LASTEXITCODE -or !(($applyExit -eq 0 -and $result -eq 'OK') -or ($applyExit -eq 1 -and $result -eq 'ROLLBACK'))) { throw 'Check result and remote_ui.log' }
$result
ssh harmony-remote 'sha256sum /data/remote_ui /proc/$(pidof remote_ui)/exe'
```

Bei **OK** müssen beide Hashes mit $new übereinstimmen. Bei **ROLLBACK** müssen beide $old entsprechen. Bei fehlendem Ergebnis oder Abweichung angeschlossen lassen und /tmp/remote_ui.log sowie /data/remote_ui.ng-prev prüfen. Bei instabilem Funk zuerst den Hub näher bringen. Kein blindes Wiederholen.

Teste ohne Schaltbefehl ACTIVITIES, DEVICES, Räume → Geräte → Einstellungen → Geräte → Räume und eine abgebrochene Geste. Kontrolliere die Titel und die untere Kante. Nach Erfolg können die eigens hochgeladenen temporären Dateien und frames entfernt werden. Sichere die alte Oberfläche weiter. Für den gewollten Rückbau bei intakter SSH-Verbindung und funktionierendem Supervisor das geprüfte Original bereitstellen.

```powershell
scp -O "$backup/remote_ui" harmony-remote:/tmp/nachtglas-restore
if ($LASTEXITCODE) { throw 'SCP' }
ssh harmony-remote 'sha256sum /tmp/nachtglas-restore /data/remote_ui'
```

Nur bei $old und $new in dieser Reihenfolge, unveränderter Basisversion und ohne laufende Updates fortfahren.

```powershell
ssh harmony-remote 'cd /data && test ! -e remote_ui.restore && cp /tmp/nachtglas-restore remote_ui.restore && chmod 755 remote_ui.restore && cmp /tmp/nachtglas-restore remote_ui.restore && mv remote_ui.restore remote_ui && sync && kill -TERM $(pidof remote_ui)'
Start-Sleep -Seconds 20
ssh harmony-remote 'sha256sum /data/remote_ui /proc/$(pidof remote_ui)/exe'
```

Beide Werte müssen wieder $old entsprechen. Wähle das vorherige Design. Bei einem Firmwareupdate die neue Version separat prüfen und neu bauen. Die hier beschriebenen manuellen Befehle sind als zusammenhängender Ablauf auf einer fremden Elite ungeprüft.
