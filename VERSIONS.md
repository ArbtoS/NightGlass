[English](VERSIONS.md) · [Deutsch](VERSIONS.de.md) · [NightGlass](https://github.com/ArbtoS/NightGlass/#english)

# What changes?

| Version | Hub and web app | Elite |
|---|---|---|
| Harmony-NG 4.1.3 | Existing devices, commands and activities | Already includes the activity grid. |
| Nachtglas 0.101 | Manual mapping | Hardcoded rooms. The earlier standalone app required a separate launch. |
| NightGlass 0.2 | Web editor and radio service send optional per-slot metadata | Integrated UI uses your devices, up to eight rooms or six devices per page. |
| NightGlass 0.21 | Global shortcut, nine editor languages, per-slot switch and saved page titles | List mode without losing room assignments. Default room heading follows the Elite language. |
| NightGlass 0.22 | Global slot picker, reset per slot, native device visibility | Same Elite executable as 0.21. |
| NightGlass 0.23 · Harmony-NG 4.1.3 | The button and editor display the base source tag after the mod version. | Same Elite executable as 0.21. |
| NightGlass Setup 0.3 · Harmony-NG 4.1.3 | Windows and Linux, device selection, checks and configuration export | Slot check and local backup. No firmware changes. |
| NightGlass Setup 0.31 · Harmony-NG 4.1.3 | Official SSH deployment with preflight and backup | Platform and slot checks. Complete developer build required. |
| NightGlass 0.4 · Harmony-NG 4.1.3 | Installer with the v4-time64 hub application and web editor | Includes the v4 Elite application in English and German. |

**Field test** · The grid runs on the hub and Elite. No further issues have been observed in use since the last test. The base used for beta 0.4 is already in use.

[Build 53144848377](https://github.com/ArbtoS/NightGlass/actions/runs/53144848377) · Six installers for Windows, Linux and macOS (x64 and ARM64) passed self-tests. Both device packages and the SSH dry run on the hub were checked. Installation and recovery on hardware are pending.

[Build and test Setup](setup/README.md)

[Setup 0.31 · Build 53143035231](https://github.com/ArbtoS/NightGlass/actions/runs/53143035231) · Both x64 packages passed startup tests. The official SSH dry run succeeded on the hub with the upstream package. Setup rejects that package as a NightGlass build. Complete NightGlass device builds are missing. Installation on hardware remains untested. The test Elite requires `v4`, while the upstream Elite release contains `v4-time64`.

[Setup 0.3 · Build 53140909612](https://github.com/ArbtoS/NightGlass/actions/runs/53140909612) · Both x64 packages started in German and English with hidden windows. Archive and executable checksums verified. Windows package also started locally. A manually entered hub running 4.1.3 passed the backup round trip. Discovery did not find that hub. Elite and device changes used simulated data. Physical Elite USB and Linux hardware checks are pending.

## Selecting a theme

Select NightGlass in the theme menu. It uses the activity grid automatically unless navigation keys lock the list. Your saved layout remains unchanged. Another theme restores normal navigation. Return to NightGlass to reuse the mapping. The web editor remains available.

The [editor](nightglass.js) adds `nachtglas2` to the current mapping. The [radio service](hub_patch.py) sends metadata in name fragments. The [Elite](nachtglas.inc) reads them when drawing. Unassigned devices appear automatically. [Swipe previews and touch targets](raster.inc) share page boundaries. No app launcher is needed.

## Updates

The [updater](https://github.com/Harmony-NG/harmony-ng/blob/v4.1.3/payload/scripts/update.sh) requires a [signed manifest](https://github.com/Harmony-NG/harmony-ng/blob/v4.1.3/payload/source/ota_verify.c). The URL selects a mirror. Keep the official source. NightGlass has no signing key recognized by stock firmware. Official updates may overwrite these changes. Back up your mapping and restore stock files before upgrading. Revalidate source, checksums, web module, radio format and hardware before installing on a new base. The private USB watcher is excluded.

## Tests

German UI on Elite v4 and hub v4-time64, 15 entries verified over radio. English build compiled. Public hub installer tested with simulated process replacement and recovery. Other configurations and newer versions remain untested.

## Recovery

To keep Harmony-NG, follow the [Elite](GUIDE.md) and [hub](BUILD.md) rollback procedures. If access is lost, check the device-specific recovery instructions before proceeding.

The [Harmony-NG installer](https://github.com/Harmony-NG/harmony-ng/tree/v4.1.3/app/installer) can save original files during initial setup. To return to Logitech, locate the backup for that exact device. On the hub, select the option to return to stock firmware in the web interface and check the target and warnings. If the interface is unavailable, follow the [hub stock recovery instructions](https://github.com/Harmony-NG/harmony-ng/blob/v4.1.3/docs/FIRST_INSTALL_HUB.md). The [Elite has a separate recovery procedure](https://github.com/Harmony-NG/harmony-ng/blob/v4.1.3/docs/FIRST_INSTALL_REMOTE.md). A factory reset can erase the setup. Stop if the required original backup is missing.


## GitHub checks

The daily [workflow](.github/workflows/nightglas.yml) compares the signed manifest with the stable release. It builds compatible newer 4.1.x versions for hub and Elite. New series, changed web clients or failed builds block release. **Untested** marks only automatic builds for a new Harmony-NG base pending a field test. Updating instructions leaves that status unchanged. For **Stable**, use Actions → NightGlass → Run workflow on main, select stable, enter the tag and full commit ID and confirm the successful hardware test. GitHub assigns an issue for each release or failure. No devices are updated.

## Automated maintenance

For new 4.1.x versions the [workflow](.github/workflows/nightglas.yml) checks both patchers first. For missing single-line anchors the [maintenance job](.github/updatepflege.py) can propose up to three unique replacements. The model selects existing source lines on an isolated GitHub runner. [Verified downloads](.github/inference.json) come from [llama.cpp](https://github.com/ggml-org/llama.cpp) and [Qwen](https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF). Inference runs without an external AI service.

A repair produces only a draft and separate test builds. **Actions → NightGlass → run → Artifacts → nightglas-review** holds the proposed changes and bilingual release notes for 14 days. After successful builds an issue reports checksums. An open draft pauses retries for that version. After review and integration, close the issue and run **scan** again. Ambiguous matches, broader changes, new web modules and signature failures need separate review.

**repair-test** simulates an outdated declaration. On 4.1.3 all three reference checksums must match after repair. This test creates no release.
