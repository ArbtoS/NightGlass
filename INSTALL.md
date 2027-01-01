[English](INSTALL.md) · [Deutsch](INSTALL.de.md)

# NightGlass Setup

**Choose a compatible beta** · The version after `HNG-` in the filename must match the installed Harmony-NG version on both the hub and Elite exactly. NightGlass uses separate beta numbers. Stop if the devices differ or no matching download is available.

**Requirements** · A configured Harmony-NG hub and Elite, your SSH key, OpenSSH and the original device backups. Setup includes both application packages. Leave the update source unchanged. Setup does not migrate kernels or platforms. “Untested” means hardware testing is pending.

## What changes?

**The additional room and device grid requires the NightGlass theme on the Elite.** The web editor switch alone cannot enable it. Switching themes restores the standard Harmony-NG device view and keeps the mapping. To return, select NightGlass again. If needed, enable the grid in the editor, save and sync the Elite.

NightGlass extends the installed Harmony-NG version. Existing functions such as activities, device commands, button assignments and synchronization remain available. Harmony-NG already includes the activity grid. NightGlass selects that layout automatically. Other themes use the saved layout preference. No further issues have been observed in everyday use since the last grid test on the hub and Elite. “Untested” refers to installation with the new setup program.

## 1. Download

1. Sign in to GitHub and open [Releases](https://github.com/ArbtoS/NightGlass/releases). Private repository access is required.
2. Find the matching Harmony-NG base and expand **Assets**. Download the **NightGlass-Setup** ZIP for your operating system and processor. Choose **x64** for Intel or AMD and **arm64** for Apple Silicon or ARM PCs.
3. Extract the entire ZIP. It contains the app, checksums and instructions. No separate device download is needed.

## 2. Start

**Windows** · Open `NightGlass-Setup.exe`.

**macOS** · Open `NightGlass-Setup.dmg`. Copy the app to Applications and launch it.

**Linux** · Open a terminal in the extracted folder and run both commands.

```bash
chmod +x NightGlass-Setup.AppImage
./NightGlass-Setup.AppImage --appimage-extract-and-run
```

Setup starts in English. This beta has no Windows publisher signature or Apple notarization. If blocked, check approval before proceeding.

## 3. Check and back up devices

1. Connect the PC to the hub network. For the Elite, connect the USB data cable and wake the remote.
2. Wait for discovery. Select a **Hub** or **Elite** address or type a replacement. Find the hub address on your router. The Elite normally uses `192.168.2.1` over USB. Setup suggests this address on a matching network. Run the check to confirm the platform.
3. If necessary, select **SSH key → Browse** and choose your key file. The key stays on your PC. The device host key must already be trusted.
4. Click **Check** next to the device. Confirm its platform and version, plus the slot for the Elite. Check again after changing the address.
5. Click **Back up** and choose a private local folder. ZIP files are unencrypted. Wait for **ZIP saved and verified**. Repeat for the other device.

## 4. Install NightGlass

1. Compare both check results with the base shown by Setup. Only proceed if the version and platform match.
2. End activities, updates and USB watchers. Choose **Check → Install on Hub** and select a private backup folder.
3. Confirm the address and version. The original tool may update additional services and startup files. Keep power and the connection available until completion. After **Program verified**, reload the web interface and check NightGlass and the existing devices.
4. Choose **Check → Install on Elite**. Select a backup folder and confirm the target and slot. The Elite may restart. Leave USB connected.
5. Select **NightGlass** on the Elite. Open the paired slot on the hub, assign a device and send the mapping. Swipe both ways under **DEVICES**.

If confirmation is missing, keep the connection open and check device state before any restart or retry. The other device is never changed automatically. Configuration backups alone cannot revert program changes.

## 5. Use a backup

- **Verify ZIP** checks file structure and checksums. Only use trusted backups you created.
- **Hub** · Extract `hub.json` and select it under **Settings → Backup → Restore** in the original hub web interface. Back up the current state before confirming. The standard export omits passwords and keys.
- **Elite** · The ZIP contains settings and mapping for reference. Check the mapping on the hub and send it to the remote. Setup does not write these files back automatically.

If the connection fails, check the address, USB network, OpenSSH and key. Stop for unknown host keys or incompatible versions. The ZIP files contain no original firmware. Returning to Logitech firmware still requires the original device backup.
