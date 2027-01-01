[English](HA.md) · [Deutsch](HA.de.md) · [NightGlass](https://github.com/ArbtoS/NightGlass/#english)

Harmony-NG 4.1.3 already supports MQTT devices, topic templates and button mappings. Your topics, broker and Home Assistant automations belong to your setup. NightGlass only changes presentation.

# Home Assistant · MQTT · One office light button

The [hub](HUB.md) sends MQTT messages. These automations use a shared broker and Home Assistant with MQTT. Back up your settings and collect your own values first.

| Role | Example | Where to find your value |
|---|---|---|
| Prefix | `nachtglas` | Hub MQTT settings |
| Room in topic | `buero` | Unique name you choose for the MQTT device |
| Command | `Licht` | Device command list, case sensitive |
| Target | `light.leselampe` | Home Assistant → Developer tools → States |

1. In the [web interface](ROOMS.md) add an MQTT device using `{base_topic}/button/buero/{command}` and command `Licht`. Keep the braces on the hub. Use a single 1,000 ms pulse with Retain disabled. Leave start and stop sequences empty.
2. In a copy of the [notification test](examples/mqtt-test.yaml), replace the whole topic with `nachtglas/button/buero/Licht` using your prefix. Enable only this test for the button in Home Assistant. Trigger the hub command. Expect a notification on `1`. Check the trace to ensure `0` does not trigger a second run. If it fails, compare the received topic and payload with the trigger.
3. Disable the test. Use the same topic in a copy of the [switch automation](examples/stairs.yaml). Replace **both** occurrences of `switch.example_stairs` with `light.leselampe` and change `switch.toggle` to `light.toggle`. Keep `switch.toggle` for a `switch.*` relay. Before enabling, make sure no other automation controls that target from the same pulse.
4. One press should toggle once, the next should reverse it. Unknown or unavailable states block the action. Use this toggle example for lighting only. Preserve required interlocks and confirmations for other loads.
