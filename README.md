[English](README.md) · [Deutsch](README.de.md)

# NightGlass · Beta 0.23 · Harmony-NG 4.1.3

I wanted to swipe through rooms and devices on my Harmony Elite as smoothly as I could through activities. At first, every change to the grid meant editing the source code. Now NightGlass reads my devices directly from Harmony-NG. I choose how to group them and name the pages in my browser.

<p align="center">
  <a href="media/NightGlas-Elite.mp4"><img src="media/activities.jpg" width="29%" alt="Activities"> <img src="media/rooms.jpg" width="29%" alt="Rooms"> <img src="media/devices.jpg" width="29%" alt="Devices"></a><br>
  <a href="media/NightGlas-Elite.mp4"><strong>▶ NightGlass on the Harmony Elite · 18 seconds</strong></a>
</p>

## Availability

**Private test build for Harmony Elite (v4) and hub (v4-time64) with Harmony-NG 4.1.3.** Official integration is pending. No NightGlass [update source](HUB.md) is available. Keep the official feed.

Before making changes, download the configuration under **Settings → Backup** and separately back up the original files on both devices.

**[Step-by-step local installation](INSTALL.md)** · Backups, builds, hub and Elite installation, functional checks and recovery.

## Using the installed test build

Select **NightGlass** on the Elite. Open **Settings → Remotes → Harmony Elite** in the hub web interface. Select **NightGlass** below **Home screen layout**. Alternatively, use the **NightGlass** button at the bottom left of any page.

| Setting | Function |
| --- | --- |
| Slot | Select a configured remote. Deleting its mapping affects only NightGlass on that slot. |
| Grid | Switch between tiles and the device list while keeping assignments. |
| Page titles | Rename Rooms and Devices. Empty fields follow the system language. |
| Mapping | Sort or hide devices, split them across rooms or group them with child devices. |

**Functional check** · Assign an existing device, save the mapping and select **Send to remote**. Open **DEVICES** on the Elite and swipe both ways. The tile should appear on the assigned page.

[Room setup and limits](ROOMS.md) · [Home Assistant and MQTT](HA.md) · [Icon gallery](icons/README.md) · [37 PNG icons as ZIP](https://github.com/ArbtoS/NightGlass/releases/download/v0.2-beta/NightGlas-Icons-0.2.zip) · [Icon import](ROOMS.md#icons)

## Recovery

- **Remove NightGlass** · Restore the original files for the same Harmony-NG version on the [Elite](GUIDE.md) first, then on the [hub](BUILD.md).
- **Restore settings** · Select the configuration file under **Settings → Backup → Restore**.
- **Logitech firmware** · The hub requires the original firmware backup made during installation. A configuration backup alone is insufficient. [Recovery with Harmony-NG tools](VERSIONS.md#recovery)

## Development

[Hub and web interface](BUILD.md) · [Elite](GUIDE.md) · [Versions](VERSIONS.md)

## Credits and licenses

Thanks to [iranl and the Harmony-NG team](https://github.com/Harmony-NG/harmony-ng) for the technical foundation. NightGlass is an independent project by ArbtoS.

[Software · PolyForm Noncommercial](https://polyformproject.org/licenses/noncommercial/1.0.0) · [Documentation and icons · CC BY-NC-SA](https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode.en) · [License information including Harmony-NG](LICENSE.md)
