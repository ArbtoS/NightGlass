[English](BUILD.md) · [Deutsch](BUILD.de.md) · [NightGlass](https://github.com/ArbtoS/NightGlass/#deutsch) · [Lokale Installation Schritt für Schritt](LOCAL.de.md)

# Entwickleranleitung für den Hub

## Vorbereitung

- Linux x86-64 mit Bash, Python 3.13, OpenSSH, curl und xz.
- Bash im entpackten Ordner mit `build_hub.py` öffnen.
- `harmony-hub` steht für den eigenen Hub im Netzwerk. Einen SSH-Alias einrichten oder den Namen in allen Befehlen durch `Benutzer@Adresse` ersetzen. Geräteidentität und SSH-Fingerabdruck prüfen. Der Zugang benötigt Administratorrechte.

Nur für Hub v4-time64 mit Harmony-NG 4.1.3. Konfiguration, Symbole und Zugangsdaten privat sichern. Wiederherstellungszugang bereithalten. Bei aktiven Aktionen, laufenden Updates, Platzmangel oder abweichenden Prüfsummen anhalten. Die Befehle einzeln ausführen.

## 1. Sichern und bauen

```bash
set -eu
umask 077
mkdir backup tc
ssh harmony-hub 'cd /data/harmony && cat VERSION platform && df -k /data && sha256sum bin/hub_rf www/app/index.html.gz'
scp -O harmony-hub:/data/harmony/bin/hub_rf backup/
scp -O harmony-hub:/data/harmony/www/app/index.html.gz backup/
sha256sum backup/*
```

Die beiden SHA-256-Werte mit den Originalen vergleichen. Nur bei Übereinstimmung fortfahren.

```bash
curl --fail -L https://toolchains.bootlin.com/downloads/releases/toolchains/mips32/tarballs/mips32--uclibc--stable-2026.08-1.tar.xz -o tc.xz
echo "bc4529aec62251d2dc59215944354b571dd8a66c4cfb17a552663f50a6d9e290  tc.xz" | sha256sum -c -
tar xJf tc.xz --strip-components=1 -C tc
python3 build_hub.py tc/bin/mips-linux-gcc backup/index.html.gz
cp hub.sh out/hub/
(cd out/hub && sha256sum hub.sh hub_rf index.html.gz nightglas-023.js.gz > SHA256SUMS)
```

## 2. Hub installieren

Erst nach erfolgreicher [Sicherung der Elite](GUIDE.de.md#2-belegung-prüfen) fortfahren. Der letzte Befehl ändert den Hub.

```bash
ssh harmony-hub 'umask 077 && mkdir /tmp/nightglas-02'
scp -O out/hub/{SHA256SUMS,hub.sh,hub_rf,index.html.gz,nightglas-023.js.gz} harmony-hub:/tmp/nightglas-02/
ssh harmony-hub 'cd /tmp/nightglas-02 && sha256sum -c SHA256SUMS && sh -n hub.sh && sh hub.sh install'
```

[Build](build_hub.py) prüft den Originaldienst vor der Änderung. [Installation](hub.sh) ersetzt den Funkdienst und bindet den [Editor](nightglass.js) in die Weboberfläche ein. Die Belegung bleibt unangetastet. Warte auf ACTIVE, lade die Weboberfläche ohne Cache und prüfe den NightGlass-Button bei der Elite. Vergleiche die Geräte mit der Sicherung. In PowerShell mit [Elite, Abschnitt 3](GUIDE.de.md#3-design-und-test) fortfahren, danach [Räume zuordnen](ROOMS.de.md).

## Rückbau

Stelle zuerst die Elite wieder her. Auf derselben Basis mit dem unveränderten Installationspaket ausführen. Nach einem Neustart bei leerem temporärem Verzeichnis die beiden Übertragungsschritte erneut ausführen. Bei fehlender Verbindung den gesicherten Wiederherstellungsweg nutzen.

```bash
ssh harmony-hub 'cd /tmp/nightglas-02 && sha256sum -c SHA256SUMS && sh hub.sh restore'
```

Erwarte RESTORED. Vergleiche Dienst und Index mit der Sicherung. Die Originale in `.nightglas-02-original` bleiben erhalten. Bei einem abgebrochenen Wechsel erst die Prüfsummen untersuchen. Nicht blind erneut starten.


## Frühere Teststände

Wechsel von 0.2, 0.21 oder 0.22 auf 0.23? Stelle zuerst die Hub-Originale nach der bisherigen Rückbauanleitung wieder her. Prüfe und archiviere den alten Rückfallordner außerhalb des Hubs, bevor du den Pfad wiederverwendest. Behalte die Slot-Belegung. Von 0.2 aus auch die Elite-Oberfläche neu bauen. Seit 0.21 bleibt die Elite unverändert. Die Theme-Dateien bleiben gleich.
