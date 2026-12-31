#!/bin/sh
# Läuft unabhängig vom USB-Kabel weiter. Ausschließlich die geprüfte Oberfläche wechseln.
set -eu
cd /data
old=$1
new=$2
pid=$3
work=/tmp/nachtglas-usb
stage=remote_ui.nachtglas-new
# Die Kopie liegt schon auf der Datenpartition. Ein Umbenennen ist dort atomar.
hash() { sha256sum "$1" | awk '{print $1}'; }
idle() {
    test ! -e /tmp/remote_ui.ota.gz && test ! -e /tmp/remote_ui.ota.meta &&
    test ! -e /tmp/remote_ota_pkg && test ! -e remote_ui.new
}
healthy() {
    p=$(pidof remote_ui) || return 1
    test "$p" != "$pid" && test "$(hash /proc/$p/exe)" = "$new" &&
    grep -Eq 'Loaded [0-9]+ activities' /tmp/remote_ui.log &&
    grep -q 'Opened touchscreen' /tmp/remote_ui.log &&
    grep -q 'version report over RF' /tmp/remote_ui.log
}
test "$(hash remote_ui)" = "$old"
test "$(hash "$work/ui")" = "$new"
test "$(pidof remote_ui)" = "$pid"
test ! -e "$stage"
test ! -e remote_ui.ng-prev
idle
ln remote_ui remote_ui.ng-prev
# Bei Vorbereitungsausfall bleibt die laufende Datei erhalten.
trap 'if test "$(hash remote_ui)" = "$old"; then rm -f "$stage" remote_ui.ng-prev; fi' EXIT
cp "$work/ui" "$stage"
chmod 755 "$stage"
test "$(hash "$stage")" = "$new"
sync
idle
test "$(pidof remote_ui)" = "$pid"
test "$(hash remote_ui)" = "$old"
mv -f "$stage" remote_ui
sync
kill -TERM "$pid" || true
# Der Supervisor muss länger als eine kurze Startschleife stabil laufen.
for i in 1 2 3 4 5 6; do
    sleep 5
    if healthy; then
        first=$p
        sleep 15
        if healthy && test "$first" = "$p"; then
            rm -f remote_ui.ng-prev
            echo OK > "$work/result"
            exit 0
        fi
    fi
done
# Niemals einen zwischenzeitlichen offiziellen Updatevorgang überschreiben.
idle
test "$(hash remote_ui)" = "$new"
test "$(hash remote_ui.ng-prev)" = "$old"
mv -f remote_ui.ng-prev remote_ui
sync
kill -TERM "$(pidof remote_ui)" || true
echo ROLLBACK > "$work/result"
exit 1
