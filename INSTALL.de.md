[English](INSTALL.md) · [Deutsch](INSTALL.de.md)

# NightGlass Setup

**Passende Beta wählen** · Die Harmony-NG-Version im Dateinamen hinter `HNG-` muss exakt mit der installierten Harmony-NG-Version auf Hub und Elite übereinstimmen. Die NightGlass-Betanummer hat eine eigene Zählung. Bei unterschiedlichen Ständen oder fehlendem passenden Download anhalten.

**Voraussetzungen** · Eingerichteter Harmony-NG-Hub und Elite, eigener SSH-Schlüssel, OpenSSH und die ursprünglichen Gerätesicherungen. Das Setup enthält beide Anwendungspakete. Die Update-Quelle bleibt unverändert. Kein Wechsel von Kernel oder Geräteplattform. „Untested“ kennzeichnet ausschließlich automatisch erstellte Anpassungen an neue Harmony-NG-Versionen, deren Praxistest noch aussteht.

## Was ändert sich?

**Das zusätzliche Raster für Räume und Geräte funktioniert nur mit dem Theme NightGlass auf der Elite.** Der Schalter im Webeditor allein genügt nicht. Bei einem Wechsel zu einem anderen Theme erscheint wieder die normale Harmony-NG-Geräteansicht. Die Zuordnung bleibt gespeichert. Zum Zurückwechseln NightGlass auswählen und bei Bedarf das Raster im Editor wieder einschalten, speichern und an die Elite senden.

NightGlass ergänzt die installierte Harmony-NG-Version. Die vorhandenen Funktionen wie Aktivitäten, Gerätebefehle, Tastenbelegungen und Synchronisierung bleiben verfügbar. Das Aktivitätenraster gehört bereits zu Harmony-NG. NightGlass wählt dafür automatisch die Rasteransicht, andere Themes verwenden die gespeicherte Layoutwahl. Im Alltagstest auf Hub und Elite sind seit dem letzten Test des Rasters keine weiteren Fehler aufgefallen. Die Installation mit dem neuen Setup wurde bisher im Probelauf am Hub geprüft.

## 1. Herunterladen

1. [NightGlass-Releases](https://github.com/ArbtoS/NightGlass/releases) öffnen.
2. Die passende Harmony-NG-Basis auswählen und **Assets** aufklappen. Das ZIP **NightGlass-Setup** für Betriebssystem und Prozessor herunterladen. Für Intel und AMD gilt **x64**, für Apple Silicon und ARM-PCs **arm64**.
3. Das ZIP vollständig entpacken. Es enthält die Anwendung, Prüfsummen und Anleitungen. Ein separater Gerätedownload ist nicht erforderlich.

## 2. Starten

**Windows** · `NightGlass-Setup.exe` öffnen.

**macOS** · `NightGlass-Setup.dmg` öffnen. Die App nach „Programme“ kopieren und starten.

**Linux** · Im entpackten Ordner ein Terminal öffnen und beide Zeilen ausführen.

```bash
chmod +x NightGlass-Setup.AppImage
./NightGlass-Setup.AppImage --appimage-extract-and-run
```

Das Setup startet auf Englisch. Für die folgenden Schritte **Deutsch** wählen. Die Beta besitzt keine Herausgebersignatur für Windows oder Apple-Notarisierung. Bei einer Sperre die Freigabe prüfen.

## 3. Geräte prüfen und sichern

1. Den PC mit dem Netzwerk des Hubs verbinden. Für die Elite das USB-Datenkabel anschließen und die Fernbedienung aufwecken.
2. Die Suche abwarten. Bei **Hub** oder **Elite** die gewünschte Adresse auswählen oder direkt überschreiben. Für den Hub die Adresse aus dem Router verwenden. Die Elite verwendet üblicherweise `192.168.2.1` über USB. Die Suche schlägt diese Adresse bei passendem USB-Netz vor. Erst die Prüfung bestätigt die Plattform.
3. Bei Bedarf unter **SSH-Schlüssel → Auswählen** die eigene Schlüsseldatei auswählen. Sie bleibt auf dem PC. Vor dem ersten Zugriff muss der Geräteschlüssel bereits als vertrauenswürdig bekannt sein.
4. Neben dem gewünschten Gerät **Prüfen** anklicken. Bei Erfolg erscheinen Plattform und Version, bei der Elite auch der Slot. Nach jeder Adressänderung erneut prüfen.
5. **Sichern** anklicken und einen privaten lokalen Ordner wählen. Die ZIP-Datei ist unverschlüsselt. Erst nach **ZIP gespeichert und geprüft** ist die Sicherung abgeschlossen. Für das zweite Gerät die Schritte wiederholen.

## 4. NightGlass installieren

1. Die angezeigte Basis mit beiden Prüfergebnissen vergleichen. Nur bei passender Version und Plattform fortfahren.
2. Aktivitäten, Updates und USB-Wächter beenden. Am Hub **Prüfen → Hub installieren** wählen und einen privaten Sicherungsordner festlegen.
3. Zieladresse und Version kontrollieren und bestätigen. Das Originalwerkzeug kann weitere Dienste und Startdateien ändern. Strom und Verbindung bis zur Abschlussmeldung halten. Nach **Programm geprüft** die Weboberfläche neu laden und NightGlass sowie die bisherigen Geräte prüfen.
4. **Prüfen → Elite installieren** wählen. Sicherungsordner wählen und Ziel samt Slot bestätigen. Die Elite kann neu starten. USB angeschlossen lassen.
5. Auf der Elite das Design **NightGlass** auswählen. Im Hub den belegten Slot öffnen, ein Gerät zuordnen und die Belegung senden. Unter **DEVICES** vor und zurück wischen.

Bei fehlender Bestätigung weder neu starten noch den Vorgang wiederholen. Die Verbindung halten und den Zustand prüfen. Bei einer Teilinstallation wird das andere Gerät nicht automatisch verändert. Die Konfigurationssicherung allein macht einen Programmwechsel nicht rückgängig.

## 5. Sicherung verwenden

- **ZIP prüfen** prüft Dateistruktur und Prüfsummen. Nur eigene vertrauenswürdige Sicherungen verwenden.
- **Hub** · Die Datei `hub.json` aus dem ZIP entpacken. In der Weboberfläche des ursprünglichen Hubs unter **Einstellungen → Sicherung → Wiederherstellen** auswählen. Vor der Bestätigung den aktuellen Stand sichern. Passwörter und Schlüssel sind im Standardexport nicht enthalten.
- **Elite** · Das ZIP enthält die Einstellungen und Tastenbelegung als Referenz. Die Zuordnung in der Hub-Weboberfläche prüfen und **An Fernbedienung senden** wählen. Das Setup spielt die Dateien nicht automatisch zurück.

Bei fehlender Verbindung Adresse, USB-Netz, OpenSSH und den verwendeten Schlüssel prüfen. Bei unbekanntem Geräteschlüssel oder falscher Version anhalten. Die ZIP-Dateien enthalten keine Originalfirmware. Für die Rückkehr zur Logitech-Firmware bleibt die ursprüngliche Gerätesicherung erforderlich.
