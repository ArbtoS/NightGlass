"""Lesender Gerätezugriff und geprüfte lokale Sicherungen für NightGlass Setup."""
import datetime as dt
import hashlib
import ipaddress
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time
import zipfile

BASE = "4.1.3"
VERSION = "0.31"
SERVICE = "_harmony-ng._tcp.local."
USB_REMOTE = "192.168.2.1"
TIMEOUT = 25  # Sekunden pro SSH-Aufruf
MAX_SIZE = 64 * 1024**2  # Bytes pro Konfigurationsdatei
SSH_HOME = Path.home() / ".ssh"
KEY = SSH_HOME / "harmony_owner_ed25519"
SSH = str(Path(os.environ["SystemRoot"]) / "System32/OpenSSH/ssh.exe") if os.name == "nt" else "/usr/bin/ssh"
PROBE = {
    "Hub": "cd /data/harmony && cat platform && echo && cat VERSION && echo && test -f bin/hub_rf",
    "Elite": "cd /data && cat platform && echo && grep 'Starting Harmony remote custom interface' /tmp/remote_ui.log | tail -1; grep '^slot=' /data/remote_settings.conf",
}
EXPORT = {
    "Hub": {"hub.json": "wget -qO- http://127.0.0.1:8089/export/bundle"},
    "Elite": {f: "cat /data/" + f for f in ("remote_settings.conf", "remote_rf_config.json")},
}


class Problem(Exception):
    """Fester Meldungsschlüssel statt möglicherweise vertraulicher Geräteausgaben."""


def address(value):
    """Nur einzelne IPv4-Adressen oder DNS-Namen als SSH-Ziel zulassen."""
    host = value.strip().lower().rstrip(".")
    if re.fullmatch(r"[0-9.]+", host):
        try:
            return str(ipaddress.IPv4Address(host))
        except ValueError:
            raise Problem("address") from None
    if len(host) > 253 or not all(re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", x) for x in host.split(".")):
        raise Problem("address")
    return host


def discover():
    """Nur lokale Ankündigungen und USB-Netz auswerten. Keine SSH-Anmeldung bei der Suche."""
    import ifaddr
    from zeroconf import Zeroconf, ServiceBrowser, IPVersion
    found = {"Hub": set(), "Elite": set()}
    for adapter in ifaddr.get_adapters():
        for ip in adapter.ips:
            if ip.is_IPv4 and ip.ip.startswith("192.168.2.") and ip.ip != USB_REMOTE:
                found["Elite"].add(USB_REMOTE)

    class Listener:
        def add_service(self, zc, kind, name):
            info = zc.get_service_info(kind, name, timeout=1000)
            if info and info.port == 8089:
                found["Hub"].update(info.parsed_addresses(IPVersion.V4Only))
        update_service = add_service

        def remove_service(self, *args):
            pass

    with Zeroconf(ip_version=IPVersion.V4Only) as zc:
        browser = ServiceBrowser(zc, SERVICE, Listener())
        time.sleep(3)
        browser.cancel()
    return {k: sorted(v) for k, v in found.items()}


def read(role, host, key, command):
    """Nur mit dem bereits vertrauten Hostschlüssel und lokalem Eigentümerschlüssel lesen."""
    host = address(host)
    known = SSH_HOME / ("harmony_ng_known_hosts" if role == "Hub" else "harmony_ng_known_hosts_remotes")
    if not Path(key).is_file() or not Path(SSH).is_file():
        raise Problem("key")
    args = [SSH, "-F", "none", "-T", "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=yes",
            "-o", "IdentitiesOnly=yes", "-o", "ConnectTimeout=6", "-o", "ClearAllForwardings=yes"]
    if known.is_file():
        args += ["-o", 'UserKnownHostsFile="' + known.as_posix() + '"']
    args += ["-i", str(key), "root@" + host, command]
    env = os.environ.copy()
    # Der Systemclient benötigt die Systembibliotheken statt der AppImage-Bibliotheken.
    env.pop("LD_LIBRARY_PATH", None)
    try:
        proc = subprocess.run(args, stdin=subprocess.DEVNULL, capture_output=True, timeout=TIMEOUT,
                              env=env, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    except (OSError, subprocess.TimeoutExpired):
        raise Problem("ssh") from None
    if proc.returncode or not 0 < len(proc.stdout) <= MAX_SIZE:
        raise Problem("ssh" if proc.returncode == 255 else "data")
    return proc.stdout


def probe(role, host, key):
    """Plattform, gemeldete Version und gegebenenfalls den eigenen Slot prüfen."""
    lines = read(role, host, key, PROBE[role]).decode("utf8", "replace").splitlines()
    lines = [x.strip() for x in lines if x.strip()]
    if role == "Hub" and lines == ["v4-time64", BASE]:
        return "v4-time64 · " + BASE
    if role == "Elite" and len(lines) == 3 and lines[0] == "v4" and re.fullmatch("slot=[1-6]", lines[2]):
        if "remote_ui v" + BASE + ")" in lines[1]:
            return "v4 · " + BASE + " · Slot " + lines[2][-1]
    raise Problem("version")


def validate(role, files):
    """Die Hub-Datei bleibt im originalen Importformat. Niemals Archivpfade entpacken."""
    if role not in EXPORT or set(files) != set(EXPORT[role]):
        raise Problem("data")
    if role == "Hub":
        bundle = json.loads(files["hub.json"])
        if not isinstance(bundle, dict) or bundle.get("version") != 1 or not {"devices", "activities", "settings", "mqtt"} <= bundle.keys():
            raise Problem("data")
    elif not isinstance(json.loads(files["remote_rf_config.json"]), (dict, list)) or not re.search(
            rb"(?m)^slot=[1-6]$", files["remote_settings.conf"]):
        raise Problem("data")


def hashes(files):
    return {name: hashlib.sha256(raw).hexdigest() for name, raw in files.items()}


def verify(path):
    """Integrität und Struktur prüfen. Keine Dateien aus fremden Archiven ausführen."""
    with zipfile.ZipFile(path) as archive:
        if len(archive.infolist()) > 3 or any(i.file_size > MAX_SIZE for i in archive.infolist()):
            raise Problem("data")
        meta = json.loads(archive.read("manifest.json"))
        role = meta["role"]
        if meta["base"] != BASE or len(archive.namelist()) != len(EXPORT[role]) + 1:
            raise Problem("data")
        files = {f: archive.read(f) for f in EXPORT[role]}
        validate(role, files)
        if hashes(files) != meta["sha256"]:
            raise Problem("data")
        return role


def backup(role, host, key, expected, folder):
    """Ziel erneut prüfen. Erst ein vollständig zurückgelesenes ZIP als Sicherung ausweisen."""
    if probe(role, host, key) != expected:
        raise Problem("changed")
    files = {name: read(role, host, key, command) for name, command in EXPORT[role].items()}
    validate(role, files)
    if role == "Elite" and not re.search(rb"(?m)^slot=" + expected[-1].encode() + rb"$", files["remote_settings.conf"]):
        raise Problem("changed")
    meta = dict(role=role, base=BASE, sha256=hashes(files))
    prefix = dt.datetime.now().strftime("NightGlass-" + role + "-%Y%m%d-%H%M%S-")
    with tempfile.NamedTemporaryFile(dir=folder, prefix=prefix, suffix=".zip", delete=False) as out:
        path = Path(out.name)
    try:
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
            for name, raw in files.items():
                archive.writestr(name, raw)
            archive.writestr("manifest.json", json.dumps(meta))
        verify(path)
        return path
    except Exception:
        path.unlink(missing_ok=True)
        raise
