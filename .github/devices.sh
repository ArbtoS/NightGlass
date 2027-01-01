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
# Die NightGlass-Oberfläche wurde bereits separat mit Zig gebaut. Hier nur die
# v4-Hilfsprogramme und mitgelieferten Designs aus compile_all.sh erzeugen.
arm="$PWD/build/toolchains/armv5-eabi--uclibc--stable/bin/arm-buildroot-linux-uclibcgnueabi-gcc"
sed -n '/^platform_of() {/,/^}/p' build/compile_all.sh > build/platform-check.sh
source build/platform-check.sh
platform_of "$arm" > remote/bin/platform
"$arm" -static -Os -s -ffunction-sections -fdata-sections -Wl,--gc-sections -Ipayload/source payload/source/remote_text_support/remote_bidi_v1.c -o remote/bin/remote_bidi_v1
"$arm" -static -Os -s -Wall payload/source/remote_sync.c -o remote/bin/remote_sync
cc -Os -Ipayload/source tools/hebrew/export_font.c -o build/output/export_font
build/output/export_font remote/bin/remote_fonts_v1.bin
python3 tools/remote_render/build_theme.py
mkdir -p remote/bin/themes
for theme in build/tmp/remote-themes/*/; do
  if [[ ! -f "$theme/manifest.json" ]] || grep -q '"bundled": *true' "$theme/manifest.json"; then
    cp -R "$theme" remote/bin/themes/
  fi
done
test "$(cat remote/bin/platform)" = v4
cp remote/bin/{platform,remote_sync,remote_bidi_v1,remote_fonts_v1.bin,busybox,busybox_stock} "$dest/Elite/bin/"
cp -r remote/bin/themes "$dest/Elite/bin/"
mkdir -p "$dest/Elite/bin/themes/nachtglas"
cp "$root/theme/"{theme,manifest}.json "$dest/Elite/bin/themes/nachtglas/"
cp remote/{rcS.local,init.sh,remote_watchdog.sh,safe_reboot.sh,factory_reset.sh} "$dest/Elite/"
for role in Hub Elite; do
  cp VERSION LICENSE "$dest/$role/"
done
