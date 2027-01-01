[English](ROOMS.md) · [Deutsch](ROOMS.de.md) · [NightGlass](https://github.com/ArbtoS/NightGlass/#deutsch)

# Dein erstes Raster

**Nur Fernsehen?** Richte Fernseher und Zuspieler in Harmony-NG ein. Weise den HDMI-Eingang nach Verkabelung zu, Lautstärke dem TV und Navigation dem Zuspieler. Bei direktem Anschluss entfallen Receiver und Matrix. Prüfe die Aktion und die Geräte einzeln. Für die Geräteseite ist kein Profil nötig.

**Ein Raum mit Licht?** Lege ein Steuergerät mit der Bildschirmtaste Licht an, zum Beispiel per [MQTT](HA.de.md). Wähle das gewünschte Symbol in Harmony-NG. Speichere zuerst alle offenen Tastenänderungen.

**Das zusätzliche Raster für Räume und Geräte funktioniert nur mit dem Theme NightGlass auf der Elite.** Der Schalter im Webeditor allein genügt nicht. Bei einem Wechsel zu einem anderen Theme erscheint wieder die normale Harmony-NG-Geräteansicht. Die Zuordnung bleibt gespeichert. Zum Zurückwechseln NightGlass auswählen und bei Bedarf das Raster im Editor wieder einschalten, speichern und an die Elite senden.

NightGlass ergänzt die installierte Harmony-NG-Version. Die vorhandenen Funktionen wie Aktivitäten, Gerätebefehle, Tastenbelegungen und Synchronisierung bleiben verfügbar. Das Aktivitätenraster gehört bereits zu Harmony-NG. NightGlass wählt dafür automatisch die Rasteransicht, andere Themes verwenden die gespeicherte Layoutwahl. Im Alltagstest auf Hub und Elite sind seit dem letzten Test des Rasters keine weiteren Fehler aufgefallen. Die Installation mit dem neuen Setup wurde bisher im Probelauf am Hub geprüft.

## NightGlass

Öffne NightGlass unter Startbildschirm-Layout in den Anzeigeeinstellungen der Fernbedienung. Der globale Button öffnet auf jeder Seite den Editor. Wähle einen belegten Touchscreen-Slot. Leere Slots bleiben gesperrt. Automatisch entspricht Priorität 999 und folgt kleineren Zahlen. In Harmony-NG ausgeblendete Geräte bleiben verborgen. „NightGlass für diesen Slot löschen“ entfernt nach Bestätigung nur Zuordnung, Titel und Rastereinstellung dieses Slots einschließlich einer pausierten Zuordnung. Nach der Synchronisierung gilt das Standardraster. Für die normale Geräteliste reicht das Ausschalten des Rasters. Speichere vorher offene Änderungen. Schaltest du das Raster ab, bleibt die Zuordnung auf dem Hub erhalten. Nach dem Funkabgleich erscheint die normale Geräteliste. Das Aktivitätenraster bleibt davon unabhängig. Schließen ohne Speichern verwirft Änderungen. Der Editor übernimmt beim Öffnen automatisch die Sprache der Weboberfläche. Standardtitel folgen der Elite-Sprache, eigene Titel bleiben unverändert.

1. Lade die lokale Weboberfläche neu. Öffne Einstellungen → Fernbedienungen → Elite. Unter `/app/#/settings/remotes/1` steht 1 für den ersten Slot. Klicke links in der unteren Speicherleiste auf **NightGlass**.
2. Oben lassen sich „Räume“ und „Geräte“ umbenennen. Leer nutzt den Standard. Je Titel gelten maximal 14 Zeichen und 28 UTF-8-Bytes. Klappe das Gerät auf. Wähle **Raum**, gib „Büro“ als Anzeigenamen und 1 als Reihenfolge ein. Kleinere Zahlen erscheinen zuerst. Ein leerer Name übernimmt den Gerätenamen. **Gerät** zeigt es auf den Einzelgeräteseiten. **Ausblenden** betrifft nur die Übersicht.
3. Für zwei Räume auf einem Gerät zuerst 2 bis 32 Bildschirmtasten im Slot anlegen. Den zweiten Namen eintragen und dessen Tasten markieren. Beispielsweise bleibt „Lampe“ beim Wohnzimmer und die vier Balkontasten wandern zu „Balkon“. Die erste markierte Taste liefert das zweite Symbol. Nach Umsortieren oder Löschen von Tasten die Auswahl erneut prüfen, da ihre Position zählt.
4. Für Unterseiten ein Gerät als **Gruppe** markieren. Bei den übrigen Geräten **Untergerät** und diese Gruppe wählen. Eine Ebene ist möglich. Befehle und Untergeräte gemeinsam dürfen sechs Plätze belegen.
5. **Zuordnung speichern**, Bestätigung abwarten, Dialog schließen und nach dem Neuladen **An Fernbedienung senden** wählen. Elite in Hubnähe aufwecken. Prüfe die neue Konfigurationsnummer und beide Wischrichtungen. Bei fehlender Übertragung bleibt die letzte Belegung aktiv.

Eigene Räume sind Ansichten von Geräten. HAOS-Bereiche werden nicht automatisch importiert. Für die normale Geräteliste ein anderes Design wählen. Auch im Theme kannst du das Raster für Räume und Geräte abschalten. Sind alle Kacheln ausgeblendet, greift die normale Liste. Ausblenden ist keine Zugriffssperre.

## Symbole

Entpacke das ZIP-Archiv. Importiere die gewünschten PNG-Dateien einzeln in Harmony-NG und ordne sie deinen Geräten oder Befehlen zu. Synchronisiere die Elite und prüfe das Symbol am Gerät.
