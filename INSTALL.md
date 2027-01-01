[English](INSTALL.md) · [Deutsch](INSTALL.de.md)

# NightGlass Setup · Beta 0.3 · Harmony-NG 4.1.3

**The assistant checks the hub and Elite and backs up their settings.** Harmony-NG does not yet distribute NightGlass firmware. Setup does not install the grid or change firmware or update sources.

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

## 4. Use a backup

- **Verify ZIP** checks file structure and checksums. Only use trusted backups you created.
- **Hub** · Extract `hub.json` and select it under **Settings → Backup → Restore** in the original hub web interface. Back up the current state before confirming. The standard export omits passwords and keys.
- **Elite** · The ZIP contains settings and mapping for reference. Check the mapping on the hub and send it to the remote. Setup does not write these files back automatically.

If the connection fails, check the address, USB network, OpenSSH and key. Stop for unknown host keys or incompatible versions. The ZIP files contain no original firmware. Returning to Logitech firmware still requires the original device backup.
