#!/usr/bin/env bash
# SSH-Anwendungspakete für bereits eingerichtete Geräte. Kein Kernel- oder OTA-Build.
set -euo pipefail
root=$PWD
dest="$root/out/devices"
base=$(sed -n 's/^BASE = "\(.*\)"/\1/p' setup/devices.py)
mkdir -p "$dest"/{Hub,Elite}/bin upstream
curl --retry 3 -fsSL "https://codeload.github.com/Harmony-NG/harmony-ng/tar.gz/refs/tags/v$base" -o base.tgz
echo "$(cat source.sha256)  base.tgz" | sha256sum -c -
tar -xzf base.tgz --strip-components=1 -C upstream
cd upstream
test "$(cat VERSION)" = "$base"
chmod +x build/*.sh
# Die ältere ARM-Toolchain erzeugt die v4-Kennung selbst. Kein Umbenennen der Plattform.
toolchain() {
  local arch=$1 archive=$2 hash=$3 target="build/toolchains/$4"
  mkdir -p "$target"
  curl --retry 3 -fsSL "https://toolchains.bootlin.com/downloads/releases/toolchains/$arch/tarballs/$archive" -o "$arch.tar"
  echo "$hash  $arch.tar" | sha256sum -c -
  tar -xf "$arch.tar" --strip-components=1 -C "$target"
}
toolchain mips32 mips32--uclibc--stable-2026.08-1.tar.xz bc4529aec62251d2dc59215944354b571dd8a66c4cfb17a552663f50a6d9e290 mips32--uclibc--stable-2026.08-1
toolchain armv5-eabi armv5-eabi--uclibc--stable-2017.05-toolchains-1-1.tar.bz2 9afe6d92b2fdb5eee75c90f776374d19aa1203d5679651b289a4030dc9982036 armv5-eabi--uclibc--stable
# Gemeinsame Web-Ressourcen aus dem geprüften Webarchiv.
curl --retry 3 -fsSL "https://github.com/Harmony-NG/harmony-ng/releases/download/v$base/harmony-webui-v$base.zip" -o web.zip
echo "8ebfb092976bf4983dbdf60a474e412bf6957eac7e3d9874a81820d38e61bd49  web.zip" | sha256sum -c -
unzip -q web.zip -d "$dest/Hub/www"
python "$root/build_hub.py" build/toolchains/mips32--uclibc--stable-2026.08-1/bin/mips-linux-gcc "$dest/Hub/www/app/index.html.gz"
build/compile_all.sh all
test "$(cat build/output/platform)" = v4-time64
cp payload/bin/hub_* payload/lib/libbearssl.so.0 build/output/{platform,libc} "$dest/Hub/bin/"
cp -r payload/{scripts,config} "$dest/Hub/"
cp "$root/out/hub/hub_rf" "$dest/Hub/bin/"
cp "$root/out/hub/index.html.gz" "$dest/Hub/www/app/"
cp "$root/out/hub/nightglas-023.js.gz" "$dest/Hub/www/app/assets/"
export TOOLCHAIN_VER=2017.05
build/build_busybox.sh arm
cp remote/bin/busybox_stock remote/bin/busybox
build/compile_all.sh remote
test "$(cat remote/bin/platform)" = v4
cp remote/bin/{platform,remote_sync,remote_bidi_v1,remote_fonts_v1.bin,busybox,busybox_stock} "$dest/Elite/bin/"
cp -r remote/bin/themes "$dest/Elite/bin/"
cp -r "$root/theme" "$dest/Elite/bin/themes/nachtglas"
cp remote/{rcS.local,init.sh,remote_watchdog.sh,safe_reboot.sh,factory_reset.sh} "$dest/Elite/"
for role in Hub Elite; do
  cp VERSION LICENSE "$dest/$role/"
done
# Die geprüften UI-Builds stammen aus dem Windows-Job.
for lang in en de; do
  cp "$root/ui/$lang/remote_ui" "$dest/Elite/bin/remote_ui.$lang"
done
cp "$dest/Elite/bin/remote_ui.en" "$dest/Elite/bin/remote_ui"
cd "$dest"
find Hub Elite -type f -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS
sha256sum --quiet -c SHA256SUMS
