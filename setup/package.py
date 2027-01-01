"""Bündelt die geprüften Originalwerkzeuge, ohne Nutzerdaten oder Geräteabbilder."""
from pathlib import Path
import hashlib
import platform
import os
import shutil
import subprocess as sp
import sys
import urllib.request
import tempfile

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
OUT=ROOT/'out/setup/package'
NAME='NightGlass-Setup'
RUNTIME='https://github.com/AppImage/type2-runtime/releases/download/continuous/runtime-x86_64'
DIGEST='617aa77314d57c8b8e4fae9c3f0b35af7b30d5529cb69e98f64f92510ed98a46'


if platform.machine().lower() in ("arm64","aarch64"):
    RUNTIME=RUNTIME.replace("x86_64","aarch64")
    DIGEST="9a72a744d221576c9347ec074243acc5c3c7568896b12714e0e82e9f0bf47900"


def run(*cmd):
    sp.run(cmd,check=True,cwd=HERE)


def linux(binary,work):
    """Den geprüften AppImage-Startcode vor das SquashFS setzen."""
    runtime=urllib.request.urlopen(RUNTIME,timeout=60).read()
    if hashlib.sha256(runtime).hexdigest()!=DIGEST:
        raise ValueError("AppImage runtime checksum")
    app=work/'AppDir'
    app.mkdir()
    shutil.copy2(binary,app/'AppRun')
    (app/'nightglass.desktop').write_text('[Desktop Entry]\\nType=Application\\nName=NightGlass\\nExec=AppRun\\nIcon=nightglass\\nCategories=Utility;\\n'.replace('\\n','\n'))
    (app/'nightglass.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128"><rect width="128" height="128" rx="28" fill="#09121e"/><path d="M32 98V30L96 98V30" fill="none" stroke="#6bdcff" stroke-width="14"/></svg>')
    fs=work/'setup.squashfs'
    run('mksquashfs',app,fs,'-noappend','-all-root','-no-progress')
    dest=OUT/(NAME+'.AppImage')
    dest.write_bytes(runtime+fs.read_bytes())
    dest.chmod(0o755)
    run(dest,'--appimage-extract-and-run','--smoke')
    return dest


def main():
    run(sys.executable,'-B','-m','unittest','test_setup','test_deployment')
    OUT.mkdir(exist_ok=True,parents=True)
    if any(OUT.iterdir()):
        raise FileExistsError('Use a clean output directory')
    with tempfile.TemporaryDirectory() as tmp:
        work=Path(tmp)
        reference=work/'reference'
        import deployment
        import payload
        deployment.prepare_tools(reference)
        payload.pack(ROOT/"out/devices",reference/"devices.zip")
        for f in ('theme.json','manifest.json'):
            shutil.copyfile(ROOT/'theme'/f,reference/f)
        script=(ROOT/'nightglass.js').read_text('utf8').replace('@HARMONY_BASE@','4.1.3')
        (reference/'nightglass.js').write_bytes(script.encode())
        run(sys.executable,'-m','PyInstaller','--add-data',str(reference)+':reference',
            '--hidden-import','concurrent.futures.thread','--hidden-import','signal',
            '--hidden-import','getpass','--hidden-import','secrets','--hidden-import','shlex',
            '--hidden-import','hmac','--hidden-import','stat','--hidden-import','tarfile',
            '--hidden-import','argparse','--hidden-import','glob','--hidden-import','base64','--noconfirm','--clean',('--onedir' if sys.platform=='darwin' else '--onefile'),'--windowed',
            '--name',NAME,'--distpath',work/'dist','--workpath',work/'build','--specpath',work,
            '--collect-all','zeroconf',HERE/'main.py')
        if os.name=='nt':
            dest=OUT/(NAME+'.exe')
            shutil.copy2(work/'dist'/dest.name,dest)
            run(dest,'--smoke')
        elif sys.platform=='darwin':
            app=work/"dist"/(NAME+".app")
            run(app/"Contents/MacOS"/NAME,"--smoke")
            dest=OUT/(NAME+".dmg")
            run("hdiutil","create","-volname","NightGlass","-srcfolder",app,"-format","UDZO",dest)
            run("hdiutil","verify",dest)
        else:
            dest=linux(work/'dist'/NAME,work)
    shutil.copyfile(ROOT/'out/devices/Hub/LICENSE',OUT/'Harmony-NG-LICENSE.txt')
    for f in ('INSTALL.md','INSTALL.de.md','LICENSE.md'):
        shutil.copy2(ROOT/f,OUT/f)
    (OUT/'SHA256SUMS').write_text(hashlib.sha256(dest.read_bytes()).hexdigest()+'  '+dest.name+'\n')


if __name__=='__main__':
    main()
