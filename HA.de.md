[English](HA.md) · [Deutsch](HA.de.md) · [NightGlass](https://github.com/ArbtoS/NightGlass/#deutsch)

MQTT-Geräte, Topic-Vorlagen und Tastenbelegung gehören bereits zu Harmony-NG 4.1.3. Broker, konkrete Topics und Home-Assistant-Automationen gehören zur jeweiligen Einrichtung. NightGlass ergänzt die Darstellung.

# Home Assistant · MQTT · Eine Lichttaste im Büro

Hier übernimmt ein [Hub](HUB.de.md) mit MQTT das Senden. Du brauchst einen gemeinsamen Broker und für die folgenden Automationen Home Assistant mit MQTT. Sichere die Einstellungen. Notiere deine Werte vor dem Anlegen der Taste.

| Rolle | Beispielwert | Woher kommt dein Wert? |
|---|---|---|
| Präfix | `nachtglas` | MQTT-Einstellungen des Hubs |
| Raum im Topic | `buero` | Selbst gewählter eindeutiger Name im MQTT-Gerät |
| Befehl | `Licht` | Befehlsliste des Geräts, Großschreibung beachten |
| Ziel | `light.leselampe` | In Home Assistant unter Entwicklerwerkzeuge → Zustände prüfen |

1. Lege in der [Weboberfläche](ROOMS.de.md) ein MQTT-Gerät mit dem Topic `{base_topic}/button/buero/{command}` und dem Befehl `Licht` an. Die geschweiften Klammern bleiben im Hub stehen. Verwende wie im Beispiel einen einmaligen Impuls von 1.000 ms. Deaktiviere Retain. Lasse Start- und Stoppfolgen leer.
2. Ersetze in einer Kopie des [Meldetests](examples/mqtt-test.yaml) das ganze Topic durch `nachtglas/button/buero/Licht` mit deinem Präfix. Aktiviere in Home Assistant zunächst nur diese Testautomation. Löse den Befehl am Hub aus. Bei `1` muss eine Meldung erscheinen. Kontrolliere die Ablaufverfolgung. Bei `0` darf keine neue erscheinen. Bleibt der Test erfolglos, vergleiche zuerst den empfangenen Pfad und die Nutzdaten mit dem Auslöser.
3. Deaktiviere den Meldetest. Übernimm dasselbe Topic in eine Kopie der [Schaltautomation](examples/stairs.yaml). Ersetze **beide** Vorkommen von `switch.example_stairs` durch `light.leselampe` und `switch.toggle` durch `light.toggle`. Bei einem Schaltrelais mit `switch.*` bleibt `switch.toggle`. Prüfe vor dem Aktivieren, dass keine zweite Automation dasselbe Ziel über diesen Impuls schaltet.
4. Eine Betätigung soll genau einmal umschalten, die nächste wieder zurück. Bei unbekanntem oder nicht verfügbarem Zustand bleibt die Aktion gesperrt. Verwende dieses Umschaltbeispiel nur für Licht. Behalte bei anderen Lasten erforderliche Verriegelungen und Bestätigungen bei.
