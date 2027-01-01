"""Prüft die signierte Basis, baut isoliert und veröffentlicht geprüfte Installationspakete im NightGlass-Repository."""
import hashlib, io, json, os, re, subprocess as sp, sys, tarfile, tempfile
from pathlib import Path
from urllib.request import urlopen
from urllib.error import HTTPError

BASE = "4.1.3"
MOD = "0.4"
OTA = "https://raw.githubusercontent.com/Harmony-NG/harmony-ng/ota4-time64/"
REPO = os.environ.get("GITHUB_REPOSITORY", "")
OWNER = REPO.partition("/")[0]
RUN = f"https://github.com/{REPO}/actions/runs/" + os.environ.get("GITHUB_RUN_ID", "")
KEYS = ['8dc02c332477f77994e21e3bb4f6c4103c7a8c01d8e2ce49d27373109af71e06','de5a64f49b11994e1b9b0e5af35f8ce9fce81b60dba9af55817c480cf8159ff0']
HASH = r"[0-9a-f]{64}"
FILES = ["setup/devices.py","setup/package.py","setup/deployment.py", ".github/devices.sh","build.py", "build_hub.py", "hub.sh", "source.sha256", "remote_ui.sha256",
         "remote_ui.en.sha256", *[n+s+".md" for n in ("BUILD","GUIDE","HUB") for s in ("",".de")]]

def check(condition, message):
    if not condition:
        raise ValueError(message)

def get(url, limit=80_000_000):
    with urlopen(url, timeout=90) as response:
        data = response.read(limit+1)
    check(len(data)<=limit, "Download too large")
    return data

def sha(data):
    return hashlib.sha256(data).hexdigest()

def gh(path, method="GET", **body):
    """Nur die Veröffentlichungsaufträge erhalten Schreibrechte auf GitHub."""
    cmd = ["gh","api","repos/"+REPO+("/"+path if path else ""),"-X",method]
    if body:
        cmd += ["--input","-"]
    return json.loads(sp.check_output(cmd,input=json.dumps(body).encode() if body else None))

def emit(**values):
    with open(os.environ["GITHUB_OUTPUT"],"a",encoding="utf8") as f:
        for key,value in values.items():
            check("\n" not in value and "\r" not in value,"Unsafe output")
            print(key+"="+value,file=f)

def version(v):
    check(re.fullmatch(r"[0-9]{1,4}\.[0-9]{1,4}\.[0-9]{1,4}",v),"Unexpected version")
    return tuple(map(int,v.split(".")))

def tag(v):
    version(v)
    return f"nightglas-{MOD}-hng-{v}"

def manifest():
    """Die Signatur vor dem Lesen von Version und Datei-Prüfsummen prüfen."""
    raw = get(OTA+"manifest.json",4_000_000)
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp)
        (d/"data").write_bytes(raw)
        (d/"sig").write_bytes(bytes.fromhex(get(OTA+"manifest.json.sig",512).decode().strip()))
        for key in KEYS:
            (d/"key").write_bytes(bytes.fromhex("302a300506032b6570032100"+key))
            if sp.run("openssl pkeyutl -verify -pubin -inkey key -keyform DER -rawin -in data -sigfile sig".split(),cwd=d,capture_output=True).returncode==0:
                m=json.loads(raw)
                check(m["platform"]=="v4-time64" and m["ota_installable"] is True,"Unsupported platform")
                return m
    raise ValueError("Invalid OTA signature")

def scan():
    """Nur neue offizielle Stände bauen. Der Probelauf erzeugt keinen Tag."""
    v=manifest()["version"]
    current=version(v)
    test=os.getenv("MODE") in ("test","repair-test")
    if not test and current<=version(BASE):
        return
    check(current[:2]==version(BASE)[:2] and current>=version(BASE),"New series needs manual review: "+v)
    latest=json.loads(get("https://api.github.com/repos/Harmony-NG/harmony-ng/releases/latest",4_000_000))
    check(latest["tag_name"]=="v"+v and not latest["prerelease"],"OTA and stable release differ")
    if not test:
        releases=json.loads(sp.check_output(["gh","api","--paginate","--slurp","repos/"+REPO+"/releases?per_page=100"]))
        if any(r["tag_name"]==tag(v) for page in releases for r in page):
            return
        # Solange der Entwurf offen ist, weder das Modell erneut laden noch doppelte Builds starten.
        if pending(v):
            print("Waiting for review",v)
            return
    digest=sha(get("https://codeload.github.com/Harmony-NG/harmony-ng/tar.gz/refs/tags/v"+v))
    asset=next(a for a in latest["assets"] if a["name"]==f"harmony-webui-v{v}.zip")
    webzip=asset["digest"].removeprefix("sha256:")
    check(re.fullmatch(HASH,webzip),"Web bundle digest")
    emit(v=v,source=digest,stock=mips_hash(v),webzip=webzip)

