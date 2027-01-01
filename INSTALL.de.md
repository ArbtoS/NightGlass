[English](INSTALL.md) · [Deutsch](INSTALL.de.md) · [NightGlass](README.de.md)

# NightGlass lokal installieren

**Beta 0.23 · Harmony-NG 4.1.3 · Hub v4-time64 · Elite v4**

NightGlass ergänzt den Hub um den Editor und die Elite um das Kachelraster. Die [Update-Quelle](HUB.de.md) bleibt unverändert.

## 1. Was wird benötigt?

- Harmony Hub und Elite mit **Harmony-NG 4.1.3**. Beide Geräte müssen gekoppelt sein und sich synchronisieren lassen.
- Internetzugang, ein USB-Datenkabel für die Elite und Zugriff auf beide Geräte per SSH.
- Das NightGlass-Quellpaket aus **Code → Download ZIP** im privaten Repository oder eine freigegebene Kopie.

**Reicht ein PC?** Der geprüfte Ablauf verwendet Windows für die Elite und Linux für den Hub. Linux kann auf einem separaten Rechner oder in einer virtuellen Maschine laufen. Auch [WSL unter Windows](https://learn.microsoft.com/de-de/windows/wsl/install) kommt dafür infrage. Der vollständige Ablauf mit WSL ist noch ungetestet.

Das gleiche ZIP einmal unter Windows und einmal unter Linux entpacken. Die passenden Werkzeuge und Befehle stehen in den jeweiligen Geräteanleitungen.

<details>
<summary>Noch Logitech-Firmware oder eine ältere NightGlass-Version installiert?</summary>

Bei Logitech-Firmware zuerst die Originale sichern und die Ersteinrichtung für [Hub](https://github.com/Harmony-NG/harmony-ng/blob/v4.1.3/docs/FIRST_INSTALL_HUB.md) und [Elite](https://github.com/Harmony-NG/harmony-ng/blob/v4.1.3/docs/FIRST_INSTALL_REMOTE.md) lesen. Für frühere NightGlass-Versionen gilt der [Versionswechsel](BUILD.de.md#frühere-teststände). Diese Anleitung setzt unveränderte Harmony-NG-Dateien der Version 4.1.3 voraus.

</details>

## 2. Sichern und bauen

In der Hub-Weboberfläche unter **Einstellungen → Sicherung** die Konfiguration herunterladen. Eigene Symbole und Zugangsdaten separat sichern. Den belegten Slot der Elite, das bisherige Design und die Anzahl der Geräte und Aktivitäten notieren. Keine Sicherungen ins Repository übernehmen.

| Reihenfolge | Arbeitsschritt | Erst weiter, wenn … |
| --- | --- | --- |
| 1 | [Elite, Abschnitte 1 und 2](GUIDE.de.md) in PowerShell ausführen. Vor Abschnitt 3 anhalten. | Beide Builds erfolgreich sind und die drei lokalen Dateien mit den Prüfsummen der Elite übereinstimmen. |
| 2 | [Hub, Abschnitt 1](BUILD.de.md) in Bash ausführen. | Die Sicherung mit dem Hub übereinstimmt und der Build ohne Fehler endet. |

Beide Fenster geöffnet lassen. Die folgenden Schritte verwenden dieselben Verzeichnisse und Variablen. Sicherungen vor der Installation zusätzlich außerhalb der Arbeitsordner aufbewahren. Bei abweichenden Prüfsummen, unklarer Version oder fehlendem Wiederherstellungszugang abbrechen.

## 3. Hub und Elite installieren

Alle Aktivitäten beenden, automatische USB-Wächter pausieren und laufende Updates abwarten. Stromversorgung und USB-Verbindung durchgehend sicherstellen.

1. [Hub, Abschnitt 2](BUILD.de.md#2-hub-installieren) ausführen. Auf `ACTIVE` warten. Die Weboberfläche neu laden und den Eintrag **NightGlass** sowie den eigenen Gerätebestand prüfen. Fehlt der Editor, vor Änderungen an der Elite den Hub prüfen.
2. [Elite, Abschnitte 3 und 4](GUIDE.de.md#3-design-und-test) ausführen. Den eigenen Slot prüfen. Nur nach bestandenem Selbsttest zur neuen Oberfläche wechseln. Bei `OK` müssen die installierte und die laufende Datei dieselbe neue Prüfsumme haben. Den Rückbaublock nur zur Wiederherstellung verwenden.

## 4. Eigene Geräte testen

In der Weboberfläche **NightGlass** links unten öffnen. Den belegten Slot auswählen und das Raster aktivieren. Ein vorhandenes Gerät als **Raum** mit dem Anzeigenamen „Büro“ zuordnen. Ein zweites als **Gerät** belassen. **Zuordnung speichern**, Bestätigung abwarten und **An Fernbedienung senden** wählen. Die Elite in Hubnähe aufwecken.

Unter **DEVICES** müssen beide Einträge auf den passenden Seiten erscheinen. Bis zu den Einstellungen und zurück wischen. Bei mehreren Geräteseiten muss zuerst die zuletzt angezeigte Seite erscheinen. Unter **ACTIVITIES** die bisherigen Aktivitäten vergleichen. Für diesen Test sind weder Home Assistant noch MQTT oder das [Symbolpaket](icons/README.de.md) erforderlich. [Weitere Zuordnungen](ROOMS.de.md)

## 5. Fehler und Wiederherstellung

| Befund | Vorgehen |
| --- | --- |
| Build oder Prüfsumme fehlerhaft | Anhalten. Version, Werkzeuge und unveränderte Originaldateien prüfen. Keine alten Ausgaben verwenden. |
| Editor sichtbar, Raster fehlt | Design NightGlass, Slot, Raster, sichtbare Einträge und letzte erfolgreiche Synchronisierung prüfen. |
| Elite meldet `ROLLBACK` | Alte Prüfsummen kontrollieren. Bei fehlendem Ergebnis USB angeschlossen lassen und die [Elite-Diagnose](GUIDE.de.md#4-wechsel-und-rückbau) durchführen. |
| NightGlass entfernen | Zuerst die [Elite](GUIDE.de.md#4-wechsel-und-rückbau), danach den [Hub](BUILD.de.md#rückbau) wiederherstellen. Falls die Elite unverändert ist, genügt der Hub-Rückbau und gegebenenfalls die Auswahl des bisherigen Designs. |
| Rückkehr zur Logitech-Firmware | [Wiederherstellung mit dem Harmony-NG-Installer](VERSIONS.de.md#rückkehr) und den zum Gerät gehörenden Originalsicherungen prüfen. Die Konfigurationsdatei allein reicht dafür nicht aus. |

**Prüfstand** · Die deutsche Variante läuft auf einem Hub und einer Elite. Der vollständige Ablauf auf einer zweiten Anlage ist noch offen. Ein offizielles Update kann die Änderungen ersetzen. Vor einer erneuten Installation die [Kompatibilität](VERSIONS.de.md) prüfen.
