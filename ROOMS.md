[English](ROOMS.md) · [Deutsch](ROOMS.de.md) · [NightGlass](https://github.com/ArbtoS/NightGlass/#english)

# Your first grid

**Just watching TV?** Set up a TV and player in Harmony-NG. Match the input to the actual HDMI port, route volume to the TV and navigation to the player. Skip receiver and matrix commands for direct connections. Test each device and the activity. The device pages require no profile.

**One room with a light?** Add a device with a Light screen button, for example via [MQTT](HA.md). Select its icon in Harmony-NG. Save pending button edits first.

**The additional room and device grid requires the NightGlass theme on the Elite.** The web editor switch alone cannot enable it. Switching themes restores the standard Harmony-NG device view and keeps the mapping. To return, select NightGlass again. If needed, enable the grid in the editor, save and sync the Elite.

NightGlass extends the installed Harmony-NG version. Existing functions such as activities, device commands, button assignments and synchronization remain available. Harmony-NG already includes the activity grid. NightGlass selects that layout automatically. Other themes use the saved layout preference. No further issues have been observed in everyday use since the last grid test on the hub and Elite. “Untested” refers to installation with the new setup program.

## NightGlass

Open NightGlass below Home layout in the remote display settings. The global badge opens the editor on any page. Pick an active touchscreen slot. Empty slots are disabled. Automatic means priority 999, after lower numbers. Devices hidden by Harmony-NG stay out of the editor. Clear NightGlass for this slot asks for confirmation and removes only NightGlass assignments, titles and grid preferences for this slot, including any paused layout. The default grid returns after sync. To use the standard device list, switch the grid off instead. Save any outstanding edits first. Switching off the grid keeps your assignments on the hub and restores the standard device list after sync. The activity layout remains separate. Closing without saving discards changes. The editor automatically follows the web app language when opened. Default page titles follow the Elite language. Custom titles remain literal.

1. Reload the local web app. Open Settings → Remotes → Elite. In `/app/#/settings/remotes/1`, 1 denotes the first slot. Click **NightGlass** at the left of the bottom save bar.
2. Edit the two page titles if desired. Blank restores defaults. Limit each to 14 characters and 28 UTF-8 bytes. Expand a device. Choose **Room**, enter Office and order 1. Lower numbers come first. Blank labels use the device name. **Device** puts it on the device pages. **Hide** only affects the overview.
3. To split a device between two rooms, assign 2–32 screen buttons in the slot first. Enter a second name and check its buttons. For example, leave Lamp in Living room and assign four controls to Balcony. The first checked command supplies the second icon. Recheck after moving or deleting buttons because positions matter.
4. Choose **Group** for a parent device. Set other devices to **Child** and select that group. One level is supported. Commands plus children share six slots.
5. **Save layout**, wait for confirmation, close and after reload select **Send to remote**. Wake the Elite near the hub. Check the configuration number and swipe both ways. A failed transfer leaves the previous layout active.

Rooms are device views. HAOS areas are not imported automatically. Choose a different theme for the normal list. You can also turn off the room and device grid inside NightGlass. Hiding every tile restores the normal list. Hiding is not access control.

## Icons

Extract the ZIP file. Import the PNG files you want individually in Harmony-NG and assign them to your devices or commands. Sync the Elite and check the icon on the device.
