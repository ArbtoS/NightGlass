"""Prüft die eingebetteten SSH-Anwendungsdateien vor dem Packen und vor jedem Einsatz."""
from pathlib import Path
import tempfile
import zipfile
import shutil
import deployment as deploy
import devices as hw

PACK = deploy.REF / "devices.zip"
REQUIRED = {
    "Hub": ["scripts/update.sh", "bin/libbearssl.so.0", "bin/hub_daemon", "bin/hub_rf", "www/app/index.html.gz"],
    "Elite": ["rcS.local", "init.sh", "remote_watchdog.sh", "safe_reboot.sh", "factory_reset.sh",
              "bin/remote_ui.en", "bin/remote_ui.de", "bin/remote_sync", "bin/busybox"]
}


def verify(root):
    """Prüft auch auf fehlende oder zusätzliche Dateien nach dem Artefakttransfer."""
    manifest = (root/"SHA256SUMS").read_text("utf8").splitlines()
    actual = {f.relative_to(root).as_posix(): deploy.digest(f)
              for f in root.rglob("*") if f.is_file() and f != root/"SHA256SUMS"}
    expected = {name: h for h,name in (line.split("  ",1) for line in manifest)}
    if actual != expected or len(expected) != len(manifest):
        raise hw.Problem("bundle")
    for role, files in REQUIRED.items():
        for name in files:
            if not (root/role/name).stat().st_size:
                raise hw.Problem("bundle")


def pack(root, dest):
    """Ein einzelnes ZIP verhindert, dass macOS fremde Geräteprogramme signiert."""
    verify(root)
    with zipfile.ZipFile(dest,"w",zipfile.ZIP_DEFLATED) as z:
        for f in sorted(root.rglob("*")):
            if f.is_file():
                z.write(f,f.relative_to(root).as_posix())


def unpack(root):
    with zipfile.ZipFile(PACK) as z:
        z.extractall(root)
    verify(root)


def select(root,role,lang):
    """Die Elite-Variante entspricht der gewählten Setup-Sprache."""
    folder=root/role
    if role=="Elite":
        target=folder/"bin/remote_ui"
        shutil.copyfile(target.with_suffix("."+lang),target)
        for language in ("en","de"):
            target.with_suffix("."+language).unlink()
    return folder


def test_packages():
    """Beide Geräte und beide Sprachvarianten wie vor der SSH-Übertragung prüfen."""
    for lang in ("en","de"):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            unpack(root)
            for role, platform in (("Hub","v4-time64"),("Elite","v4")):
                work=root/("test-"+role)
                work.mkdir()
                deploy.stage(role,select(root,role,lang),work)
                deploy.check_bundle(role,work,platform)


def install(role,host,key,status,lang,save):
    """Nur den Inhalt des gebauten Installers in den geprüften SSH-Ablauf geben."""
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp)
        unpack(root)
        return deploy.install(role,host,key,status,select(root,role,lang),save)
