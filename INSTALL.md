[English](INSTALL.md) · [Deutsch](INSTALL.de.md) · [NightGlass](README.md)

# Install NightGlass locally

**Beta 0.23 · Harmony-NG 4.1.3 · v4-time64 hub · v4 Elite**

The hub runs the editor and the radio service that sends the mapping. The Elite runs the matching interface and theme. Build both programs locally from source. Keep the [update source](HUB.md) and signature checks unchanged. This procedure requires authorized SSH access to both devices.

## 1. Check prerequisites

- **Still running Logitech firmware?** Stop here. Read the initial installation guides for the [hub](https://github.com/Harmony-NG/harmony-ng/blob/v4.1.3/docs/FIRST_INSTALL_HUB.md) and [Elite](https://github.com/Harmony-NG/harmony-ng/blob/v4.1.3/docs/FIRST_INSTALL_REMOTE.md). Save each device’s original firmware separately. Continue only after pairing and sync work on Harmony-NG 4.1.3. Other versions remain untested.
- **Already running an earlier NightGlass build?** Check the [upgrade instructions](BUILD.md#earlier-test-builds). This guide assumes unmodified Harmony-NG files.
- **Source package** · With read access to the private repository, select **Code → Download ZIP**. Record the commit and extract the same archive into fresh directories on Linux and Windows. Each working directory must contain `build_hub.py`, `make.py` and `theme/`. Without repository access, obtain an authorized copy from the maintainer.
- **Hub** · Use Linux x86-64 with Bash, Python 3.13, OpenSSH, curl and xz. **Elite** · Use Windows x64 with PowerShell, Python 3.14 with the Python launcher, OpenSSH and a USB data cable. Both builds require internet access.
- `harmony-hub` and `harmony-remote` stand for your own SSH destinations. Use the hub on your network from Linux and the Elite over USB Ethernet from Windows. Configure the aliases in SSH or replace them in every SSH and SCP command with the appropriate `user@address`. Verify device identities and SSH fingerprints first.

## 2. Back up and build

Download the configuration from **Settings → Backup** in the hub web interface. Save custom icons and credentials separately. Record the paired Elite slot, current theme and device and activity counts. Keep backups out of the repository.

| Order | Task | Continue only when |
| --- | --- | --- |
| 1 | Run [Elite sections 1 and 2](GUIDE.md) in PowerShell. Stop before section 3. | Both builds pass and all three local files match the hashes on the Elite. |
| 2 | Run [hub section 1](BUILD.md) in Bash. | The backup matches the hub and the build succeeds. |

Keep both windows open. The next steps reuse their directories and variables. Keep another copy of the backups outside the working directories. Stop if checksums differ, the version is unclear or recovery access is unavailable.

## 3. Install on the hub and Elite

End all activities, pause automatic USB watchers and wait for updates to finish. Maintain power and the USB connection throughout.

1. Run [hub section 2](BUILD.md#2-install-on-the-hub). Wait for `ACTIVE`. Reload the web interface and check for **NightGlass** and your existing devices. If the editor is missing, investigate the hub before changing the Elite.
2. Run [Elite sections 3 and 4](GUIDE.md#3-theme-and-test). Check your own slot. Switch only after the self-test passes. After `OK`, the installed and running files must both match the new hash. Use the restore block only for recovery.

## 4. Test with your own devices

Open **NightGlass** at the bottom left of the web interface. Select the paired slot and enable the grid. Assign an existing device to **Room** and name it “Office”. Leave a second entry as **Device**. Select **Save mapping**, wait for confirmation and send the mapping to the remote. Wake the Elite near the hub.

Open **DEVICES** and check both entries on the corresponding pages. Swipe to settings and back. If there are multiple device pages, the last one visited should reappear first. Check the original activities under **ACTIVITIES**. This test works without Home Assistant, MQTT or the [icon pack](icons/README.md). [More mapping options](ROOMS.md)

## 5. Troubleshooting and recovery

| Symptom or goal | Action |
| --- | --- |
| Build or checksum failure | Stop. Check the version, tools and original files. Discard stale build output. |
| Editor present but no grid | Check the NightGlass theme, slot, grid switch, visible entries and last successful sync. |
| Elite reports `ROLLBACK` | Verify the old hashes. If no result appears, keep USB connected and follow the [Elite diagnostics](GUIDE.md#4-switch-and-recover). |
| Remove NightGlass | Restore the [Elite](GUIDE.md#4-switch-and-recover) first, then the [hub](BUILD.md#recovery). If the Elite program is unchanged, restore the hub and reselect the previous theme if needed. |
| Return to Logitech firmware | Check [Harmony-NG installer recovery](VERSIONS.md#recovery) with the original backups for each device. A configuration export alone is insufficient. |

**Test coverage** · The German build runs on one hub and Elite. The complete procedure on a second installation remains untested. Official updates may replace local changes. Check [compatibility](VERSIONS.md) before reinstalling.
