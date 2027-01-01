[English](INSTALL.md) · [Deutsch](INSTALL.de.md)

# NightGlass Setup · Beta 0.31 · Harmony-NG 4.1.3

**Voraussetzung für die Installation** · Ein vollständiger, vertrauenswürdiger NightGlass-Entwicklerstand 0.23 für das jeweilige Gerät auf Basis von Harmony-NG 4.1.3. Das Setup enthält die offiziellen SSH-Werkzeuge. Ein gewöhnliches Harmony-NG-Release, das NightGlass-Quellarchiv oder einzelne Programmdateien reichen nicht aus.

**Vor dem Start** · Den Gerätebestand und die zugehörigen Originalsicherungen prüfen. Nur bereits eingerichtete Geräte verwenden. Kein Werksreset, Kernelwechsel oder Wechsel der Update-Quelle. Die erste Version mit Installation ist eine ungetestete Hardware-Beta.

## 1. Herunterladen

1. Bei GitHub anmelden und [NightGlass Setup](https://github.com/ArbtoS/NightGlass/actions/workflows/setup.yml) öffnen. Dafür ist Zugriff auf das private Repository erforderlich.
2. Den neuesten erfolgreichen Lauf auf **main** öffnen. Unter **Artifacts** das ZIP für **Windows-x64** oder **Linux-x64** herunterladen.
3. Das ZIP vollständig entpacken. Es enthält die Anwendung, die Anleitung und die Prüfsumme.

## 2. Starten

**Windows x64** · `NightGlass-Setup.exe` doppelt anklicken. Die Beta ist nicht mit einem Windows-Herausgeberzertifikat signiert. Bei einer Sperre die Herkunft und Freigabe prüfen.

**Linux x64** · Im entpackten Ordner ein Terminal öffnen und beide Zeilen ausführen.

```bash
chmod +x NightGlass-Setup.AppImage
./NightGlass-Setup.AppImage --appimage-extract-and-run
```

Das Fenster **NightGlass Setup** öffnet sich. Über **Deutsch** oder **English** lässt sich die Sprache wechseln.

## 3. Geräte prüfen und sichern

Vorausgesetzt werden ein bereits eingerichteter Harmony-NG-Hub (v4-time64) oder eine Elite (v4) mit Version 4.1.3, OpenSSH und der bei der Ersteinrichtung verwendete SSH-Schlüssel. Die Geräte können einzeln geprüft werden.

1. Den PC mit dem Netzwerk des Hubs verbinden. Für die Elite das USB-Datenkabel anschließen und die Fernbedienung aufwecken.
2. Die Suche abwarten. Bei **Hub** oder **Elite** die gewünschte Adresse auswählen oder direkt überschreiben. Für den Hub die Adresse aus dem Router verwenden. Die Elite verwendet üblicherweise `192.168.2.1` über USB. Die Suche schlägt diese Adresse bei passendem USB-Netz vor. Erst die Prüfung bestätigt die Plattform.
3. Bei Bedarf unter **SSH-Schlüssel → Auswählen** die eigene Schlüsseldatei auswählen. Sie bleibt auf dem PC. Vor dem ersten Zugriff muss der Geräteschlüssel bereits als vertrauenswürdig bekannt sein.
4. Neben dem gewünschten Gerät **Prüfen** anklicken. Bei Erfolg erscheinen Plattform und Version, bei der Elite auch der Slot. Nach jeder Adressänderung erneut prüfen.
5. **Sichern** anklicken und einen privaten lokalen Ordner wählen. Die ZIP-Datei ist unverschlüsselt. Erst nach **ZIP gespeichert und geprüft** ist die Sicherung abgeschlossen. Für das zweite Gerät die Schritte wiederholen.

## 4. NightGlass installieren

1. Beide Geräte prüfen. Der Hub benötigt `v4-time64` mit Kernel 6.18, die Elite `v4`. Die Plattform in `bin/platform` muss exakt zum Gerät passen. Bei fehlendem passenden Paket anhalten.
2. Aktivitäten, laufende Updates und USB-Wächter beenden. Am Hub **Prüfen → Hub installieren** wählen. Im ersten Dialog den vollständigen Hub-Ordner mit `VERSION`, `bin` und `www` auswählen. Im zweiten Dialog einen privaten Sicherungsordner festlegen.
3. Zieladresse und Version kontrollieren und bestätigen. Das Originalwerkzeug kann weitere Dienste und Startdateien ändern. Strom und Verbindung bis zur Abschlussmeldung halten. Nach **Programm geprüft** die Weboberfläche neu laden und NightGlass sowie die bisherigen Geräte prüfen.
4. **Prüfen → Elite installieren** wählen. Den vollständigen Elite-Ordner mit `VERSION`, `bin` und den Startskripten auswählen. Sicherungsordner wählen und Ziel samt Slot bestätigen. Die Elite kann neu starten. USB angeschlossen lassen.
5. Auf der Elite das Design **NightGlass** auswählen. Im Hub den belegten Slot öffnen, ein Gerät zuordnen und die Belegung senden. Unter **DEVICES** vor und zurück wischen.

Bei fehlender Bestätigung weder neu starten noch den Vorgang wiederholen. Die Verbindung halten und den Zustand prüfen. Bei einer Teilinstallation wird das andere Gerät nicht automatisch verändert. Die Konfigurationssicherung allein macht einen Programmwechsel nicht rückgängig.

## 5. Sicherung verwenden

- **ZIP prüfen** prüft Dateistruktur und Prüfsummen. Nur eigene vertrauenswürdige Sicherungen verwenden.
- **Hub** · Die Datei `hub.json` aus dem ZIP entpacken. In der Weboberfläche des ursprünglichen Hubs unter **Einstellungen → Sicherung → Wiederherstellen** auswählen. Vor der Bestätigung den aktuellen Stand sichern. Passwörter und Schlüssel sind im Standardexport nicht enthalten.
- **Elite** · Das ZIP enthält die Einstellungen und Tastenbelegung als Referenz. Die Zuordnung in der Hub-Weboberfläche prüfen und **An Fernbedienung senden** wählen. Das Setup spielt die Dateien nicht automatisch zurück.

Bei fehlender Verbindung Adresse, USB-Netz, OpenSSH und den verwendeten Schlüssel prüfen. Bei unbekanntem Geräteschlüssel oder falscher Version anhalten. Die ZIP-Dateien enthalten keine Originalfirmware. Für die Rückkehr zur Logitech-Firmware bleibt die ursprüngliche Gerätesicherung erforderlich.