def mips_hash(v):
    m=manifest()
    check(m["version"]==v,"OTA changed")
    return m["files"]["bin/mips/hub_rf"]["sha256"]

def replace(file,old,new):
    p=Path(file)
    s=p.read_text("utf8")
    check(old in s,"Missing anchor: "+file)
    p.write_text(s.replace(old,new),encoding="utf8",newline="\n")

def adapt():
    """Baut auch im Schreibauftrag nur aus festen Dateinamen und geprüften Werten."""
    v=os.environ["V"]
    check(version(v)[:2]==version(BASE)[:2] and version(v)>=version(BASE),"Series")
    for key in ("SOURCE","STOCK"):
        check(re.fullmatch(HASH,os.environ[key]),key)
    for name in FILES:
        if not name.endswith(".sha256") and name!=".github/devices.sh":
            replace(name,BASE,v)
    replace("source.sha256",Path("source.sha256").read_text().strip(),os.environ["SOURCE"])
    for name in ("hub.sh","build_hub.py"):
        replace(name,"ab66ee99cfc7f4d42efad7908aaace0784ee4e2ed21d1ff20f8ed755a0f77d88",os.environ["STOCK"])

def elite():
    adapt()
    for lang in ("de","en"):
        sp.run([sys.executable,"-B","-X","utf8","make.py",lang,"--custom"],check=True)
        emit(**{lang:sha(Path("out/custom",lang,"remote_ui").read_bytes())})

def hub():
    """Nur die bekannte Web-Schnittstelle zulassen. Der Originalbau muss bitgenau passen."""
    adapt()
    m=manifest()
    check(m["version"]==os.environ["V"],"OTA changed")
    data=get(OTA+"www.tar.gz")
    check(sha(data)==m["files"]["www.tar.gz"]["sha256"],"Web archive")
    with tarfile.open(fileobj=io.BytesIO(data)) as t:
        shared=t.extractfile("app/assets/shared-Bu4fWcWg.js.gz").read()
        check(sha(shared)=="4564ae6b9129a96fc09597e5beb66e98649cfff525c199fcb0b2d96e539a70b5","New web client")
        web=t.extractfile("app/index.html.gz").read()
    Path("index.html.gz").write_bytes(web)
    # Der bisherige Sollwert gilt nur für die alte Basis. Den neuen im isolierten Bau ermitteln.
    replace("build_hub.py","verify(base/'hub_rf','efa623799d40a19e49b86b24a9d95a53565b0b4d74dbae18caa9cff23995584c')","pass")
    sp.run([sys.executable,"build_hub.py","tc/bin/mips-linux-gcc","index.html.gz"],check=True)
    emit(rf=sha(Path("out/hub/hub_rf").read_bytes()))

def finalize():
    adapt()
    for key in ("DE","EN","RF"):
        check(re.fullmatch(HASH,os.environ[key]),key)
    # Nur die bereits separat gebauten und geprüften Geräteprogramme übernehmen.
    check(re.fullmatch(HASH,os.environ["WEBZIP"]),"Web archive digest")
    replace(".github/devices.sh","8ebfb092976bf4983dbdf60a474e412bf6957eac7e3d9874a81820d38e61bd49",os.environ["WEBZIP"])
    replace("setup/deployment.py","efa623799d40a19e49b86b24a9d95a53565b0b4d74dbae18caa9cff23995584c",os.environ["RF"])
    for lang,name in (("DE","remote_ui.sha256"),("EN","remote_ui.en.sha256")):
        replace("setup/deployment.py",Path(name).read_text().split()[0],os.environ[lang])
        replace(name,Path(name).read_text().split()[0],os.environ[lang])
    for name in ("hub.sh","build_hub.py"):
        replace(name,"efa623799d40a19e49b86b24a9d95a53565b0b4d74dbae18caa9cff23995584c",os.environ["RF"])

def git(*args):
    return sp.check_output(["git",*args],text=True).strip()

