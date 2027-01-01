[English](BUILD.md) · [Deutsch](BUILD.de.md) · [NightGlass](https://github.com/ArbtoS/NightGlass/#english) · [Step-by-step local installation](LOCAL.md)

# Hub developer guide

## Preparation

- Linux x86-64 with Bash, Python 3.13, OpenSSH, curl and xz.
- Open Bash in the extracted folder containing `build_hub.py`.
- `harmony-hub` stands for the hub on your network. Configure an SSH alias or replace it with `user@address` in every command. Verify the device identity and SSH fingerprint. Administrative access is required.

Only for a v4-time64 hub running Harmony-NG 4.1.3. Back up the configuration, icons and credentials privately. Keep recovery access available. Stop for active activities, updates, insufficient space or checksum mismatches. Run each line separately.

## 1. Back up and build

```bash
set -eu
umask 077
mkdir backup tc
ssh harmony-hub 'cd /data/harmony && cat VERSION platform && df -k /data && sha256sum bin/hub_rf www/app/index.html.gz'
scp -O harmony-hub:/data/harmony/bin/hub_rf backup/
scp -O harmony-hub:/data/harmony/www/app/index.html.gz backup/
sha256sum backup/*
```

Compare both SHA-256 hashes with the originals. Proceed only if both match.

```bash
curl --fail -L https://toolchains.bootlin.com/downloads/releases/toolchains/mips32/tarballs/mips32--uclibc--stable-2026.08-1.tar.xz -o tc.xz
echo "bc4529aec62251d2dc59215944354b571dd8a66c4cfb17a552663f50a6d9e290  tc.xz" | sha256sum -c -
tar xJf tc.xz --strip-components=1 -C tc
python3 build_hub.py tc/bin/mips-linux-gcc backup/index.html.gz
cp hub.sh out/hub/
(cd out/hub && sha256sum hub.sh hub_rf index.html.gz nightglas-023.js.gz > SHA256SUMS)
```

## 2. Install on the hub

Complete the [Elite backup](GUIDE.md#2-check-the-mapping) first. The last command changes the hub.

```bash
ssh harmony-hub 'umask 077 && mkdir /tmp/nightglas-02'
scp -O out/hub/{SHA256SUMS,hub.sh,hub_rf,index.html.gz,nightglas-023.js.gz} harmony-hub:/tmp/nightglas-02/
ssh harmony-hub 'cd /tmp/nightglas-02 && sha256sum -c SHA256SUMS && sh -n hub.sh && sh hub.sh install'
```

The [build](build_hub.py) verifies the original service first. The [installer](hub.sh) replaces the radio service and adds the [editor](nightglass.js) to the web app. Mapping files remain untouched. Wait for ACTIVE, bypass browser cache and check the NightGlass button in Elite settings. Compare your devices with the backup. Return to PowerShell for [Elite section 3](GUIDE.md#3-theme-and-test), then [assign rooms](ROOMS.md).

## Recovery

Restore the Elite first. Use the same base and unchanged installation package. If temporary storage was cleared on reboot, repeat the directory creation and upload steps first. If access fails use your recovery path.

```bash
ssh harmony-hub 'cd /tmp/nightglas-02 && sha256sum -c SHA256SUMS && sh hub.sh restore'
```

Expect RESTORED. Compare service and index with the backup. Originals remain in `.nightglas-02-original`. Inspect hashes before retrying an interrupted operation.


## Earlier test builds

Upgrading from 0.2, 0.21 or 0.22? Restore the original hub files using the previous version’s recovery guide before installing. Verify and archive the previous recovery folder outside the hub before reusing its path. Keep your slot map. Rebuild the Elite UI only when coming from 0.2. The 0.21 Elite UI is unchanged. The theme files are unchanged.
