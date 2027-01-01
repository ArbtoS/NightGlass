"""NightGlass-Entwicklerstände über die originalen Harmony-NG-Werkzeuge einspielen."""
import contextlib
import importlib
import gzip
import hashlib
import io
import os
from pathlib import Path
import runpy
import shutil
import sys
import tempfile
import time
import urllib.request

import devices as hw

# Aus dem Harmony-NG-Tag v4.1.3. Kein Python-Code aus dem gewählten Geräteordner.
TOOLS = {
    # deploy_hub vergleicht auch beim Probelauf die vorhandenen Systemabbilder.
    "tools/install_kernel6.py": "c89c83e89c0053615820d45207305db9bce84fc89cc6893b3c93b1ecbd563b81",
    "tools/progress.py": "6717aff77aa137c62850f75ed1e3977bbf41fd47eeed45b48a0a5984a2a04478",
    "tools/link_speed.py": "31890720f94861c9c22c97795decd20ca8fc89c7fdc9ec034cb86cdee35de22b",
    "tools/uncut.py": "dece79efa7c4c14f0316cc4ad39de6171d1de4035eea8f72ab5684e2ac526768",
    "build/deploy_hub.py": "8128968da22cbdafc107c3b38a113d2664d9551ccc777365fab9b51ed4fa76b0",
    "remote/deploy_remote.py": "e5d234895197ae5a3e75af090173f7b2c659f847393b42cb3aef3040abd10e1d",
    "tools/ssh_hostkeys.py": "e2c47ca866f83a64e8b25f696254486008a10f0ced372fb87613512fc7bede01",
    "tools/ssh_session.py": "5062d1a525ef3f629c6c77a0e596151be549a535a962279594cad12622daa968",
    "tools/backup_location.py": "ee19681fa17e6473468dc7330e0793682298a52d1ad170ae45d56b7c0e9129db",
    "tools/backup_hub.py": "8f0dc03591331498e7d4c52adbdba6dee8689932f2890be8684ab9394fec20d9",
}
PROGRAM = {"Hub": "deploy_hub.py", "Elite": "deploy_remote.py"}
REF = Path(__file__).resolve().parent / "reference"
BIN = {"Hub":"bin/hub_rf", "Elite":"bin/remote_ui"}
HUB = "efa623799d40a19e49b86b24a9d95a53565b0b4d74dbae18caa9cff23995584c"
ELITE = {"a6eac4f776a6e6414728f0f5fefff69cbb3fd073444c72240721cbaeb764b8dc",
         "cc291d6787f9741538e76f28346d315b535cac3be50e35ddb2465a8f37e9da45"}
WAIT_SECONDS = 120  # Nach dem Neustart kann USB-Ethernet kurzzeitig fehlen.


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def prepare_tools(folder):
    """Nur beim Paketbau Originalwerkzeuge laden und ihre bekannten Prüfsummen prüfen."""
    for name,expected in TOOLS.items():
        dest=folder/name
        dest.parent.mkdir(parents=True,exist_ok=True)
        data=urllib.request.urlopen("https://raw.githubusercontent.com/Harmony-NG/harmony-ng/v4.1.3/"+name,timeout=45).read()
        if hashlib.sha256(data).hexdigest()!=expected:
            raise ValueError(name)
        dest.write_bytes(data)


def test_tools():
    """Die unveränderten Programme inklusive Importe im verpackten Prozess starten."""
    with tempfile.TemporaryDirectory() as tmp:
        folder=Path(tmp)
        source=folder/"empty"
        source.mkdir()
        stage("Hub",source,folder)
        for name in ("ssh_hostkeys","ssh_session","backup_location","backup_hub","install_kernel6"):
            sys.path.insert(0,str(folder/"tools"))
            try:
                module=importlib.import_module(name)
                if name=="install_kernel6" and not module.hub_images_cmd(1024,2048):
                    raise hw.Problem("tools")
            finally:
                sys.path.pop(0)
        for role in PROGRAM:
            with contextlib.redirect_stdout(io.StringIO()):
                old=sys.argv
                try:
                    sys.argv=[PROGRAM[role],"--help"]
                    runpy.run_path(str(folder/PROGRAM[role]),run_name="__main__")
                except SystemExit as exc:
                    if exc.code!=0:
                        raise
                finally:
                    sys.argv=old


def check_bundle(role, folder, status):
    """Prüft die App eines vollständigen lokalen Entwickler-Builds vor der SSH-Vorprüfung."""
    try:
        if (folder/"VERSION").read_text().strip()!=hw.BASE or (folder/"bin/platform").read_text().strip()!=status.split()[0]:
            raise hw.Problem("platform")
        binary=digest(folder/BIN[role])
        if role=="Hub":
            app=folder/"www/app"
            if binary!=HUB or not (folder/"bin/hub_daemon").is_file():
                raise hw.Problem("bundle")
            if gzip.decompress((app/"assets/nightglas-023.js.gz").read_bytes())!=(REF/"nightglass.js").read_bytes():
                raise hw.Problem("bundle")
            if b"nightglas-023.js" not in gzip.decompress((app/"index.html.gz").read_bytes()):
                raise hw.Problem("bundle")
        else:
            if binary not in ELITE:
                raise hw.Problem("bundle")
            for name in ("theme.json","manifest.json"):
                if digest(folder/"bin/themes/nachtglas"/name)!=digest(REF/name):
                    raise hw.Problem("bundle")
            for name in ("remote_sync","remote_fonts_v1.bin","remote_bidi_v1","busybox"):
                if not (folder/"bin"/name).is_file():
                    raise hw.Problem("bundle")
        return binary
    except (OSError,ValueError,EOFError):
        raise hw.Problem("bundle") from None


