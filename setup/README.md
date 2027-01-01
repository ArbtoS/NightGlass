[English](README.md) · [Deutsch](README.de.md) · [NightGlass](../README.md)

# Build the desktop assistant

Beta 0.3 · Harmony-NG 4.1.3 · [User guide](../INSTALL.md)

[GitHub Actions](../.github/workflows/setup.yml) builds both x64 packages on setup and guide changes or manual dispatch. The private ZIP artifacts expire after 30 days. Use **Run workflow** to rebuild them. No device installation is triggered. Separate firmware checks still target mod 0.23.

Build from a clean checkout with Python 3.14 in a virtual environment outside the project. Linux also requires squashfs-tools, Xvfb and xauth.

```text
python -m pip install -r setup/requirements.txt
python -B -m unittest discover -s setup
python -B setup/package.py
```

The last step needs a desktop or the prefix `xvfb-run -a` on Linux. Output goes to `out/setup/package`. The build verifies the AppImage runtime with SHA-256 and starts both languages with hidden windows. Simulated tests do not establish compatibility with a second pair of devices. Backup uses the [standard export](https://github.com/Harmony-NG/harmony-ng/blob/v4.1.3/docs/API.md) over SSH. No keys are packaged.
