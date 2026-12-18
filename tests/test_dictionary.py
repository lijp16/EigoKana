"""Regression tests for word generation and the actual Windows launchers."""

import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from tools import build


class WordTests(unittest.TestCase):
    def test_checked_in_artifact(self):
        data, count = build.build_dictionary()
        self.assertEqual(data, build.OUTPUT.read_bytes())
        actual = {}
        pairs = set()
        for row in data.decode("utf-8").splitlines():
            reading, candidate, pos, aliases = row.split("\t")
            self.assertIn(pos, {"名詞", "品詞なし", "短縮よみ"})
            self.assertNotIn((reading, candidate), pairs)
            pairs.add((reading, candidate))
            for word in aliases.split(","):
                actual.setdefault(word, []).append((reading, candidate))
        self.assertEqual(len(actual), count)
        self.assertGreater(count, 11000)
        self.assertEqual(actual["icecream"], [("いせcれあm", "アイスクリーム")])
        self.assertEqual(actual["switch"], [("すぃっch", "スイッチ"), ("すぃtch", "スイッチ")])
        self.assertEqual(actual["coffee"], [("こっふぇえ", "コーヒー")])
        self.assertEqual(actual["computer"], [("こmぷてr", "コンピューター")])
        self.assertTrue({"to", "wo"}.isdisjoint(actual))
        self.assertEqual(actual["note"], [("のて", "ノート")])
        self.assertEqual(actual["site"], [("して", "サイト")])
        self.assertEqual(actual["mouse"], [("もうせ", "マウス")])
        self.assertEqual(actual["app"], [("あっp", "アプリ")])
        self.assertEqual(actual["puzzle"], [("ぷっ→え", "パズル")])
        self.assertEqual(actual["licence"], actual["license"])
        self.assertIn(("ちめ", "チャイム"), actual["chime"])
        self.assertIn(("ちめ", "タイム"), actual["time"])
        self.assertIn("のて\tノート\t品詞なし\tnote\r\n".encode(), data)
        self.assertIn("ねw\tニュー\t短縮よみ\tnew\r\n".encode(), data)

    def test_shared_readings_and_manual_overrides(self):
        source = "license\tライセンス\treviewed\nchime\tチャイム\nnote\tノート\n"
        extra = "licence\tライセンス\ntime\tタイム\nnote\tノーツ\n"
        data, count = build.compile_words(source, extra)
        self.assertEqual(count, 5)
        self.assertEqual(data.decode().splitlines(), [
            "ちめ\tチャイム\t品詞なし\tchime",
            "ぃせんせ\tライセンス\t名詞\tlicence,license",
            "のて\tノート\t品詞なし\tnote",
            "ちめ\tタイム\t品詞なし\ttime",
        ])
        for bad in ("note\tノーツ", "bad word\tテスト", "bad\tあ", "a\tエー",
                    "puzzle\tパズル\tinvalid", "licence\tライセンス\tshortcut"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                build.compile_words(source + bad)

    def test_romaji(self):
        for word, expected in [
            ("suicchi", "すいっち"), ("aisukuri-mu", "あいすくりーむ"),
            ("wo", "を"), ("tabetai", "たべたい"), ("nn", "ん"),
            ("tch", "っch"), ("station", "sたちおん"), ("design", "でしgん"),
            ("filter", "ふぃltえr"), ("company", "こmぱny"), ("nylon", "nyぉん"),
            ("google", "google"), ("chrome", "chrome"), ("android", "android"),
            ("chromebook", "chromeぼおk"), ("androidauto", "androidあうと"),
            ("tshirt", "tsひrt"), ("walking", "わlkいんg"),
        ]:
            with self.subTest(word=word):
                self.assertEqual(build.reading(word), expected)


def varint(number):
    result = bytearray()
    while number >= 128:
        result.append((number & 127) | 128)
        number >>= 7
    result.append(number)
    return bytes(result)


def field(tag, value):
    return varint(tag) + varint(len(value)) + value


def personal(name, number=1):
    # Handwritten protobuf fixture with a non-default POS, comment and opaque fields.
    entry = field(10, "わたし".encode()) + field(18, "私".encode())
    entry += field(34, "メモ".encode()) + b"\x28\x04" + field(98, b"ja")
    body = b"\x08" + varint(number) + field(26, name.encode()) + field(34, entry)
    return field(18, body + field(450, b"kept"))


@unittest.skipUnless(os.name == "nt", "Windows launcher tests")
class InstallerTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.profile = self.root / "試用 profile"
        self.profile.mkdir()
        self.db = self.profile / "user_dictionary.db"
        self.package = self.root / "Eigo Kana 词典 (test)"
        self.package.mkdir()
        for file in ("Install.cmd", "Uninstall.cmd", "EigoKana.txt"):
            shutil.copy2(build.ROOT / file, self.package / file)
        shutil.copytree(build.ROOT / "windows", self.package / "windows")
        self.words = self.package / "EigoKana.txt"

    def run_cmd(self, action, *options, fails=False):
        args = [str(self.package / (action + ".cmd")), "-TestProfile", str(self.profile), *options]
        proc = subprocess.run(args, cwd=self.root, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, timeout=30)
        self.assertEqual(proc.returncode != 0, fails, proc.stdout)
        self.assertFalse(list(self.profile.glob("*.tmp")))
        return proc.stdout

    def test_preview_install_update_uninstall(self):
        original = b"\x08\x01" + personal("日常") + field(122, b"unknown")
        self.db.write_bytes(original)
        self.run_cmd("Install", "-Preview")
        self.assertEqual(self.db.read_bytes(), original)
        self.run_cmd("Install")
        installed = self.db.read_bytes()
        self.assertTrue(installed.startswith(original))
        self.assertIn("いせcれあm".encode(), installed)
        self.assertIn("スイッチ".encode(), installed)
        self.assertIn(field(10, "のて".encode()) + field(18, "ノート".encode())
                      + field(34, b"note") + b"\x28\x00", installed)
        self.assertIn(field(34, b"new") + b"\x28\x02", installed)
        self.assertIn(field(34, b"licence,license"), installed)
        self.assertFalse((self.profile / "user_dictionary.db.lock").exists())
        self.run_cmd("Install")
        self.assertEqual(self.db.read_bytes(), installed)
        self.assertEqual(len(list(self.profile.rglob("before-*.db"))), 1)
        added = personal("新しい辞書", 2)
        self.db.write_bytes(installed + added)
        self.words.write_bytes("いせcれあm\tアイスクリーム\t名詞\ticecream\r\n".encode())
        self.run_cmd("Install")
        updated = self.db.read_bytes()
        self.assertNotIn("スイッチ".encode(), updated)
        self.assertIn("アイスクリーム".encode(), updated)
        self.assertEqual(updated.count(b"EigoKana"), 1)
        self.words.unlink()
        self.run_cmd("Uninstall")
        self.assertEqual(self.db.read_bytes(), original + added)
        self.run_cmd("Uninstall")
        saved = [f.read_bytes() for f in self.profile.rglob("before-*.db")]
        self.assertCountEqual(saved, [original, installed + added, updated])

    def test_clean_profile_and_protected_edits(self):
        self.run_cmd("Uninstall")
        self.assertFalse(self.db.exists())
        self.run_cmd("Install")
        original = self.db.read_bytes()
        self.assertLess(original.index("ユーザー辞書 1".encode()), original.index(b"EigoKana"))
        edited = original.replace(b"icecream", b"ICECREAM")
        self.db.write_bytes(edited)
        self.run_cmd("Install", fails=True)
        self.run_cmd("Uninstall", fails=True)
        self.assertEqual(self.db.read_bytes(), edited)
        self.db.write_bytes(original)
        self.run_cmd("Uninstall")
        self.assertNotIn(b"EigoKana", self.db.read_bytes())
        self.assertIn("ユーザー辞書 1".encode(), self.db.read_bytes())

    def test_damaged_or_conflicting_database(self):
        for data in (b"\x12\x05bad", b"\x08\x80", b"garbage", personal("EigoKana"),
                     b"".join(personal(str(n), n) for n in range(1, 101))):
            with self.subTest(length=len(data)):
                self.db.write_bytes(data)
                self.run_cmd("Install", fails=True)
                self.assertEqual(self.db.read_bytes(), data)
                self.assertFalse(list(self.profile.rglob("before-*.db")))

    def test_interrupted_or_locked_install(self):
        original = personal("日常")
        self.db.write_bytes(original)
        lock = self.profile / "user_dictionary.db.lock"
        lock.write_bytes(b"busy")
        self.run_cmd("Install", fails=True)
        self.assertEqual(lock.read_bytes(), b"busy")
        lock.unlink()
        self.words.write_bytes(b"invalid\trow\n")
        self.run_cmd("Install", fails=True)
        self.assertEqual(self.db.read_bytes(), original)
        self.assertFalse(lock.exists())
        self.assertFalse(list(self.profile.rglob("before-*.db")))


if __name__ == "__main__":
    unittest.main()
