"""Zweisprachiger Setup-Assistent. Gerätezugriffe laufen außerhalb des Tk-Hauptthreads."""
import locale
import os
from pathlib import Path
import queue
import sys
import threading
import tkinter as tk
from tkinter import ttk, filedialog
import devices as hw
import deployment as deploy
from tkinter import messagebox

BG, PANEL, TEXT, MUTED, BLUE = "#09121e", "#122337", "#f4f8ff", "#b9cee2", "#6bdcff"
LANG = "de" if (locale.getlocale()[0] or "").lower().startswith("de") else "en"
ERRORS = {
    "bundle": ("Kein vollständiger NightGlass-Entwicklerstand 0.23 für dieses Gerät. Ordner prüfen.", "Not a complete NightGlass 0.23 developer build for this device. Check the folder."),
    "platform": ("Plattform oder Basis passt nicht. Kein Systemwechsel möglich.", "Platform or base mismatch. No system migration supported."),
    "tools": ("Harmony-NG-Werkzeuge nicht verifiziert.", "Harmony-NG tools could not be verified."),
    "preflight": ("Harmony-NG hat die Vorprüfung abgebrochen. Speicher und Verbindung prüfen.", "Harmony-NG preflight failed. Check free space and connection."),
    "deploy": ("Installation abgebrochen. Zustand prüfen und Verbindung beibehalten.", "Deployment stopped. Keep connected and check device state."),
    "restart": ("Neustart nicht bestätigt. Verbindung halten und Gerät prüfen.", "Restart not confirmed. Keep connected and check device."),
    "key": ("OpenSSH oder Schlüssel fehlt. Den eigenen Harmony-SSH-Schlüssel auswählen.", "OpenSSH or key missing. Select your Harmony SSH key."),
    "address": ("IPv4-Adresse oder Gerätenamen eingeben.", "Enter an IPv4 address or host name."),
    "version": ("Gerät, Version oder Slot passt nicht zu Harmony-NG " + hw.BASE + ".", "Unexpected device, version or slot for Harmony-NG " + hw.BASE + "."),
    "ssh": ("SSH nicht erreichbar. Adresse, Schlüssel und bekannten Host prüfen.", "SSH unavailable. Check address, key and trusted host."),
    "changed": ("Gerät geändert. Erneut prüfen.", "Device changed. Check again."),
    "data": ("Vorgang fehlgeschlagen. Daten, Speicherplatz und Zugriffsrechte prüfen.", "Operation failed. Check data, disk space and permissions."),
}


