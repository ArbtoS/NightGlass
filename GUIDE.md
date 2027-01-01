[English](GUIDE.md) · [Deutsch](GUIDE.de.md) · [NightGlass](https://github.com/ArbtoS/NightGlass/#english) · [Step-by-step local installation](LOCAL.md)

# From source to the Elite

[Hub](HUB.md) · [NightGlass](ROOMS.md)

## 1. Build the reference

- Windows x64 with PowerShell, OpenSSH and Python 3.14 with the `py` launcher. Tested with Python 3.14.10 and ziglang 0.14.1.
- Open PowerShell in the extracted folder containing `make.py`. Use a short local path.
- The commands create a separate Python environment outside the project and download the required files from the internet.

```powershell
$envDir = Join-Path $env:LOCALAPPDATA 'AI_Projekte\Python\NachtglasReference02'
py -3.14 -m venv $envDir
$python = Join-Path $envDir 'Scripts\python.exe'
& $python -V
& $python -m pip install -r requirements.txt
& $python -B -X utf8 make.py de
& $python -B -X utf8 make.py en
```

[make.py](make.py) builds each variant separately. [build.py](build.py) downloads [tag 4.1.3](https://github.com/Harmony-NG/harmony-ng/tree/v4.1.3), verifies its [SHA-256](source.sha256), requires unique patch matches and compiles for ARMv5. [atomics.c](atomics.c) supplies three 32-bit operations. Stop on any failure and discard stale outputs. Reference hashes cover the tested Windows build. Compiler or file order differences can affect them.

Successful builds write `remote_ui`, `remote_ui.sha256`, `Nachtglas.patch` and `nachtglas.tar.gz` under `out/reference/de/` or `out/reference/en/`. The patch records changes already compiled into the executable. Hashes apply to that executable. The compressed theme may carry different timestamps. Compare with [DE](remote_ui.sha256) or [EN](remote_ui.en.sha256). The language argument translates added grid labels. Select the corresponding system language on the Elite separately. Hub names and RF commands remain unchanged.

## 2. Check the mapping

Connect the [Elite](https://github.com/Harmony-NG/harmony-ng/blob/v4.1.3/docs/REMOTE.md) over USB Ethernet. Set up `harmony-remote` as an SSH alias for the Elite or replace it with `user@address` in every command. Check the device identity and SSH fingerprint. Use a fresh private backup directory for each attempt.

```powershell
$backup = Join-Path $env:LOCALAPPDATA ("Nachtglas-Backup-" + (Get-Date -Format yyyyMMdd-HHmmss))
New-Item -ItemType Directory -Path $backup -ErrorAction Stop
ssh harmony-remote 'cd /data && cat platform && grep "Starting Harmony" /tmp/remote_ui.log | tail -1 && df -k /data && sha256sum remote_ui remote_settings.conf remote_rf_config.json'
foreach ($file in 'remote_ui','remote_settings.conf','remote_rf_config.json') {
    scp -O "harmony-remote:/data/$file" $backup
    if ($LASTEXITCODE) { throw $file }
    Get-FileHash (Join-Path $backup $file)
}

```

Match all three hashes to the Elite. Proceed only on platform v4, version 4.1.3, with matching files, at least 4096 KiB free and a working recovery path. Back up the hub configuration and custom icons before editing.

**Stop here.** Leave PowerShell open. Now [prepare the hub](BUILD.md) on Linux. Return to section 3 after the hub reports `ACTIVE`.

## 3. Theme and test

Continue only after the [hub](BUILD.md#2-install-on-the-hub) reports `ACTIVE`. For the German build, select `out/reference/de` below.

Install the [theme](https://github.com/Harmony-NG/harmony-ng/blob/v4.1.3/docs/REMOTE_THEMES.md) from the generated package. If the destination already exists, back it up and inspect it first. These commands stop at an existing directory. Run blocks individually and stop on every error. Disable concurrent updates, USB watchers and synchronization.

```powershell
$dir = 'out/reference/en'
scp -O "$dir/nachtglas.tar.gz" harmony-remote:/tmp/nachtglas.tar.gz
if ($LASTEXITCODE) { throw 'SCP' }
ssh harmony-remote 'cd /data/themes && mkdir nachtglas && cd nachtglas && tar xzf /tmp/nachtglas.tar.gz && ls'
```

Expect manifest.json and theme.json. Select the NightGlass theme on the remote. Sync the mapping, wake the remote and wait for a stable RF connection. Investigate any existing work directory first. The test runs from temporary storage.

```powershell
ssh harmony-remote 'mkdir /tmp/nachtglas-usb && grep -E "^(slot|theme|layout)=" /data/remote_settings.conf'
if ($LASTEXITCODE) { throw 'SSH' }
Get-FileHash "$dir/remote_ui", './apply.sh'
scp -O "$dir/remote_ui" harmony-remote:/tmp/nachtglas-usb/ui
if ($LASTEXITCODE) { throw 'SCP' }
scp -O apply.sh harmony-remote:/tmp/nachtglas-usb/apply.sh
if ($LASTEXITCODE) { throw 'SCP' }
ssh harmony-remote 'cd /tmp/nachtglas-usb && sha256sum ui apply.sh && sh -n apply.sh'
```

Match the slot number to the selected Elite on the hub. The internal ID remains `theme=nachtglas`. Verify both hashes.

```powershell
ssh harmony-remote 'cd /tmp/nachtglas-usb && chmod 700 ui && timeout 15 ./ui --check && timeout 25 ./ui --nachtglas-test > frames && wc -c frames'
if ($LASTEXITCODE) { throw 'Self-test' }
```

Require successful exit and a positive multiple of 153600 bytes (240 × 320 × 2 per frame). Frame count depends on your layout.

## 4. Switch and recover

The [installer](apply.sh) checks both executables and the process ID. It keeps a hard link to the current file and expects a stable new process, an activity count, touchscreen and an RF report. If startup checks time out it restores the old version. Power loss or a concurrent update can prevent recovery. Keep USB connected. Use the commands below only with verified backups and a working Harmony-NG supervisor.

```powershell
$old = (Get-FileHash "$backup/remote_ui").Hash.ToLowerInvariant()
$new = (Get-FileHash "$dir/remote_ui").Hash.ToLowerInvariant()
$proc = ssh harmony-remote 'pidof remote_ui'
if ($LASTEXITCODE -or "$proc" -notmatch '^[0-9]+$' -or $old -eq $new) { throw 'Check state' }
ssh harmony-remote "cd /tmp/nachtglas-usb && test ! -e result && sh apply.sh $old $new $proc"
$applyExit = $LASTEXITCODE
$result = ssh harmony-remote 'cat /tmp/nachtglas-usb/result'
if ($LASTEXITCODE -or !(($applyExit -eq 0 -and $result -eq 'OK') -or ($applyExit -eq 1 -and $result -eq 'ROLLBACK'))) { throw 'Check result and remote_ui.log' }
$result
ssh harmony-remote 'sha256sum /data/remote_ui /proc/$(pidof remote_ui)/exe'
```

After **OK**, both hashes must match $new. After **ROLLBACK**, both must match $old. If the result is missing or hashes disagree, stay connected and inspect /tmp/remote_ui.log and /data/remote_ui.ng-prev. Move closer to the hub if RF is unstable. Avoid blind retries.

Without issuing commands test ACTIVITIES, DEVICES, Rooms → Devices → Settings → Devices → Rooms and a cancelled swipe. Inspect headings and the bottom edge. After success remove only the temporary files you uploaded and frames. Retain the old UI. To revert intentionally with working SSH and supervisor, stage the verified original.

```powershell
scp -O "$backup/remote_ui" harmony-remote:/tmp/nachtglas-restore
if ($LASTEXITCODE) { throw 'SCP' }
ssh harmony-remote 'sha256sum /tmp/nachtglas-restore /data/remote_ui'
```

Proceed only with $old and $new in that order, unchanged base version and no updates in progress.

```powershell
ssh harmony-remote 'cd /data && test ! -e remote_ui.restore && cp /tmp/nachtglas-restore remote_ui.restore && chmod 755 remote_ui.restore && cmp /tmp/nachtglas-restore remote_ui.restore && mv remote_ui.restore remote_ui && sync && kill -TERM $(pidof remote_ui)'
Start-Sleep -Seconds 20
ssh harmony-remote 'sha256sum /data/remote_ui /proc/$(pidof remote_ui)/exe'
```

Both hashes must match $old again. Select the previous theme. Revalidate and rebuild for any firmware upgrade. The complete manual procedure has not been tested end to end on a second Elite.
