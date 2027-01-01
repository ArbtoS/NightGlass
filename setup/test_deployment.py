"""Installation und Abbruch ohne Hardware oder echte SSH-Schreiboperationen testen."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import deployment as d


class Deploy(unittest.TestCase):
    def setUp(self):
        self.base=Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.status="v4 · 4.1.3 · Slot 2"

    def test_platform(self):
        (self.base/"bin").mkdir()
        (self.base/"VERSION").write_text("4.1.3")
        (self.base/"bin/platform").write_text("v4-time64")
        with self.assertRaisesRegex(d.hw.Problem,"platform"):
            d.check_bundle("Elite",self.base,self.status)
        (self.base/"bin/platform").write_text("v4")
        with self.assertRaisesRegex(d.hw.Problem,"bundle"):
            d.check_bundle("Elite",self.base,self.status)

    def test_options(self):
        for role,flag in (("Hub","--dry-run"),("Elite","--check")):
            args=(role,"unit.local","my key")
            self.assertEqual(d.arguments(*args,True),d.arguments(*args,False)+[flag])
            self.assertNotIn("--no-backup",d.arguments(*args,False))
            self.assertNotIn("--skip-kernel-check",d.arguments(*args,False))

    def test_sequence(self):
        for role in d.PROGRAM:
            for failure in ("check","backup","changed",None):
                with self.subTest(role=role,failure=failure):
                    self.sequence(role,failure)

    def sequence(self,role,failure):
        events=[]
        def record(step,ret=None):
            events.append(step)
            if step==failure:
                raise d.hw.Problem(step)
            return ret
        result=self.base/"saved.zip"
        def target(*args):
            record("changed" if events else "first")
        with patch.object(d,"stage"),patch.object(d,"check_bundle",return_value="hash"), \
             patch.object(d,"confirm_target",side_effect=target),patch.object(d.shutil,"which",return_value="ssh"), \
             patch.object(d,"invoke",side_effect=lambda *a:record("check" if a[4] else "install")), \
             patch.object(d.hw,"backup",side_effect=lambda *a:record("backup",result)), \
             patch.object(d.hw,"verify",return_value=role),patch.object(d.time,"sleep"), \
             patch.object(d.hw,"probe",return_value=self.status),patch.object(d.hw,"read",return_value=b"hash file\nhash proc"):
            args=(role,"unit.local","test",self.status,self.base,self.base)
            if failure:
                with self.assertRaises(d.hw.Problem):
                    d.install(*args)
                self.assertNotIn("install",events)
            else:
                self.assertEqual(d.install(*args),result)
                self.assertEqual(events,["first","check","backup","changed","install"])
