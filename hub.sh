#!/bin/sh
# Installiert ausschließlich Funkdienst und App-Dateien. Die Slot-Dateien bleiben unberührt.
set -eu
cd /data/harmony
test "$(cat VERSION)" = 4.1.3
test "$(cat platform)" = v4-time64
app=www/app
asset=$app/assets/nightglas-021a.js.gz
index=$app/index.html.gz
rf=bin/hub_rf
save=.nightglas-02-original
stage=/tmp/nightglas-02
check() { test "$(sha256sum "$1" | awk '{print $1}')" = "$2"; }
stock=ab66ee99cfc7f4d42efad7908aaace0784ee4e2ed21d1ff20f8ed755a0f77d88
html=aaa2acf4823f0432c0b5c56f0ab40f092978f7277f45ac7c47c16c8a2e62b069
new=efa623799d40a19e49b86b24a9d95a53565b0b4d74dbae18caa9cff23995584c
check "$app/assets/shared-Bu4fWcWg.js.gz" 4564ae6b9129a96fc09597e5beb66e98649cfff525c199fcb0b2d96e539a70b5
# Supervisor neu starten lassen und vier Sekunden später dieselbe Prozessdatei prüfen.
restart() {
    p=$(pidof hub_rf) || p=''
    if test -n "$p"; then kill -TERM "$p" || return 1; fi
    for i in 1 2 3 4 5 6 7 8; do
        sleep 3
        q=$(pidof hub_rf || true)
        if test -n "$q" && test "$q" != "$p" && test "/proc/$q/exe" -ef "$rf"; then
            sleep 4
            test "$(pidof hub_rf)" = "$q" && return 0
        fi
    done
    return 1
}
restore() {
    check "$save/hub_rf" "$stock"
    check "$save/index.html.gz" "$html"
    cp -p "$save/index.html.gz" "$index.ng" && mv "$index.ng" "$index"
    cp -p "$save/hub_rf" "$rf.ng" && mv "$rf.ng" "$rf"
    check "$rf" "$stock"
    check "$index" "$html"
    rm -f "$asset"
    sync
    restart
    echo RESTORED
}
case "${1:-}" in
    restore) check "$rf" "$new"; (cd "$save" && sha256sum -c active.sha256); restore; exit 0 ;;
    install) ;;
    *) exit 2 ;;
esac
check "$rf" "$stock"
check "$index" "$html"
check "$stage/hub_rf" "$new"
test ! -e "$asset" && test ! -e "$rf.ng" && test ! -e "$index.ng" || exit 1
test "/proc/$(pidof hub_rf)/exe" -ef "$rf"
mkdir -m 700 "$save"
cp -p "$rf" "$index" "$save/"
check "$save/hub_rf" "$stock"
check "$save/index.html.gz" "$html"
cp "$stage/hub_rf" "$rf.ng"
chmod 755 "$rf.ng"
check "$rf.ng" "$new"
cp "$stage/index.html.gz" "$index.ng"
cp "$stage/nightglas-021a.js.gz" "$asset"
chmod 644 "$asset" "$index.ng"
# Erst nach vollständiger Bereitstellung umschalten.
trap 'trap - EXIT; restore; exit 1' EXIT
mv "$rf.ng" "$rf"
mv "$index.ng" "$index"
sha256sum "/data/harmony/$index" "/data/harmony/$asset" > "$save/active.sha256"
sync
restart
trap - EXIT
echo ACTIVE
