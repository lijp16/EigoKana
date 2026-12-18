"""Compile a curated English word list for Google Japanese Input, offline."""

import argparse
from pathlib import Path
import re
from unicodedata import normalize

ROOT = Path(__file__).resolve().parents[1]
TABLE = ROOT / "tools/mozc/romanji-hiragana.tsv"
WORDS = ROOT / "data/words.tsv"
SUPPLEMENT = ROOT / "data/unidic.tsv"
OUTPUT = ROOT / "EigoKana.txt"


def read_rules():
    rules = {}
    for line in TABLE.read_text(encoding="utf-8").splitlines():
        key, result, *rest = line.split("\t")
        rules[key] = (result, rest[0] if rest else "")
    return rules


def prefixes(rules):
    return {key[:end] for key in rules for end in range(1, len(key))}


RULES = read_rules()
PREFIXES = prefixes(RULES)
# Mozc 2.30.5544.102 uses the same table except for the later 'tch' rule.
OLD_RULES = {key: value for key, value in RULES.items() if key != "tch"}
OLD_PREFIXES = prefixes(OLD_RULES)
# Mozc switches these prefixes to ASCII, then resumes romaji for the suffix.
AUTO_ASCII = ("android", "chrome", "google")


def reading(word, *, legacy=False, auto_ascii=True):
    """Resolve one keystroke at a time, then finalize the last pending chunk."""
    if auto_ascii:
        for prefix in AUTO_ASCII:
            if word.startswith(prefix):
                return prefix + reading(word[len(prefix):], legacy=legacy, auto_ascii=False)
    rules, incomplete = (OLD_RULES, OLD_PREFIXES) if legacy else (RULES, PREFIXES)
    result = []
    pending = ""
    for letter in word:
        chunk = pending + letter
        if pending and chunk not in incomplete and chunk not in rules:
            # A failed partial match stays together. For example, the 'lt'
            # in 'filter' is a prefix of 'ltu', so 'te' never becomes 'て'.
            kana, carry = rules.get(pending, (pending, ""))
            result.append(kana)
            chunk = carry + letter
        if chunk in incomplete:
            pending = chunk
        else:
            kana, pending = rules.get(chunk, (chunk, ""))
            result.append(kana)
    result.append(rules.get(pending, (pending, ""))[0])
    return "".join(result).translate(str.maketrans("ヵヶ", "ゕゖ"))


def parse_words(source):
    words = {}
    for number, line in enumerate(source.splitlines(), 1):
        if not line or line.startswith("#"):
            continue
        fields = line.split("\t")
        if fields[2:] not in ([], ["reviewed"], ["shortcut"]) or len(fields) < 2:
            raise ValueError(f"Line {number}: expected word, katakana and optional reviewed/shortcut flag")
        word, katakana = fields[:2]
        if not re.fullmatch("[a-z]{2,48}", word) or word in words:
            raise ValueError(f"Line {number}: invalid or duplicate spelling {word!r}")
        if (not re.fullmatch("[ァ-ヺ][ァ-ヺー・]{0,47}", katakana)
                or katakana != normalize("NFC", katakana)):
            raise ValueError(f"Line {number}: invalid katakana {katakana!r}")

        words[word] = (katakana, fields[2] if len(fields) == 3 else "")
    return words


def readings(word):
    keys = [reading(word)]
    if "tc" in word:
        keys.append(reading(word, legacy=True))
    if word.startswith(AUTO_ASCII):
        keys.append(reading(word, auto_ascii=False))
    return list(dict.fromkeys(keys))


def part_of_speech(key, flag):
    # NO_POS incurs a short-key penalty in Mozc. Let existing Japanese
    # conversions compete when the keystrokes produce ordinary kana.
    if flag == "shortcut":
        return "短縮よみ"
    if not flag and re.fullmatch("[ぁ-ゖー]+", key):
        return "品詞なし"
    return "名詞"


def compile_words(source, supplement=""):
    words = parse_words(supplement) | parse_words(source)
    if not words:
        raise ValueError("No eligible entries")
    # Different spellings can converge on the same preedit. Keep distinct
    # candidates, and merge English aliases for an identical conversion.
    entries = {}
    for word, (kana, flag) in sorted(words.items()):
        for key in readings(word):
            if not re.fullmatch("[a-zぁ-ゖー←↑→↓]{1,96}", key):
                raise ValueError(f"{word} produces an invalid reading {key!r}")
            entries.setdefault((key, kana), []).append(word)
    rows = []
    for (key, kana), aliases in entries.items():
        flags = {words[word][1] for word in aliases} - {""}
        if len(flags) > 1:
            raise ValueError(f"Conflicting flags for {aliases}")
        pos = part_of_speech(key, next(iter(flags), ""))
        rows.append(f"{key}\t{kana}\t{pos}\t{','.join(aliases)}\r\n")
    return "".join(rows).encode("utf-8"), len(words)


def build_dictionary():
    return compile_words(WORDS.read_text(encoding="utf-8"), SUPPLEMENT.read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if the generated file is stale")
    args = parser.parse_args()
    data, count = build_dictionary()
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_bytes() != data:
            raise SystemExit("Regenerate EigoKana.txt with python tools/build.py")
    else:
        temp = OUTPUT.with_suffix(".txt.tmp")
        temp.write_bytes(data)
        temp.replace(OUTPUT)
    print(f"{count} spellings, {len(data.splitlines())} entries")


if __name__ == "__main__":
    main()
