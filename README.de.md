[English](README.md) · [Deutsch](README.de.md)

# NightGlass · Beta 0.23 · Harmony-NG 4.1.3

Ich wollte auf meiner Harmony Elite durch Räume und Geräte genauso flüssig wischen wie durch die Aktivitäten. Anfangs musste ich für jede Änderung am Raster den Quellcode anpassen. Heute übernimmt NightGlass die Geräte direkt aus Harmony-NG. Wie ich sie aufteile und wie die Seiten heißen, lege ich im Browser fest.

<p align="center">
  <a href="media/NightGlas-Elite.mp4"><img src="media/activities.jpg" width="29%" alt="Aktivitäten"> <img src="media/rooms.jpg" width="29%" alt="Räume"> <img src="media/devices.jpg" width="29%" alt="Geräte"></a><br>
  <a href="media/NightGlas-Elite.mp4"><strong>▶ NightGlass auf der Harmony Elite · 18 Sekunden</strong></a>
</p>

## Verfügbarkeit

**Private Testversion für Harmony Elite (v4) und Hub (v4-time64) mit Harmony-NG 4.1.3.** Eine offizielle Integration steht noch aus. Es gibt derzeit keine NightGlass-Adresse für die [Update-Quelle](HUB.de.md). Die offizielle Quelle beibehalten.

Vor Änderungen unter **Einstellungen → Sicherung** die Konfiguration herunterladen und die Originaldateien beider Geräte separat sichern.

**[Lokale Installation Schritt für Schritt](INSTALL.de.md)** · Sicherung, Build, Installation auf Hub und Elite, Funktionstest und Rückbau.

## Bedienung der installierten Testversion

Auf der Elite das Design **NightGlass** auswählen. In der Hub-Weboberfläche **Einstellungen → Fernbedienungen → Harmony Elite** öffnen. Unter **Startbildschirm-Layout** den Eintrag **NightGlass** auswählen. Alternativ die Schaltfläche **NightGlass** links unten auf einer beliebigen Seite verwenden.

| Einstellung | Funktion |
| --- | --- |
| Slot | Belegte Fernbedienung auswählen. Löschen entfernt nur deren NightGlass-Zuordnung. |
| Raster | Zwischen Kacheln und Geräteliste wechseln. Die Zuordnung bleibt gespeichert. |
| Seitentitel | „Räume“ und „Geräte“ umbenennen. Leere Felder verwenden die Systemsprache. |
| Zuordnung | Geräte sortieren, ausblenden, auf Räume verteilen oder als Gruppe mit Untergeräten anzeigen. |

**Funktionsprüfung** · Ein vorhandenes Gerät zuordnen, **Zuordnung speichern** und **An Fernbedienung senden** wählen. Auf der Elite **DEVICES** öffnen und in beide Richtungen wischen. Die Kachel muss auf der zugewiesenen Seite erscheinen.

[Raumaufteilung und Grenzen](ROOMS.de.md) · [Home Assistant und MQTT](HA.de.md) · [Symbolübersicht](icons/README.de.md) · [37 PNG-Symbole als ZIP](https://github.com/ArbtoS/NightGlass/releases/download/v0.2-beta/NightGlas-Icons-0.2.zip) · [Symbolimport](ROOMS.de.md#symbole)

## Wiederherstellung

- **NightGlass entfernen** · Zuerst [Elite](GUIDE.de.md), danach [Hub](BUILD.de.md) mit den gesicherten Originaldateien derselben Harmony-NG-Version zurücksetzen.
- **Konfiguration wiederherstellen** · Unter **Einstellungen → Sicherung → Wiederherstellen** die passende Konfigurationsdatei auswählen.
- **Logitech-Originalfirmware** · Für den Hub ist die beim Installieren gesicherte Originalfirmware erforderlich. Die Konfigurationsdatei reicht dafür nicht aus. [Wiederherstellung mit den Harmony-NG-Werkzeugen](VERSIONS.de.md#rückkehr)

## Entwicklung

[Hub und Weboberfläche](BUILD.de.md) · [Elite](GUIDE.de.md) · [Versionsstände](VERSIONS.de.md)

## Quellen und Lizenzen

Dank an [iranl und das Harmony-NG-Team](https://github.com/Harmony-NG/harmony-ng) für die technische Grundlage. NightGlass ist ein unabhängiges Projekt von ArbtoS.

[Software · PolyForm Noncommercial](https://polyformproject.org/licenses/noncommercial/1.0.0) · [Dokumentation und Symbole · CC BY-NC-SA](https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode.de) · [Lizenzübersicht einschließlich Harmony-NG](LICENSE.md)
