"""Baut die Referenz isoliert je Sprache, verifiziert sie und packt das Design."""
from pathlib import Path
import argparse, hashlib, json, shutil, subprocess, sys, tarfile, tempfile
from importlib.metadata import version

ROOT = Path(__file__).resolve().parent
SOURCES = ("build.py", "nachtglas.inc", "raster.inc", "atomics.c", "source.sha256")
# Ausschließlich Anzeigetexte übersetzen. Namen in strcmp bleiben Funkbefehle.
LABELS = {"Stufe 1":"Level 1", "Stufe 2":"Level 2", "Licht":"Light", "Start / Weiter":"Start / Resume",
          "Küche":"Kitchen", "Warmweiß":"Warm white", "Neutralweiß":"Neutral white",
          "Kaltweiß":"Cool white", "Bestätigen?":"Confirm?"}

def translate(name, text):
    """Erzeugt englische Beschriftungen in der temporären Arbeitskopie."""
    if name == "raster.inc":
        for de, en in LABELS.items():
            text = text.replace('label="'+de+'"', 'label="'+en+'"')
        text = text.replace('?"Balkon":', '?"Balcony":')
    return text.replace('"Räume"', '"Rooms"')

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("language", choices=["de","en"])
    parser.add_argument("--custom", action="store_true", help="Separate output for edited profiles")
    args = parser.parse_args()
    if not __debug__ or version("ziglang") != "0.14.1":
        sys.exit("Use ziglang 0.14.1 and Python without -O")
    if len((ROOT/"source.sha256").read_text().strip()) != 64:
        sys.exit("Missing source digest")
    dest = ROOT/"out"/("custom" if args.custom else "reference")/args.language
    dest.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest) as tmp:
        work = Path(tmp)
        for name in SOURCES:
            text = (ROOT/name).read_text("utf8")
            if args.language == "en":
                text = translate(name, text)
            (work/name).write_text(text, encoding="utf8", newline="\n")
        subprocess.run([sys.executable,"-B","-X","utf8","build.py"], cwd=work, check=True)
        digest = hashlib.sha256((work/"remote_ui").read_bytes()).hexdigest()
        if not args.custom:
            expected = ROOT/("remote_ui.sha256" if args.language == "de" else "remote_ui.en.sha256")
            if expected.read_text().split()[0] != digest:
                sys.exit("Reference mismatch: "+digest)
        with tarfile.open(work/"nachtglas.tar.gz","w:gz") as archive:
            for filename in ("manifest.json","theme.json"):
                src = ROOT/"theme"/filename
                json.loads(src.read_text("utf8"))
                archive.add(src, arcname=filename)
        for name in ("remote_ui","Nachtglas.patch","nachtglas.tar.gz"):
            shutil.copyfile(work/name,dest/name)
        (dest/"remote_ui.sha256").write_text(digest+"  remote_ui\n",encoding="ascii")
    print(dest)

if __name__ == "__main__":
    main()