def stage(role, source, dest):
    """Nur Gerätedaten in eine private Arbeitskopie übernehmen. Keine fremden Hostprogramme."""
    entries=["bin","VERSION"]
    if role=="Hub":
        entries+=["www","scripts","config","kernel6"]
    else:
        entries+=["init.sh","remote_watchdog.sh","safe_reboot.sh","factory_reset.sh","rcS.local"]
    for entry in entries:
        item=source/entry
        if not item.exists():
            continue
        if any(f.is_symlink() or f.is_junction() for f in [item,*item.rglob("*")]):
            raise hw.Problem("bundle")
        if item.is_dir():
            shutil.copytree(item,dest/entry)
        else:
            shutil.copyfile(item,dest/entry)
    for name,expected in TOOLS.items():
        tool=REF/name
        if digest(tool)!=expected:
            raise hw.Problem("tools")
        target=dest/(name if name.startswith("tools/") else tool.name)
        target.parent.mkdir(exist_ok=True)
        shutil.copyfile(tool,target)


def arguments(role,host,key,check):
    """Ausschließlich die normalen Optionen, keine Ersteinrichtung oder Systemmigration."""
    host=hw.address(host)
    args=[host,"--no-icons"] if role=="Hub" else ["--ip",host]
    args.extend(["--key",str(key)])
    if check:
        args.append("--dry-run" if role=="Hub" else "--check")
    return args


def invoke(role,work,host,key,check,backup):
    """Originalprogramm mit gesperrtem Eingabekanal ausführen. Rückfragen nie automatisch bestätigen."""
    path=work/PROGRAM[role]
    old_argv,old_stdin,old_path=sys.argv,sys.stdin,sys.path[:]
    oldenv={k:os.environ.get(k) for k in ("HNG_BACKUP_DIR","LD_LIBRARY_PATH")}
    try:
        sys.argv=[str(path),*arguments(role,host,key,check)]
        sys.stdin=io.StringIO("")
        os.environ["HNG_BACKUP_DIR"]=str(backup.resolve())
        os.environ.pop("LD_LIBRARY_PATH",None)
        with contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()):
            try:
                runpy.run_path(str(path),run_name="__main__")
            except SystemExit as exc:
                if exc.code not in (0,None):
                    raise hw.Problem("preflight" if check else "deploy") from None
    finally:
        sys.argv,sys.stdin,sys.path=old_argv,old_stdin,old_path
        for k,v in oldenv.items():
            if v is None:
                os.environ.pop(k,None)
            else:
                os.environ[k]=v


def confirm_target(role,host,key,status):
    """Bei abweichender Plattform, laufendem Update oder geänderter Auswahl anhalten."""
    if hw.probe(role,host,key)!=status:
        raise hw.Problem("changed")
    if role=="Hub":
        if not hw.read(role,host,key,"uname -r").startswith(b"6.18."):
            raise hw.Problem("platform")
    else:
        hw.read(role,host,key,"test ! -e /tmp/remote_ui.ota.gz && test ! -e /tmp/remote_ota_pkg && test ! -e /data/remote_ui.new && echo OK")


def install(role,host,key,status,folder,save):
    """Vorprüfung, neue Sicherung und Installation. Nach unklarem Ausgang niemals erneut schreiben."""
    host=hw.address(host)
    if not shutil.which("scp") or not shutil.which("ssh"):
        raise hw.Problem("key")
    with tempfile.TemporaryDirectory() as tmp:
        work=Path(tmp)
        stage(role,Path(folder),work)
        expected=check_bundle(role,work,status)
        confirm_target(role,host,key,status)
        invoke(role,work,host,key,True,save)
        saved=hw.backup(role,host,key,status,save)
        if hw.verify(saved)!=role:
            raise hw.Problem("data")
        confirm_target(role,host,key,status)
        try:
            invoke(role,work,host,key,False,save)
        except Exception as exc:
            raise hw.Problem("deploy") from exc
        deadline=time.monotonic()+WAIT_SECONDS
        target="/data/harmony/bin/hub_rf" if role=="Hub" else "/data/remote_ui"
        process=Path(target).name
        cmd=f"sha256sum {target} /proc/$(pidof {process})/exe"
        while time.monotonic()<deadline:
            time.sleep(5)
            try:
                if hw.probe(role,host,key)!=status:
                    continue
                lines=hw.read(role,host,key,cmd).decode().splitlines()
                if len(lines)==2 and all(s.startswith(expected+" ") for s in lines):
                    return saved
            except hw.Problem:
                continue
        raise hw.Problem("restart")
