"""Pre-Release aus den sieben geprüften ZIPs eines einzelnen Build-Laufs."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess as sp
import tempfile
import zipfile

REPO = os.environ["GITHUB_REPOSITORY"]
TARGETS = {"Windows": "exe", "Linux": "AppImage", "macOS": "dmg"}


def api(path):
    return json.loads(sp.check_output(["gh","api",f"repos/{REPO}"+path]))


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def check_zip(path, ext):
    """Prüft die inneren Dateien zusätzlich zum GitHub-Artefaktdigest."""
    with zipfile.ZipFile(path) as z:
        check(z.testzip() is None, "corrupt ZIP")
        entries = z.read("SHA256SUMS").decode().splitlines()
        for line in entries:
            digest, name = line.split("  ",1)
            check(hashlib.sha256(z.read(name)).hexdigest()==digest, name)
        if ext:
            check(len(entries)==1 and entries[0].endswith("  NightGlass-Setup."+ext), ext)
            check({"INSTALL.md","INSTALL.de.md","LICENSE.md","Harmony-NG-LICENSE.txt"} <= set(z.namelist()), "guides")
        else:
            check(len(entries)+1==len(z.namelist()), "device manifest")
            for f in ("Hub/bin/hub_rf","Elite/bin/remote_ui","Elite/bin/remote_sync"):
                check(z.read(f).startswith(b"\x7fELF"), f)


def collect(directory, run, mod, base):
    """Nur verwaltete Dateinamen übernehmen und keine heruntergeladenen Programme ausführen."""
    prefix=f"NightGlass-Setup-{mod}-HNG-{base}"
    names={f"{prefix}-{system}-{arch}":ext for system,ext in TARGETS.items() for arch in ("x64","arm64")}
    names[f"NightGlass-Devices-{mod}-HNG-{base}"]=None
    items=api(f"/actions/runs/{run}/artifacts?per_page=100")["artifacts"]
    hashes={}
    for item in items:
        name=item["name"]
        if name not in names:
            continue
        path=directory/(name+".zip")
        check(not item["expired"] and not path.exists(), name)
        with path.open("xb") as f:
            sp.run(["gh","api",f"repos/{REPO}/actions/artifacts/{item['id']}/zip"],stdout=f,check=True)
        digest=hashlib.sha256(path.read_bytes()).hexdigest()
        check("sha256:"+digest==item["digest"],name)
        check_zip(path,names[name])
        hashes[path.name]=digest
    check(len(hashes)==len(names),"Missing package")
    sums=directory/"SHA256SUMS.txt"
    sums.write_text("".join(f"{h}  {n}\n" for n,h in sorted(hashes.items())),encoding="utf8")
    hashes[sums.name]=hashlib.sha256(sums.read_bytes()).hexdigest()
    return hashes


def publish(run, head, mod, base):
    """Erst nach Digestvergleich aller hochgeladenen Dateien den Entwurf freigeben."""
    check(REPO=="ArbtoS/NightGlass", "Unexpected repository")
    check(re.fullmatch("[0-9a-f]{40}",head) and re.fullmatch(r"\d+\.\d+\.\d+",base), "version")
    tag=f"nightglas-{mod}-hng-{base}"
    title=f"NightGlass {mod} · Harmony-NG {base} · Untested"
    url=f"https://github.com/{REPO}"
    notes=f"""**English** · [Setup guide]({url}/blob/main/INSTALL.md) · [Menu and layout]({url}/#english)

Select **NightGlass-Setup** for Windows, Linux or macOS. Use **x64** for Intel/AMD or **arm64** for Apple Silicon and ARM PCs. Both device applications are included. Match the HNG version to both devices. Hub v4-time64 and Elite v4 only. Hardware installation pending.

**Deutsch** · [Installationsanleitung]({url}/blob/main/INSTALL.de.md) · [Menü und Anordnung]({url}/#deutsch)

**NightGlass-Setup** für Windows, Linux oder macOS auswählen. **x64** für Intel/AMD oder **arm64** für Apple Silicon und ARM-PCs verwenden. Beide Geräteanwendungen sind enthalten. Die HNG-Version muss zu beiden Geräten passen. Nur Hub v4-time64 und Elite v4. Installation auf Hardware noch ungeprüft.

Commit {head}

[Build]({url}/actions/runs/{run})"""
    with tempfile.TemporaryDirectory() as tmp:
        folder=Path(tmp)
        hashes=collect(folder,run,mod,base)
        from third_party import package
        source=package(folder,mod,base)
        sums=folder/"SHA256SUMS.txt"
        del hashes[sums.name]
        for item in (source,Path("INSTALL.md"),Path("INSTALL.de.md")):
            if item!=source:
                (folder/item.name).write_bytes(item.read_bytes())
            hashes[item.name]=hashlib.sha256(item.read_bytes()).hexdigest()
        sums.write_text("".join(f"{h}  {n}\n" for n,h in sorted(hashes.items())),encoding="utf8")
        hashes[sums.name]=hashlib.sha256(sums.read_bytes()).hexdigest()
        sp.run(["gh","release","create",tag,"--target",head,"--draft","--prerelease","--title",title,
                "--notes",notes,*map(str,sorted(folder.iterdir()))],check=True)
        release=next(r for r in api("/releases?per_page=100") if r["tag_name"]==tag and r["draft"])
        expected={n:"sha256:"+h for n,h in hashes.items()}
        assets=api("/releases/"+str(release["id"])+"/assets")
        check({a["name"]:a["digest"] for a in assets}==expected,"upload verification")
        sp.run(["gh","release","edit",tag,"--draft=false","--prerelease","--latest=false"],check=True)
        check(api("/git/ref/tags/"+tag)["object"]["sha"]==head,"tag")
        print(url+"/releases/tag/"+tag)
