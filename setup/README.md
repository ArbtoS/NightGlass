[English](README.md) · [Deutsch](README.de.md) · [NightGlass](../README.md)

# Build the desktop assistant

Beta 0.4 · [User guide](../INSTALL.md)

[GitHub Actions](../.github/workflows/setup.yml) builds the Elite interfaces, both SSH application packages and Windows, Linux and macOS installers for x64 and ARM64. Private artifacts are available for 30 days. For a local build, first extract the matching device artifact into `out/devices`. Builds never install on hardware.

Build from a clean checkout with Python 3.14 in a virtual environment outside the project. Linux also requires squashfs-tools, Xvfb and xauth.

```text
python -m pip install -r setup/requirements.txt
python -B -m unittest discover -s setup
python -B setup/package.py
```

The last step needs a desktop or the prefix `xvfb-run -a` on Linux. Output goes to `out/setup/package`. The build verifies the AppImage runtime with SHA-256 and starts both languages with hidden windows. Simulated tests do not establish compatibility with a second pair of devices. Backup uses the [standard export](https://github.com/Harmony-NG/harmony-ng/blob/v4.1.3/docs/API.md) over SSH. No keys are packaged.

## SSH deployment

See the [hub guide](https://github.com/Harmony-NG/harmony-ng/blob/v4.1.3/docs/FIRST_INSTALL_HUB.md#L278-L297) and [Elite guide](https://github.com/Harmony-NG/harmony-ng/blob/v4.1.3/docs/REMOTE.md#L76-L94). Packaging verifies the original scripts and helper modules with SHA-256. Setup uses only these tools. It checks the NightGlass binary plus the hub editor or Elite theme before using a full developer build. All other components must come from a trusted source.

Setup runs `--dry-run` or `--check`, saves the configuration, rechecks the target and compares the running and installed binaries after deployment. The standard hub backup stays enabled. The official 4.1.3 remote archive targets `v4-time64`, incompatible with the `v4` Elite supported here.
