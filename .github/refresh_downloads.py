"""Aktualisiert die Installer eines passenden NightGlass-Releases."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess as sp
import tempfile
import zipfile

from setup_release import api, check, collect, REPO

GUIDES = ("INSTALL.md", "INSTALL.de.md")
SUMS = "SHA256SUMS.txt"


def edit(path, **fields):
    """Metadaten ändern, ohne Dateien zu überschreiben."""
    return json.loads(sp.check_output(["gh","api","repos/"+REPO+path,"-X","PATCH","--input","-"],
                                       input=json.dumps(fields).encode()))


def rename(item, name):
    return edit("/releases/assets/"+str(item["id"]),name=name)


def remove(item):
    sp.run(["gh","api","repos/"+REPO+"/releases/assets/"+str(item["id"]),"-X","DELETE"],check=True)


def swap(release, files, body):
    """Erst alles hochladen und prüfen. Alte Dateien bis zur Endkontrolle aufbewahren."""
    path="/releases/"+str(release["id"])
    old={a["name"]:a for a in release["assets"]}
    suffix="."+os.environ["GITHUB_RUN_ID"]+"."+os.environ["GITHUB_RUN_ATTEMPT"]
    staged, moved, active = {}, {}, {}
    digests={n:"sha256:"+hashlib.sha256(f.read_bytes()).hexdigest() for n,f in files.items()}
    changed=False
    try:
        for name,f in files.items():
            if old.get(name,{}).get("digest")==digests[name]:
                continue
            url=f"https://uploads.github.com/repos/{REPO}{path}/assets?name={name}{suffix}.new"
            data=sp.check_output(["gh","api",url,"--method","POST","--input",str(f),
                                  "-H","Content-Type: application/octet-stream"])
            staged[name]=json.loads(data)
            check(staged[name]["digest"]==digests[name] and staged[name]["state"]=="uploaded",name)
        current=api(path)
        check(current["prerelease"] and not current["draft"] and current["body"]==release["body"],
              "Release changed during upload")
        check(api("/commits/main")["sha"]==os.environ["CHECKED_HEAD"],"main changed")
        for name,item in staged.items():
            if name in old:
                moved[name]=rename(old[name],name+suffix+".previous")
            active[name]=rename(item,name)
        edit(path,body=body)
        changed=True
        final=api(path)
        live={a["name"]:a["digest"] for a in final["assets"]}
        check(all(live.get(n)==h for n,h in digests.items()),"Release digest mismatch")
        check(final["body"].replace("\r","")==body.replace("\r",""),"Release notes")
    except Exception:
        if changed:
            edit(path,body=release["body"])
        for name in reversed(list(staged)):
            if name in active:
                rename(active[name],name+suffix+".new")
            if name in moved:
                rename(moved[name],name)
            remove(staged[name])
        raise
    for item in moved.values():
        remove(item)
    print("Verified downloads:",sorted(digests))


def main():
    check(REPO=="ArbtoS/NightGlass","Unexpected repository")
    run=int(os.environ["BUILD_ID"])
    build=api(f"/actions/runs/{run}")
    check(build["head_repository"]["full_name"]==REPO and build["head_branch"]=="main"
          and build["event"] in ("push","workflow_dispatch") and build["conclusion"]=="success"
          and build["path"]==".github/workflows/setup.yml","Untrusted build")
    head=build["head_sha"]
    os.environ["CHECKED_HEAD"]=sp.check_output(["git","rev-parse","HEAD"],text=True).strip()
    sp.run(["git","merge-base","--is-ancestor",head,"HEAD"],check=True)
    config=Path("setup/devices.py").read_text()
    mod,base=[re.search('^'+k+' = "([0-9.]+)"',config,re.M)[1] for k in ("VERSION","BASE")]
    tag=f"nightglas-{mod}-hng-{base}"
    release=next((r for r in api("/releases?per_page=100") if r["tag_name"]==tag),None)
    if not release or not release["prerelease"] or release["draft"] or release.get("immutable"):
        print("No matching mutable pre-release")
        return
    check(release["name"] in (f"NightGlass Beta {mod} · Harmony-NG {base}", f"NightGlass {mod} · Harmony-NG {base} · Untested"),"Release identity")
    # Keine laufende oder ältere Geräteversion unter einer vorhandenen Nummer austauschen.
    paths=["setup","theme","*.c","*.py","*.inc","*.sha256","requirements.txt","nightglass.js",
           "LICENSE.md",".github/devices.sh",":(exclude).github/*.py",":(exclude)setup/*.md"]
    for first,last in ((tag,head),(head,"HEAD")):
        sp.run(["git","diff","--exit-code","--name-only",first,last,"--",*paths],check=True)
    match=re.search(r"\[Build\]\(https://github.com/ArbtoS/NightGlass/actions/runs/(\d+)\)",release["body"])
    check(match is not None,"Build link")
    if run<int(match[1]):
        print("Already current or superseded")
        return
    with tempfile.TemporaryDirectory() as tmp:
        folder=Path(tmp)
        hashes=collect(folder,run,mod,base)
        files={n:folder/n for n in hashes if n.startswith("NightGlass-Setup-")}
        check(len(files)==6,"Six installers required")
        for p in files.values():
            with zipfile.ZipFile(p) as z:
                for guide in GUIDES:
                    check(z.read(guide).replace(b"\r\n",b"\n")==Path(guide).read_bytes(),p.name+" "+guide)
        previous={a["name"]:a["digest"] for a in release["assets"]}
        from third_party import package
        source=package(folder,mod,base)
        files[source.name]=source
        files.update({g:Path(g) for g in GUIDES})
        device=f"NightGlass-Devices-{mod}-HNG-{base}.zip"
        check(re.fullmatch("sha256:[0-9a-f]{64}",previous[device]),"Missing device digest")
        checks={n:hashlib.sha256(f.read_bytes()).hexdigest() for n,f in files.items()}
        checks[device]=previous[device].split(":")[1]
        files[SUMS]=folder/SUMS
        files[SUMS].write_text("".join(f"{h}  {n}\n" for n,h in sorted(checks.items())))
        if all(previous.get(n)=="sha256:"+hashlib.sha256(f.read_bytes()).hexdigest() for n,f in files.items()):
            return
        body=release["body"].replace(match[0],f"[Build](https://github.com/{REPO}/actions/runs/{run})")
        body=re.sub(r"(?m)^Installer commit .*\n?", "",body).rstrip()+f"\n\nInstaller commit {head}"
        swap(release,files,body)


if __name__=="__main__":
    main()
