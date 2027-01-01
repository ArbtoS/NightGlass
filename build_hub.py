"""Baut auf Linux den Funkdienst für Harmony-NG v4.1.3 und die Webdateien.
Aufruf mit dem Bootlin-Compiler und der gesicherten index.html.gz des Hubs.
"""
from pathlib import Path
import tempfile, hashlib, subprocess, sys, tarfile, gzip, urllib.request, re
ROOT=Path(__file__).resolve().parent
DEST=ROOT/'out/hub'
URL='https://codeload.github.com/Harmony-NG/harmony-ng/tar.gz/refs/tags/v4.1.3'
STOCK="ab66ee99cfc7f4d42efad7908aaace0784ee4e2ed21d1ff20f8ed755a0f77d88"
WEB="aaa2acf4823f0432c0b5c56f0ab40f092978f7277f45ac7c47c16c8a2e62b069"
def web_script():
    """Die angezeigte Basis folgt dem geprüften Quelltag, auch nach einem späteren Hub-Update."""
    tag=URL.rsplit('/v',1)[-1]
    script=(ROOT/'nightglass.js').read_text('utf8')
    if not re.fullmatch(r'[0-9]+[.][0-9]+[.][0-9]+',tag) or script.count('@HARMONY_BASE@')!=1:
        sys.exit("Invalid Harmony-NG base")
    return script.replace('@HARMONY_BASE@',tag).encode('utf8')

def verify(file,expected):
    """Stoppt bei unbekannter Basis vor der Erstellung eines Installationspakets."""
    if hashlib.sha256(file.read_bytes()).hexdigest()!=expected:
        sys.exit("Unexpected base: "+file.name)
def main(cc,web):
    verify(web,WEB)
    DEST.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        base=Path(tmp)
        archive=base/'source.tgz'
        urllib.request.urlretrieve(URL,archive)
        verify(archive,(ROOT/'source.sha256').read_text().strip())
        with tarfile.open(archive) as t:
            for m in t:
                if not m.isfile():continue
                name=m.name.split('/',1)[-1]
                if not (name.startswith('payload/source/') or name=='build/compile_all.sh'):continue
                f=base/name
                if base not in f.resolve().parents:sys.exit('Invalid archive')
                f.parent.mkdir(parents=True,exist_ok=True)
                f.write_bytes(t.extractfile(m).read())
        script=(base/'build/compile_all.sh').read_text()
        files=re.search('RF_SRCS="([^"]+)"',script).group(1).split()
        flags='-Wall -Os -flto -s -DNDEBUG -ffunction-sections -fdata-sections -Wl,--gc-sections -no-pie -Wl,-z,max-page-size=4096 -Ipayload/source'.split()
        cmd=[cc,*flags,'-o','hub_rf',*files,'payload/source/cJSON.c','payload/source/uclibc_static_locks.c','-lpthread','-lm']
        # Erst den unveränderten Quellstand mit der installierten Datei vergleichen.
        subprocess.run(cmd,cwd=base,check=True)
        verify(base/'hub_rf',STOCK)
        subprocess.run([sys.executable,ROOT/'hub_patch.py',base/'payload/source'],check=True)
        subprocess.run(cmd,cwd=base,check=True)
        verify(base/'hub_rf','efa623799d40a19e49b86b24a9d95a53565b0b4d74dbae18caa9cff23995584c')
        (DEST/'hub_rf').write_bytes((base/'hub_rf').read_bytes())
    html=gzip.decompress(web.read_bytes())
    if html.count(b'</body>')!=1:sys.exit("Unexpected HTML")
    html=html.replace(b'</body>',b'<script src="./assets/nightglas-023.js?v=nightglass"></script></body>')
    (DEST/'index.html.gz').write_bytes(gzip.compress(html,mtime=0))
    (DEST/'nightglas-023.js.gz').write_bytes(gzip.compress(web_script(),mtime=0))
if __name__=='__main__':
    main(str(Path(sys.argv[1]).absolute()),Path(sys.argv[2]))
