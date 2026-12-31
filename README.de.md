[English](README.md) · [Deutsch](README.de.md)

# NightGlas · Beta 0.23 · Harmony-NG 4.1.3

Ich wollte auf meiner Harmony Elite durch Räume und Geräte genauso flüssig wischen wie durch die Aktivitäten. Anfangs musste ich für jede Änderung am Raster den Quellcode anpassen. Heute übernimmt NightGlas die Geräte direkt aus Harmony-NG. Wie ich sie aufteile und wie die Seiten heißen, lege ich im Browser fest.

## Was brauche ich?

- Eine Logitech Harmony Elite (v4) und einen Hub (v4-time64) mit [Harmony-NG 4.1.3](https://github.com/Harmony-NG/harmony-ng/tree/v4.1.3).
- SSH-Zugriff auf beide Geräte, Linux für den Hub und Windows für die Elite.

**NightGlas ist eine Beta zum Selbstbauen.** Die Erweiterung läuft auf Hub und Elite. Sie enthält keine fertige Firmware. Lass die offizielle Update-Adresse unverändert.

## So fängst du an

| Schritt | Anleitung |
| --- | --- |
| 1. Vorbereiten | [Kompatibilität prüfen und den Datenweg verstehen](VERSIONS.de.md) |
| 2. Installieren | [Hub und Weboberfläche sichern und einrichten](HUB.de.md), danach [die Elite einrichten](GUIDE.de.md) |
| 3. Ausprobieren | [NightGlas auswählen und ein vorhandenes Gerät unter DEVICES prüfen](ROOMS.de.md) |

## Was kann ich anpassen?

Über **NightGlas** in der Weboberfläche wählst du den Slot deiner Elite. Dort kannst du [Räume zuordnen, Seiten benennen und das Raster abschalten](ROOMS.de.md). Wenn du das Design wechselst, bleibt die Zuordnung gespeichert.

- [37 optionale Symbole herunterladen](https://github.com/ArbtoS/NightGlas/releases/download/v0.2-beta/NightGlas-Icons-0.2.zip) · [Symbole importieren](ROOMS.de.md#symbole)
- [Home Assistant über MQTT einbinden](HA.de.md) · Für das Geräteraster ist das optional.

## Quellen und Lizenzen

Danke an das [Harmony-NG-Team](https://github.com/Harmony-NG/harmony-ng) für die Grundlage dieses unabhängigen Projekts von ArbtoS.

[Eigener Code](https://polyformproject.org/licenses/noncommercial/1.0.0) · [Anleitungen und Symbole](https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode.de) · [Harmony-NG (MIT)](LICENSE.upstream) · [Lizenzhinweise](LICENSE.md)
