[English](README.md) · [Deutsch](README.de.md) · [NightGlass](../README.de.md)

# Desktop-Assistent bauen

Beta 0.31 · Harmony-NG 4.1.3 · [Bedienung](../INSTALL.de.md)

[GitHub Actions](../.github/workflows/setup.yml) erstellt beide x64-Varianten bei Änderungen an Setup und Anleitung sowie auf manuellen Start. Die privaten ZIP-Dateien stehen 30 Tage als Artefakte bereit. Danach bei Bedarf **Run workflow** wählen. Es erfolgt keine Geräteinstallation. Die getrennte Firmwareprüfung bleibt auf Mod 0.23.

Lokal mit Python 3.14 in einer virtuellen Umgebung außerhalb des Projekts aus einem frischen Checkout bauen. Unter Linux werden zusätzlich squashfs-tools, Xvfb und xauth benötigt.

```text
python -m pip install -r setup/requirements.txt
python -B -m unittest discover -s setup
python -B setup/package.py
```

Der letzte Schritt benötigt einen Desktop oder unter Linux den Vorsatz `xvfb-run -a`. Ausgabe unter `out/setup/package`. Der Build prüft die AppImage-Laufzeit per SHA-256 und startet beide Sprachansichten verdeckt. Die Simulationen ersetzen keinen Test an einem zweiten Gerätepaar. Die Sicherung nutzt den [Standardexport](https://github.com/Harmony-NG/harmony-ng/blob/v4.1.3/docs/API.md) über SSH und speichert keine Schlüssel im Paket.

## SSH-Installation

Grundlage sind die [Hub-Anleitung](https://github.com/Harmony-NG/harmony-ng/blob/v4.1.3/docs/FIRST_INSTALL_HUB.md#L278-L297) und die [Elite-Anleitung](https://github.com/Harmony-NG/harmony-ng/blob/v4.1.3/docs/REMOTE.md#L76-L94). Der Paketbau prüft die Originalskripte und ihre Bibliotheken per SHA-256. Der Assistent verwendet ausschließlich diese Werkzeuge. Vor dem Aufruf eines vollständigen Entwicklerstands prüft er die NightGlass-Programmdatei, beim Hub auch den Editor und bei der Elite das Design. Weitere Komponenten des Gerätepakets müssen aus vertrauenswürdiger Quelle stammen.

Der Assistent prüft zuerst mit `--dry-run` bzw. `--check`, sichert die Konfiguration, prüft das Ziel erneut und vergleicht nach der Installation die laufende und installierte Programmdatei. Die normale Hub-Sicherung bleibt aktiv. Das offizielle Elite-Archiv 4.1.3 enthält `v4-time64`. Es passt nicht zur hier vorgesehenen Elite `v4`.
