[English](README.md) · [Deutsch](README.de.md)

# NightGlas · Beta 0.23 · Harmony-NG 4.1.3

I wanted to swipe through rooms and devices on my Harmony Elite as smoothly as I could through activities. At first, every change to the grid meant editing the source code. Now NightGlas reads my devices directly from Harmony-NG. I choose how to group them and name the pages in my browser.

## What do I need?

- A Logitech Harmony Elite (v4) and a hub (v4-time64) running [Harmony-NG 4.1.3](https://github.com/Harmony-NG/harmony-ng/tree/v4.1.3).
- SSH access to both devices, Linux for the hub build and Windows for the Elite build.

**NightGlas is a beta you build from source.** The extension runs on both the hub and the Elite. The package contains no firmware binaries. Keep the official update URL.

## Getting started

| Step | Guide |
| --- | --- |
| 1. Prepare | [Check compatibility and see how the devices communicate](VERSIONS.md) |
| 2. Install | [Back up and configure the hub and web interface](HUB.md), then [set up the Elite](GUIDE.md) |
| 3. Try it | [Select NightGlas and check one existing device under DEVICES](ROOMS.md) |

## What can I customize?

Open **NightGlas** in the web interface and select the slot for your Elite. You can [assign rooms, rename pages and turn off the grid](ROOMS.md). Switching themes keeps your assignments.

- [Download 37 optional icons](https://github.com/ArbtoS/NightGlas/releases/download/v0.2-beta/NightGlas-Icons-0.2.zip) · [Import icons](ROOMS.md#icons)
- [Connect Home Assistant over MQTT](HA.md) · Optional for the device grid.

## Credits and licenses

Thanks to the [Harmony-NG team](https://github.com/Harmony-NG/harmony-ng) for the foundation of this independent project by ArbtoS.

[Original code](https://polyformproject.org/licenses/noncommercial/1.0.0) · [Guides and icons](https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode.en) · [Harmony-NG (MIT)](LICENSE.upstream) · [License notices](LICENSE.md)
