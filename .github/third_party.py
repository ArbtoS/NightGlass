"""Fremdquellen und Lizenztexte unverändert zum passenden Release bündeln."""
import hashlib
import io
import json
from pathlib import Path
import re
import tarfile
import urllib.request
import zipfile

RAW = "https://raw.githubusercontent.com/"
SOURCES = {
    "uClibc-ng-1.0.24.tar.gz": ("https://codeload.github.com/wbx-github/uclibc-ng/tar.gz/refs/tags/v1.0.24", "4a7b19bbe149d5342c46ccd65df1376627ab610722429338d0d7cecbe93575a8"),
    "type2-runtime.tar.gz": ("https://codeload.github.com/AppImage/type2-runtime/tar.gz/fedfad51acc2860b2916a1eef32ba4a500ff31ef", "e27ea3c837e9c660e1a9a2993b673ae93bbb53077330efba8654031e302d4e8e"),
    "BTstack.txt": (RAW+"bluekitchen/btstack/9edb5d82ea6ec4466a393415d65030929330acdf/LICENSE","10aa5f952979a9fa2f58bf63c1390c9795b41f8eca405ab975ab926e4d14fc5a"),
    "CPython.txt": (RAW+"python/cpython/v3.14.0/LICENSE","b0e25a78cffb43f4d92de8b61ccfa1f1f98ecbc22330b54b5251e7b6ba010231"),
    "Tcl.txt": (RAW+"tcltk/tcl/core-8-6-16/license.terms","c0a69a2bfd757361ec7e6143973b103c90409316b49e9c88db26ad6388e79f16"),
    "Tk.txt": (RAW+"tcltk/tk/core-8-6-16/license.terms","2cde822b93ca16ae535c954b7dfe658b4ad10df2a193628d1b358f1765e8b198"),
    "OpenSSL.txt": (RAW+"openssl/openssl/openssl-3.0.0/LICENSE.txt","7d5450cb2d142651b8afa315b5f238efc805dad827d91ba367d8516bc9d49e7a"),
    "DejaVu.txt": (RAW+"dejavu-fonts/dejavu-fonts/version_2_37/LICENSE","7a083b136e64d064794c3419751e5c7dd10d2f64c108fe5ba161eae5e5958a93"),
}
PYPI = {
    "zeroconf": "2fca3578ef75cbb4d623b35679849b7dfbb2ed956910153039354d297e1910b9",
    "ifaddr": "cc0cbfcaabf765d44595825fb96a99bb12c79716b73b44330ea38ee2b0c4aed4",
    "pyinstaller": "05eb2f5615503e72939a7224d68b4aff572c6b0438ee4a17d0a4b481f399362d",
}


def fetch(url, digest):
    """Nur bekannte Quelldateien mit exakt passender Prüfsumme übernehmen."""
    with urllib.request.urlopen(url,timeout=90) as response:
        data=response.read()
    if hashlib.sha256(data).hexdigest()!=digest:
        raise ValueError(url)
    return data


def package(folder, mod, base):
    """Deterministisches Archiv erstellen. Keine Fremdskripte ausführen."""
    url=f"https://codeload.github.com/Harmony-NG/harmony-ng/tar.gz/refs/tags/v{base}"
    upstream=fetch(url,Path("source.sha256").read_text().strip())
    files={}
    with tarfile.open(fileobj=io.BytesIO(upstream)) as tar:
        for item in tar:
            name=item.name.partition("/")[2]
            if not item.isfile() or ".." in name.split("/") or name.startswith("/"):
                continue
            if (name=="build/build_busybox.sh" or re.fullmatch(r"build/vendor/busybox-[0-9.]+\.tar.bz2",name)
                    or re.search(r"(?i)(^|/)(license|icons-license|copying)(\.txt|\.md)?$",name)):
                files["Harmony-NG/"+name]=tar.extractfile(item).read()
    bb="Harmony-NG/build/vendor/busybox-1.36.1.tar.bz2"
    if hashlib.sha256(files[bb]).hexdigest()!="b8cc24c9574d809e7279c3be349795c5d5ceb6fdf19ca709f80cde50e47de314":
        raise ValueError("Check BusyBox sources")
    with tarfile.open(fileobj=io.BytesIO(files[bb])) as tar:
        files["BusyBox-COPYING.txt"]=tar.extractfile("busybox-1.36.1/LICENSE").read()
    files["Harmony-NG/build/build_busybox.sh"]
    for name,args in SOURCES.items():
        files[name]=fetch(*args)
    pins=Path("setup/requirements.txt").read_text()
    for name,digest in PYPI.items():
        version=re.search("^"+name+r"==([0-9.]+)$",pins,re.M)[1]
        with urllib.request.urlopen(f"https://pypi.org/pypi/{name}/{version}/json",timeout=30) as resp:
            link=next(a["url"] for a in json.load(resp)["urls"] if a["packagetype"]=="sdist")
        files[f"{name}-{version}.tar.gz"]=fetch(link,digest)
    files["devices.sh"]=Path(".github/devices.sh").read_bytes()
    files["README.txt"]=f"""NightGlass {mod} / Harmony-NG {base}
Third-party components retain their own licenses. Sources include license texts.
For the Elite helpers, use the ARM toolchain in devices.sh with the sources from
{url}
Run TOOLCHAIN_VER=2017.05 build/build_busybox.sh arm from the extracted tree.
To relink, replace the toolchain's uClibc-ng static library with your compatible
build, clean the output and repeat the ARM commands from devices.sh.
For Python dependencies, unpack the source archives and use setup/requirements.txt.

Fremdkomponenten behalten ihre Lizenzen. Die Quellarchive enthalten Lizenztexte.
Für die Elite die oben verlinkten Quellen entpacken und die ARM-Toolchain aus
devices.sh verwenden. Im Quellordner den obigen BusyBox-Befehl ausführen.
Zum erneuten Linken die statische uClibc-ng-Bibliothek der Toolchain durch
eine kompatible eigene Version ersetzen und die ARM-Schritte aus devices.sh
in einem sauberen Arbeitsordner wiederholen. Für Python die Quellarchive
entpacken und setup/requirements.txt verwenden.
""".encode()
    path=folder/f"NightGlass-ThirdParty-{mod}-HNG-{base}.zip"
    with zipfile.ZipFile(path,"w") as archive:
        for name,data in sorted(files.items()):
            archive.writestr(zipfile.ZipInfo(name),data)
    return path
