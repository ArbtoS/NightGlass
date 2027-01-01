[English](INSTALL.md) · [Deutsch](INSTALL.de.md)

# NightGlass Setup · Beta 0.31 · Harmony-NG 4.1.3

**Required for installation** · A complete, trusted NightGlass 0.23 developer build for the device based on Harmony-NG 4.1.3. Setup includes the official SSH tools. A stock Harmony-NG release, NightGlass source ZIP or individual binaries are insufficient.

**Before starting** · Verify devices and their original backups. Use already configured devices only. No factory reset, kernel migration or change to the update feed. This first installer beta has not been hardware tested.

## 1. Download

1. Sign in to GitHub and open [NightGlass Setup](https://github.com/ArbtoS/NightGlass/actions/workflows/setup.yml). Access to the private repository is required.
2. Open the latest successful run on **main**. Under **Artifacts**, download the **Windows-x64** or **Linux-x64** ZIP.
3. Extract the entire ZIP. It contains the app, instructions and checksum.

## 2. Start

**Windows x64** · Double-click `NightGlass-Setup.exe`. This beta has no Windows publisher signature. If blocked, verify its origin and approval.

**Linux x64** · Open a terminal in the extracted folder and run both lines.

```bash
chmod +x NightGlass-Setup.AppImage
./NightGlass-Setup.AppImage --appimage-extract-and-run
```

The **NightGlass Setup** window opens. Select **English** or **Deutsch** to switch languages.

## 3. Check and back up devices

Use an existing Harmony-NG hub (v4-time64) or Elite (v4) running 4.1.3, OpenSSH and the SSH key used during initial setup. Each device works independently.

1. Connect the PC to the hub network. For the Elite, connect the USB data cable and wake the remote.
2. Wait for discovery. Select a **Hub** or **Elite** address or type a replacement. Find the hub address on your router. The Elite normally uses `192.168.2.1` over USB. Setup suggests this address on a matching network. Run the check to confirm the platform.
3. If necessary, select **SSH key → Browse** and choose your key file. The key stays on your PC. The device host key must already be trusted.
4. Click **Check** next to the device. Confirm its platform and version, plus the slot for the Elite. Check again after changing the address.
5. Click **Back up** and choose a private local folder. ZIP files are unencrypted. Wait for **ZIP saved and verified**. Repeat for the other device.

## 4. Install NightGlass

1. Check both devices. The hub requires `v4-time64` with kernel 6.18 and the Elite requires `v4`. The build’s `bin/platform` must match the device exactly. Stop if no compatible bundle is available.
2. Stop activities, updates and USB watchers. Choose **Check → Install on Hub**. Select the complete hub folder containing `VERSION`, `bin` and `www`, then a private backup folder.
3. Confirm the address and version. The original tool may update additional services and startup files. Keep power and the connection available until completion. After **Program verified**, reload the web interface and check NightGlass and the existing devices.
4. Choose **Check → Install on Elite**. Select the full Elite folder with `VERSION`, `bin` and startup scripts. Select a backup folder and confirm the target and slot. The Elite may restart. Leave USB connected.
5. Select **NightGlass** on the Elite. Open the paired slot on the hub, assign a device and send the mapping. Swipe both ways under **DEVICES**.

If confirmation is missing, keep the connection open and check device state before any restart or retry. The other device is never changed automatically. Configuration backups alone cannot revert program changes.

## 5. Use a backup

- **Verify ZIP** checks file structure and checksums. Only use trusted backups you created.
- **Hub** · Extract `hub.json` and select it under **Settings → Backup → Restore** in the original hub web interface. Back up the current state before confirming. The standard export omits passwords and keys.
- **Elite** · The ZIP contains settings and mapping for reference. Check the mapping on the hub and send it to the remote. Setup does not write these files back automatically.

If the connection fails, check the address, USB network, OpenSSH and key. Stop for unknown host keys or incompatible versions. The ZIP files contain no original firmware. Returning to Logitech firmware still requires the original device backup.
