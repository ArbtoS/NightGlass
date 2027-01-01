<a name="english"></a>

[English](#english) · [Deutsch](#deutsch)

# NightGlass · Beta 0.4

I wanted to swipe through rooms and devices on my Harmony Elite as smoothly as I could through activities. At first, every change to the grid meant editing the source code. Now NightGlass reads my devices directly from Harmony-NG. I choose how to group them and name the pages in my browser.

<p align="center">
  <a href="media/NightGlas-Elite.mp4"><img src="media/activities.jpg" width="29%" alt="Activities"> <img src="media/rooms.jpg" width="29%" alt="Rooms"> <img src="media/devices.jpg" width="29%" alt="Devices"></a><br>
  <a href="media/NightGlas-Elite.mp4"><strong>▶ NightGlass on the Harmony Elite · 18 seconds</strong></a>
</p>

## Windows, Linux and macOS

**[Downloads](https://github.com/ArbtoS/NightGlass/releases) · [Setup guide](INSTALL.md)** · Select a hub and Elite, correct addresses, check compatibility and back up settings. Download only the package for your operating system.

**Compatibility** · The base after `HNG-` in the package name must match the installed Harmony-NG version on both devices. Both device packages are included. Keep the [update source](HUB.md) unchanged.

**The additional room and device grid requires the NightGlass theme on the Elite.** The web editor switch alone cannot enable it. Switching themes restores the standard Harmony-NG device view and keeps the mapping. To return, select NightGlass again. If needed, enable the grid in the editor, save and sync the Elite.

NightGlass extends the installed Harmony-NG version. Existing functions such as activities, device commands, button assignments and synchronization remain available. Harmony-NG already includes the activity grid. NightGlass selects that layout automatically. Other themes use the saved layout preference. No further issues have been observed in everyday use since the last grid test on the hub and Elite. “Untested” refers to installation with the new setup program.

## Where to find NightGlass

| Location | Action |
| --- | --- |
| Elite | Select **NightGlass** in the theme picker. Press **DEVICES** to open the overview. |
| Hub web interface | Open **Settings → Remotes → Harmony Elite → NightGlass**. Look below **Home screen layout**. |
| Shortcut | Select **NightGlass** at the bottom left of any page. Check the **Slot** if several remotes are paired. |

## From the editor to the Elite

1. Enable the grid for rooms and devices. Under **Page titles**, enter custom names or leave both fields blank for the defaults.
2. Expand a device. Set **Display** to **Room**, **Label** to “Study” and **Order** to 2. For the TV, choose **Device** and 1.
3. Select **Save layout**. Wait for confirmation, choose **Close**, then **Send to remote**. Wake the Elite.

![Example mapping with five rooms and four devices](media/layout.svg)

“Study” appears at the top right of the rooms page. “TV” appears at the top left of the next page. Lower numbers come first within each section. Gaps in the numbers do not leave empty tiles. A new page starts after eight rooms or six devices. Swipe both ways under **DEVICES**.

**Restore the list** · Turn off the grid, save and sync. The mapping stays available. **Clear NightGlass for this slot** removes the mapping and page titles for the selected slot after confirmation. Devices and activities remain available.

[Room setup and limits](ROOMS.md) · [Home Assistant and MQTT](HA.md) · [Icon gallery](icons/README.md) · [37 PNG icons as ZIP](https://github.com/ArbtoS/NightGlass/releases/download/v0.2-beta/NightGlas-Icons-0.2.zip) · [Icon import](ROOMS.md#icons)

## Recovery

- **Remove NightGlass** · Restore the original files for the same Harmony-NG version on the [Elite](GUIDE.md) first, then on the [hub](BUILD.md).
- **Restore settings** · Select the configuration file under **Settings → Backup → Restore**.
- **Logitech firmware** · The hub requires the original firmware backup made during installation. A configuration backup alone is insufficient. [Recovery with Harmony-NG tools](VERSIONS.md#recovery)

## Development

[Hub and web interface](BUILD.md) · [Elite](GUIDE.md) · [Versions](VERSIONS.md)

## Acknowledgements

NightGlass is an independent project by **ArbtoS**. ArbtoS designed the room and device grid, defined its appearance and tested it on the hub and Elite.

Thank you to **iranl**, the [Harmony-NG team](https://github.com/Harmony-NG/harmony-ng) and all [contributors](https://github.com/Harmony-NG/harmony-ng/graphs/contributors) for the web interface, radio synchronization and deployment tools.

## Sources and licenses

**Developed with [OpenAI Codex](https://openai.com/codex/)** · Codex assisted with the grid and web editor, desktop installers, automated tests and bilingual documentation. NightGlass runs without an OpenAI account. [Terms of use](https://openai.com/policies/eu-terms-of-use/) · Desktop version 26.1218.14179.0 was used during beta 0.4 development.

[Software · PolyForm Noncommercial](https://polyformproject.org/licenses/noncommercial/1.0.0) · [Documentation and icons · CC BY-NC-SA](https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode.en) · [License information including Harmony-NG](LICENSE.md)

---

<a name="deutsch"></a>

[English](#english) · [Deutsch](#deutsch)

# NightGlass · Beta 0.4

Ich wollte auf meiner Harmony Elite durch Räume und Geräte genauso flüssig wischen wie durch die Aktivitäten. Anfangs musste ich für jede Änderung am Raster den Quellcode anpassen. Heute übernimmt NightGlass die Geräte direkt aus Harmony-NG. Wie ich sie aufteile und wie die Seiten heißen, lege ich im Browser fest.

<p align="center">
  <a href="media/NightGlas-Elite.mp4"><img src="media/activities.jpg" width="29%" alt="Aktivitäten"> <img src="media/rooms.jpg" width="29%" alt="Räume"> <img src="media/devices.jpg" width="29%" alt="Geräte"></a><br>
  <a href="media/NightGlas-Elite.mp4"><strong>▶ NightGlass auf der Harmony Elite · 18 Sekunden</strong></a>
</p>

## Windows, Linux und macOS

**[Downloads](https://github.com/ArbtoS/NightGlass/releases) · [Installationsanleitung](INSTALL.de.md)** · Hub und Elite auswählen, Adressen korrigieren, Kompatibilität prüfen und Einstellungen sichern. Auf dem PC wird nur das Paket für das eigene Betriebssystem benötigt.

**Kompatibilität** · Die Basis hinter `HNG-` im Paketnamen muss zur installierten Harmony-NG-Version auf Hub und Elite passen. Beide Gerätepakete sind enthalten. Die [Update-Quelle](HUB.de.md) bleibt unverändert.

**Das zusätzliche Raster für Räume und Geräte funktioniert nur mit dem Theme NightGlass auf der Elite.** Der Schalter im Webeditor allein genügt nicht. Bei einem Wechsel zu einem anderen Theme erscheint wieder die normale Harmony-NG-Geräteansicht. Die Zuordnung bleibt gespeichert. Zum Zurückwechseln NightGlass auswählen und bei Bedarf das Raster im Editor wieder einschalten, speichern und an die Elite senden.

NightGlass ergänzt die installierte Harmony-NG-Version. Die vorhandenen Funktionen wie Aktivitäten, Gerätebefehle, Tastenbelegungen und Synchronisierung bleiben verfügbar. Das Aktivitätenraster gehört bereits zu Harmony-NG. NightGlass wählt dafür automatisch die Rasteransicht, andere Themes verwenden die gespeicherte Layoutwahl. Im Alltagstest auf Hub und Elite sind seit dem letzten Test des Rasters keine weiteren Fehler aufgefallen. Die Kennzeichnung „Untested“ betrifft die Installation mit dem neuen Setup.

## Wo finde ich NightGlass?

| Ort | Bedienung |
| --- | --- |
| Elite | In der Designauswahl **NightGlass** aktivieren. Mit **DEVICES** die Übersicht öffnen. |
| Hub im Browser | **Einstellungen → Fernbedienungen → Harmony Elite → NightGlass**. Der Eintrag steht unter **Startbildschirm-Layout**. |
| Schnellzugriff | **NightGlass** unten links öffnet denselben Editor. Bei mehreren Fernbedienungen den **Slot** prüfen. |

## Vom Webeditor zur Elite

1. **Raster für Räume und Geräte** einschalten. Unter **Seitentitel** eigene Namen eintragen oder beide Felder für die Standardtitel leer lassen.
2. Den Pfeil neben einem Gerät anklicken. Als **Anzeige** beispielsweise **Raum** wählen, **Anzeigename** auf „Büro“ setzen und **Reihenfolge** auf 2. Beim Fernseher **Gerät** und 1 wählen.
3. **Zuordnung speichern** anklicken. Nach der Bestätigung **Schließen** und **An Fernbedienung senden** wählen. Die Elite aufwecken.

![Beispiel mit fünf Räumen und vier Geräten](media/layout.de.svg)

„Büro“ erscheint auf der Raumseite oben rechts, „TV“ auf der nächsten Seite oben links. Kleinere Zahlen kommen je Bereich zuerst. Lücken in der Nummerierung erzeugen keine leeren Kacheln. Nach acht Räumen oder sechs Geräten beginnt eine weitere Seite. Unter **DEVICES** in beide Richtungen wischen.

**Liste wiederherstellen** · Raster ausschalten, speichern und senden. Die Zuordnung bleibt erhalten. **NightGlass für diesen Slot löschen** entfernt dagegen nach Bestätigung auch die Seitentitel und die gespeicherte Zuordnung dieses Slots. Geräte und Aktivitäten bleiben erhalten.

[Raumaufteilung und Grenzen](ROOMS.de.md) · [Home Assistant und MQTT](HA.de.md) · [Symbolübersicht](icons/README.de.md) · [37 PNG-Symbole als ZIP](https://github.com/ArbtoS/NightGlass/releases/download/v0.2-beta/NightGlas-Icons-0.2.zip) · [Symbolimport](ROOMS.de.md#symbole)

## Wiederherstellung

- **NightGlass entfernen** · Zuerst [Elite](GUIDE.de.md), danach [Hub](BUILD.de.md) mit den gesicherten Originaldateien derselben Harmony-NG-Version zurücksetzen.
- **Konfiguration wiederherstellen** · Unter **Einstellungen → Sicherung → Wiederherstellen** die passende Konfigurationsdatei auswählen.
- **Logitech-Originalfirmware** · Für den Hub ist die beim Installieren gesicherte Originalfirmware erforderlich. Die Konfigurationsdatei reicht dafür nicht aus. [Wiederherstellung mit den Harmony-NG-Werkzeugen](VERSIONS.de.md#rückkehr)

## Entwicklung

[Hub und Weboberfläche](BUILD.de.md) · [Elite](GUIDE.de.md) · [Versionsstände](VERSIONS.de.md)

## Danksagung

NightGlass ist ein unabhängiges Projekt von **ArbtoS**. Die Idee für das Raum- und Geräteraster, die Gestaltungsvorgaben und die Praxistests auf Hub und Elite stammen von ArbtoS.

Vielen Dank an **iranl**, das [Harmony-NG-Team](https://github.com/Harmony-NG/harmony-ng) und alle [Mitwirkenden](https://github.com/Harmony-NG/harmony-ng/graphs/contributors) für die Weboberfläche, die Funkübertragung und die Installationswerkzeuge.

## Quellen und Lizenzen

**Entwicklung mit [OpenAI Codex](https://openai.com/codex/)** · Codex unterstützte die Umsetzung des Rasters und des Webeditors, die Entwicklung der Installer, die automatisierten Tests und die zweisprachige Dokumentation. Für den Betrieb von NightGlass ist kein OpenAI-Zugang erforderlich. [Nutzungsbedingungen](https://openai.com/policies/eu-terms-of-use/) · Bei der Arbeit an Beta 0.4 verwendete Desktop-Version 26.1218.14179.0.

[Software · PolyForm Noncommercial](https://polyformproject.org/licenses/noncommercial/1.0.0) · [Dokumentation und Symbole · CC BY-NC-SA](https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode.de) · [Lizenzübersicht einschließlich Harmony-NG](LICENSE.md)