class Setup:
    def __init__(self, root):
        self.root = root
        root.title("NightGlass Setup · Beta " + hw.VERSION)
        root.configure(bg=BG)
        root.resizable(True, True)
        self.lang = LANG
        self.busy = False
        root.protocol('WM_DELETE_WINDOW',lambda: None if self.busy else root.destroy())
        self.events = queue.Queue()
        self.targets = {r: tk.StringVar() for r in hw.PROBE}
        self.key = tk.StringVar(value=str(hw.KEY))
        self.verified = {}
        self.options = {r: [] for r in self.targets}
        for role, var in self.targets.items():
            var.trace_add("write", lambda *_, r=role: self.invalidate(r))
        self.key.trace_add("write", lambda *_: self.invalidate())
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TButton", padding=(12, 8), background="#23415d", foreground=TEXT, borderwidth=0)
        style.map("TButton", background=[("active", "#315777")], foreground=[("disabled", "#889db0")])
        style.configure("Accent.TButton", background=BLUE, foreground=BG)
        style.map("Accent.TButton", background=[("active", "#99ecff")])
        self.draw()
        self.search()

    def t(self, de, en):
        return de if self.lang == "de" else en

    def draw(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        t = self.t
        self.controls, self.boxes, self.buttons, self.status = [], {}, {}, {}
        view = tk.Frame(self.root, bg=BG, padx=22, pady=16)
        view.pack(fill="both", expand=True)
        view.columnconfigure(0, weight=1)

        def label(parent, text, row, col=0, size=10, color=TEXT, span=1):
            w = tk.Label(parent, text=text, fg=color, bg=parent["bg"], anchor="w", justify="left",
                         font=("Segoe UI",size,"bold" if size>10 else "normal"), wraplength=680)
            w.grid(row=row, column=col, columnspan=span, sticky="w", pady=4)
            return w

        def button(parent, text, command, row, col, accent=False):
            b = ttk.Button(parent, text=text, command=command, style="Accent.TButton" if accent else "TButton")
            b.grid(row=row, column=col, padx=(8,0), pady=4, sticky="e")
            self.controls.append(b)
            return b

        label(view, "NightGlass", 0, size=20)
        button(view, t("English","Deutsch"), self.language, 0, 1)
        label(view, f"Beta {hw.VERSION}   /   Harmony-NG {hw.BASE}", 1, color=BLUE)
        label(view, t("1   Geräte auswählen","1   Select devices"), 2, size=12)
        button(view, t("Erneut suchen","Search again"), self.search, 2, 1)
        label(view, t("Adresse auswählen oder direkt eingeben. Die Geräte werden einzeln geprüft.",
                      "Select a suggestion or type an address. Each device is checked separately."), 3, color=MUTED, span=2)
        for i,role in enumerate(self.targets):
            row = tk.Frame(view, bg=PANEL, padx=12, pady=8)
            row.grid(row=4+i, column=0, columnspan=2, sticky="ew", pady=4)
            row.columnconfigure(1, weight=1)
            label(row, role+"    ", 0, size=11)
            box = ttk.Combobox(row, textvariable=self.targets[role], values=self.options[role], width=30)
            box.grid(row=0,column=1,sticky="ew",ipady=4)
            self.controls.append(box)
            self.boxes[role]=box
            button(row,t("Prüfen","Check"),lambda r=role:self.check(r),0,2,True)
            self.buttons[role]=button(row,t("Sichern","Back up"),lambda r=role:self.save(r),0,3)
            self.status[role]=label(row,"",1,color=BLUE,span=4)
        label(view,t("SSH-Schlüssel","SSH key"),6,color=MUTED)
        entry=ttk.Entry(view,textvariable=self.key)
        entry.grid(row=7,column=0,sticky="ew",ipady=4)
        self.controls.append(entry)
        button(view,t("Auswählen","Browse"),self.choose,7,1)
        label(view,t("2   Sicherung und Wiederherstellung","2   Backup and recovery"),8,size=12)
        label(view,t("Private ZIP-Datei je Gerät. Hub ohne Passwörter und Schlüssel, Elite nur Einstellungen und Zuordnung. Kein Firmware-Backup.",
                     "Private ZIP per device. Hub excludes passwords and keys. Elite includes settings and mapping only. No firmware backup."),9,color=MUTED,span=2)
        button(view,t("ZIP prüfen","Verify ZIP"),self.verify,10,1)
        label(view,t("3   NightGlass installieren","3   Install NightGlass"),11,size=12)
        label(view,t("Vollständiger Entwicklerstand erforderlich. Vor der Installation wird automatisch gesichert.",
                     "Requires a complete developer build. A backup is created before deployment."),12,color=MUTED,span=2)
        actions=tk.Frame(view,bg=BG)
        actions.grid(row=13,column=0,columnspan=2,sticky="w")
        self.installers={}
        for i,r in enumerate(self.targets):
            self.installers[r]=button(actions,t(r+" installieren","Install on "+r),lambda role=r:self.install(role),0,i,True)
        self.feedback=label(view,"",14,color=BLUE,span=2)
        self.feedback.configure(height=3)
        self.refresh()

    def language(self):
        self.lang=self.t("en","de")
        self.draw()

    def invalidate(self,role=None):
        # Auch eine Änderung des Schlüssels hebt die vorherige Geräteprüfung auf.
        for r in ([role] if role else self.targets):
            self.verified.pop(r,None)
        self.feedback.config(text="")
        self.refresh()

    def refresh(self):
        for w in self.controls:
            w.configure(state="disabled" if self.busy else "normal")
        for r in self.targets:
            self.status[r].config(text=self.verified.get(r,self.t("Ausstehend","Not checked")))
            if r not in self.verified:
                self.buttons[r].configure(state="disabled")
                self.installers[r].configure(state="disabled")

    def run(self,fn,done):
        """Während SSH und Dateizugriff bleiben Auswahl und Schlüssel unverändert."""
        self.busy=True
        self.refresh()
        self.feedback.config(text=self.t("Bitte warten …","Please wait …"))
        def work():
            try:
                self.events.put((True,fn()))
            except hw.Problem as exc:
                self.events.put((False,str(exc)))
            except Exception:
                self.events.put((False,"data"))
        def poll():
            try:
                ok,value=self.events.get_nowait()
            except queue.Empty:
                self.root.after(70,poll)
                return
            self.busy=False
            msg=done(value) if ok else self.t(*ERRORS.get(value,ERRORS["data"]))
            self.feedback.config(text=msg)
            self.refresh()
        threading.Thread(target=work,daemon=True).start()
        poll()

    def search(self):
        def found(options):
            self.options=options
            for r,values in options.items():
                self.boxes[r].configure(values=values)
                if not self.targets[r].get() and len(values)==1:
                    self.targets[r].set(values[0])
            return self.t("Suche beendet. Fehlende Adressen manuell eingeben.","Search complete. Enter missing addresses manually.")
        self.run(hw.discover,found)

    def choose(self):
        name=filedialog.askopenfilename()
        if name:
            self.key.set(name)

    def check(self,r):
        self.invalidate(r)
        args=r,self.targets[r].get(),self.key.get()
        def checked(info):
            self.verified[r]=info
            return r+self.t(" geprüft. Jetzt sichern."," checked. Ready to back up.")
        self.run(lambda:hw.probe(*args),checked)

    def save(self,r):
        folder=filedialog.askdirectory(mustexist=True)
        if folder:
            args=r,self.targets[r].get(),self.key.get(),self.verified.pop(r),folder
            self.run(lambda:hw.backup(*args),lambda p:self.t("ZIP gespeichert und geprüft · ","ZIP saved and verified · ")+p.name)

    def install(self,r):
        """Erst nach Prüfung und sichtbarer Bestätigung des konkreten Geräts starten."""
        folder=filedialog.askdirectory(mustexist=True,title=self.t("NightGlass-Entwicklerpaket · ","NightGlass developer bundle · ")+r)
        if not folder:
            return
        save=filedialog.askdirectory(mustexist=True,title=self.t("Privaten Sicherungsordner auswählen","Choose private backup folder"))
        if not save:
            return
        host=self.targets[r].get()
        info=self.verified[r]
        details=f"{r} · {host}\n{info}\n{folder}\n\n"
        warning=self.t("Nur eigene oder vertrauenswürdige vollständige Pakete verwenden. Harmony-NG aktualisiert auch Dienste und Startdateien. Ein Neustart ist möglich. Aktivitäten und Updates beenden. Stromversorgung und Verbindung halten. Jetzt sichern und installieren?",
                       "Use only complete builds you own or trust. Harmony-NG also updates services and startup files. A restart is possible. End activities and updates. Keep power and connection available. Back up and install now?")
        if not messagebox.askyesno("NightGlass",details+warning,default="no",icon="warning"):
            return
        args=r,host,self.key.get(),self.verified.pop(r),Path(folder),Path(save)
        self.run(lambda:deploy.install(*args),lambda p:r+self.t(" · Programm geprüft. Sicherung: "," · Program verified. Backup: ")+p.name)
        self.feedback.config(text=self.t("Vorprüfung, Sicherung und Installation laufen. Verbindung halten.","Checking, backing up and installing. Keep connected."))

    def verify(self):
        name=filedialog.askopenfilename(filetypes=[("ZIP","*.zip")])
        if name:
            self.run(lambda:hw.verify(name),lambda r:r+self.t(" · ZIP geprüft. "," · ZIP verified. ")+(
                self.t("hub.json entpacken und am ursprünglichen Hub unter Einstellungen → Sicherung → Wiederherstellen auswählen.",
                       "Extract hub.json and select it on the original hub under Settings → Backup → Restore.") if r=="Hub" else
                self.t("An der Elite die Zuordnung vom Hub erneut senden. Das ZIP dient als Referenz.",
                       "Resend the mapping from the hub to the Elite. The ZIP is for reference.")))


if __name__=="__main__":
    root=tk.Tk()
    if "--smoke" in sys.argv:
        root.withdraw()
        deploy.test_tools()
        Setup.search=lambda self:None
        app=Setup(root)
        for _ in range(2):
            app.language()
            root.update_idletasks()
            if root.winfo_reqwidth()>1100 or root.winfo_reqheight()>900:
                raise RuntimeError("layout")
        root.destroy()
    else:
        Setup(root)
        root.mainloop()