def publish():
    """Ein eigener Tag bewahrt den getesteten Stand. main und vorhandene Tags bleiben bestehen."""
    finalize()
    v=os.environ["V"]
    check(version(v)>version(BASE),"Existing base")
    ref=tag(v)
    git("add","--",*FILES)
    git("-c","user.name=github-actions[bot]","-c","user.email=41898282+github-actions[bot]@users.noreply.github.com","commit","-m",ref)
    head=git("rev-parse","HEAD")
    if git("ls-remote","--tags","origin","refs/tags/"+ref):
        git("fetch","origin","refs/tags/"+ref)
        check(git("rev-parse","FETCH_HEAD^{tree}")==git("rev-parse","HEAD^{tree}"),"Tag conflict")
        head=git("rev-parse","FETCH_HEAD")
    else:
        git("push","origin","HEAD:refs/tags/"+ref)
    from setup_release import publish as release_packages
    release_packages(int(os.environ["GITHUB_RUN_ID"]),head,MOD,v)
    notify("Untested",ref,head)

def review_title(v):
    return f"NightGlass {MOD} · Harmony-NG {v} · Entwurf prüfen"

def pending(v):
    """Offene Entwürfe der eigenen Automatik ermitteln, auch nach mehr als 100 Issues."""
    pages=json.loads(sp.check_output(["gh","api","--paginate","--slurp",
                   "repos/"+REPO+"/issues?state=open&creator=github-actions%5Bbot%5D&per_page=100"]))
    return any(item["title"]==review_title(v) for page in pages for item in page)

def review():
    """Bei öffentlichem Repository nur veröffentlichungsfähige Entwürfe melden."""
    v=os.environ["V"]
    version(v)
    title=review_title(v)
    if any(i["title"]==title for i in gh("issues?state=open&per_page=100")):
        return
    hashes="\n".join(f"- {k} {os.environ[k]}" for k in ("RF","DE","EN"))
    gh("issues","POST",title=title,assignees=[OWNER],
       body=f"@{OWNER} Hub und Elite DE/EN gebaut. Hardwaretest offen. Kein Release. "
            f"[Entwurf und Release-Notizen im Lauf]({RUN}) · nightglas-review · 14 Tage\n\n{hashes}")

def stable():
    """Der Eigentümer bestätigt genau den getesteten Commit, ohne Neubau."""
    ref=os.environ["TAG"]
    head=os.environ["TESTED"]
    check(os.environ["GITHUB_ACTOR"]==OWNER and os.environ["CONFIRM"]=="true","Owner confirmation required")
    v=ref.split("-hng-")[-1]
    check(ref==tag(v) and re.fullmatch("[0-9a-f]{40}",head),"Release identity")
    r=gh("releases/tags/"+ref)
    check(r["prerelease"] and not r["draft"] and r["name"] in (f"NightGlass {MOD} · Harmony-NG {v} · Untested", f"NightGlass Beta {MOD} · Harmony-NG {v}")
          and r["author"]["login"]=="github-actions[bot]" and "Commit "+head in r["body"]
          and gh("git/ref/tags/"+ref)["object"]["sha"]==head,"Tag or commit mismatch")
    gh("releases/"+str(r["id"]),"PATCH",prerelease=False,make_latest="legacy",
       name=f"NightGlass {MOD} · Harmony-NG {v} · Stable",body=r["body"].replace("Hardware installation pending.","Hardware test confirmed.").replace("Installation auf Hardware noch ungeprüft.","Praxistest bestätigt."))
    notify("Stable",ref,head)

def notify(state,ref="",head=""):
    """Gleiche offene Fehlermeldungen nicht täglich wiederholen."""
    title=f"NightGlass {MOD} · {state} · {ref or 'Harmony-NG'}"
    if any(i["title"]==title for i in gh("issues?state=open&per_page=100")):
        return
    url=f"https://github.com/{REPO}/releases/tag/{ref}" if ref else ""
    gh("issues","POST",title=title,assignees=[OWNER],body=f"@{OWNER}\n\n{url}\n\n{head}\n\n[Actions]({RUN})")

def test():
    """Probe ohne Git-Schreibzugriff oder Benachrichtigung."""
    finalize()
    if os.environ["V"]==BASE:
        check(not git("diff","--name-only","--",*FILES),"Reference mismatch: "+git("diff","--stat"))
    print("Validated",os.environ["V"],os.environ["DE"],os.environ["EN"],os.environ["RF"])

if __name__=="__main__":
    if sys.argv[1]=="prepare":
        # Nur im isolierten, lesenden Build. Keine GitHub-Schreibrechte.
        finalize()
        sys.exit(0)
    check(REPO=="ArbtoS/NightGlass" and os.environ["GITHUB_REF"]=="refs/heads/main","NightGlass main only")
    {"review":review,"test":test,"scan":scan,"hub":hub,"elite":elite,"publish":publish,"stable":stable,
     "failure":lambda:notify("Prüfung fehlgeschlagen")}[sys.argv[1]]()
