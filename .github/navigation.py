"""Prüft Sprachwahl und relative Links in den englischen und deutschen Projektseiten."""
from pathlib import Path
import re
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]


def verify():
    """Nur die Umschaltung darf eine anderssprachige Markdown-Seite öffnen."""
    for directory in (ROOT,ROOT/"icons",ROOT/"setup"):
        for p in directory.glob("*.md"):
            if p.name=="LICENSE.md":
                continue
            s=p.read_text("utf8")
            stem=p.name.split(".")[0]
            prefix=f"[English]({stem}.md) · [Deutsch]({stem}.de.md)"
            if p==ROOT/"README.md":
                # Sprachwechsel auf der Startseite ohne GitHubs Dateiansicht.
                switch="[English](#english) · [Deutsch](#deutsch)"
                first,second=s.split('<a name="deutsch"></a>\n\n'+switch+'\n')
                if second != (ROOT/"README.de.md").read_text("utf8").split("\n",1)[1]:
                    raise ValueError("German overview is out of sync")
                prefix='<a name="english"></a>\n\n'+switch
                s=first
            if not s.startswith(prefix):
                raise ValueError(f"{p.name}: {prefix}")
            for link in re.findall(r"\]\(([^)]+)\)",s):
                if link.startswith(("https://","http://")):
                    continue
                target=unquote(link.split("#")[0])
                if not target:
                    continue
                q=(directory/target).resolve()
                if not q.is_relative_to(ROOT) or not q.is_file():
                    raise ValueError((p,target))
                if q.suffix==".md" and q.name!="LICENSE.md" and link in re.findall(r"\]\(([^)]+)\)",s[len(prefix):]):
                    if q.name.endswith(".de.md")!=p.name.endswith(".de.md"):
                        raise ValueError((p,target))
    for name in ("INSTALL.md","INSTALL.de.md"):
        if re.search(r"\b\d+\.\d+\.\d+\b", (ROOT/name).read_text("utf8").replace("192.168.2.1","")):
            raise ValueError(name+" must explain matching instead of pinning one release")


if __name__=="__main__":
    verify()
