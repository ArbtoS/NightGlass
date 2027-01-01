[English](INSTALL.md) · [Deutsch](INSTALL.de.md)

# NightGlass Setup · Beta 0.3 · Harmony-NG 4.1.3

**Der Assistent prüft Hub und Elite und sichert ihre Einstellungen.** Die NightGlass-Firmware ist noch nicht über Harmony-NG verfügbar. Das Setup installiert kein Raster und ändert weder Firmware noch Update-Quelle.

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

## 4. Sicherung verwenden

- **ZIP prüfen** prüft Dateistruktur und Prüfsummen. Nur eigene vertrauenswürdige Sicherungen verwenden.
- **Hub** · Die Datei `hub.json` aus dem ZIP entpacken. In der Weboberfläche des ursprünglichen Hubs unter **Einstellungen → Sicherung → Wiederherstellen** auswählen. Vor der Bestätigung den aktuellen Stand sichern. Passwörter und Schlüssel sind im Standardexport nicht enthalten.
- **Elite** · Das ZIP enthält die Einstellungen und Tastenbelegung als Referenz. Die Zuordnung in der Hub-Weboberfläche prüfen und **An Fernbedienung senden** wählen. Das Setup spielt die Dateien nicht automatisch zurück.

Bei fehlender Verbindung Adresse, USB-Netz, OpenSSH und den verwendeten Schlüssel prüfen. Bei unbekanntem Geräteschlüssel oder falscher Version anhalten. Die ZIP-Dateien enthalten keine Originalfirmware. Für die Rückkehr zur Logitech-Firmware bleibt die ursprüngliche Gerätesicherung erforderlich.
