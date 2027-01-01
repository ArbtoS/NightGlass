"""Simulierte Geräte, Zielwechsel und beschädigte Sicherungen ohne Hardware testen."""
import tempfile
import unittest
from unittest.mock import patch
import zipfile
import devices as hw
import main

DATA={hw.PROBE["Hub"]:b"v4-time64\n4.1.3", hw.PROBE["Elite"]:b"v4\nremote_ui v4.1.3)\nslot=3",
      hw.EXPORT["Hub"]["hub.json"]:b'{"version":1,"settings":{},"mqtt":{},"devices":[],"activities":[]}',
      hw.EXPORT["Elite"]["remote_rf_config.json"]:b"{}",hw.EXPORT["Elite"]["remote_settings.conf"]:b"slot=3\n"}


class Tests(unittest.TestCase):
    def setUp(self):
        self.folder=self.enterContext(tempfile.TemporaryDirectory())
        self.enterContext(patch.object(hw,"read",side_effect=lambda r,h,k,c:DATA[c]))

    def test_roundtrip(self):
        for role in hw.PROBE:
            args=(role,"unit.local","test")
            path=hw.backup(*args,hw.probe(*args),self.folder)
            self.assertEqual(hw.verify(path),role)
            with zipfile.ZipFile(path,"a") as z:
                z.writestr("../foreign","bad")
            with self.assertRaises(hw.Problem):
                hw.verify(path)

    def test_wrong_device(self):
        with self.assertRaises(hw.Problem):
            hw.backup("Elite","unit.local","key","v4 · 4.1.3 · Slot 1",self.folder)
        with patch.dict(DATA,{hw.PROBE["Hub"]:b"v4-time64\n4.1.4"}),self.assertRaises(hw.Problem):
            hw.probe("Hub","unit.local","test")

    def test_address(self):
        for v in ("-oProxyCommand=x","user@invalid","x / y","999.1.1.1",""):
            with self.assertRaises(hw.Problem):
                hw.address(v)
        self.assertEqual(hw.address(" Test.local "),"test.local")

    def test_manual(self):
        root=main.tk.Tk()
        root.withdraw()
        self.addCleanup(root.destroy)
        with patch.object(main.Setup,"search"):
            app=main.Setup(root)
        app.targets["Hub"].set("first.local")
        app.verified.update(Hub="ok",Elite="ok")
        app.targets["Hub"].set("second.local")
        self.assertNotIn("Hub",app.verified)
        self.assertIn("Elite",app.verified)
        with patch.object(app,"run",side_effect=lambda fn,done:done({"Hub":["found.local"],"Elite":["usb.local"]})):
            app.search()
        app.language()
        self.assertEqual(app.targets["Hub"].get(),"second.local")
        self.assertEqual(app.targets["Elite"].get(),"usb.local")
        app.key.set("other")
        self.assertFalse(app.verified)
