[English](README.md) · [Deutsch](README.de.md) · [NightGlass](../README.de.md)

# Desktop-Assistent bauen

Beta 0.3 · Harmony-NG 4.1.3 · [Bedienung](../INSTALL.de.md)

[GitHub Actions](../.github/workflows/setup.yml) erstellt beide x64-Varianten bei Änderungen an Setup und Anleitung sowie auf manuellen Start. Die privaten ZIP-Dateien stehen 30 Tage als Artefakte bereit. Danach bei Bedarf **Run workflow** wählen. Es erfolgt keine Geräteinstallation. Die getrennte Firmwareprüfung bleibt auf Mod 0.23.

Lokal mit Python 3.14 in einer virtuellen Umgebung außerhalb des Projekts aus einem frischen Checkout bauen. Unter Linux werden zusätzlich squashfs-tools, Xvfb und xauth benötigt.

```text
python -m pip install -r setup/requirements.txt
python -B -m unittest discover -s setup
python -B setup/package.py
```

Der letzte Schritt benötigt einen Desktop oder unter Linux den Vorsatz `xvfb-run -a`. Ausgabe unter `out/setup/package`. Der Build prüft die AppImage-Laufzeit per SHA-256 und startet beide Sprachansichten verdeckt. Die Simulationen ersetzen keinen Test an einem zweiten Gerätepaar. Die Sicherung nutzt den [Standardexport](https://github.com/Harmony-NG/harmony-ng/blob/v4.1.3/docs/API.md) über SSH und speichert keine Schlüssel im Paket.
