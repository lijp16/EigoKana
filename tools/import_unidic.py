"""Rebuild data/unidic.tsv from UniDic 3.1.0 and CMUdict (see README)."""

import argparse
import hashlib
import mmap
from pathlib import Path
import re
import struct


OUTPUT = Path(__file__).resolve().parents[1] / "data/unidic.tsv"
UNIDIC_SHA256 = "f019f95838242cd614953a25201ad0b623b9c1cbca90de2507df4510db1b192c"
CMUDICT_SHA256 = "81917843c7f44ce2b094ac63873c2c7a4cf802040792c455ba3ca406891c3d22"

# Spellings that matched a different language or a fragment of a phrase.
OMIT = set("""
    ade ami aus aux bic cep cie das del doo est haden iman ish kir lui
    mache mera mia mula nein pao poco quo roi sen sipe sur tet tor und
    vic vis von wal wat wop zea
""".split())


def check_file(data, expected, path):
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(f"Unexpected version of {path}. Use the sources listed in README.md.")


def foreign_words(data):
    # MeCab v102 stores NUL-terminated CSV feature strings after the trie and
    # token table. Only read the columns through goshu, before accent metadata.
    header = struct.Struct("<10I32s")
    fields = header.unpack_from(data)
    offset = header.size + fields[6] + fields[7]
    if fields[1] != 102 or offset + fields[8] != len(data):
        raise ValueError("Unsupported MeCab dictionary layout")
    while offset < len(data):
        end = data.find(b"\0", offset)
        if end < 0:
            raise ValueError("Incomplete MeCab feature record")
        feature = data[offset:end]
        offset = end + 1
        if b"-" not in feature:
            continue
        cols = feature.decode("utf-8").split(",", 13)
        if cols[12] != "外" or cols[0] not in {"名詞", "形状詞"} or cols[1] == "固有名詞":
            continue
        kana, _, origin = cols[7].partition("-")
        if kana != cols[8] or not re.fullmatch("[ァ-ヺ][ァ-ヺー・]{1,47}", kana):
            continue
        spelling = origin.strip().replace("-", "").replace(" ", "")
        if re.fullmatch("[a-z]{3,48}", spelling) and spelling not in OMIT:
            yield spelling, kana


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("unidic", type=Path, help="UniDic 3.1.0 sys.dic")
    parser.add_argument("cmudict", type=Path, help="CMUdict cmudict.dict")
    args = parser.parse_args()
    cmu = args.cmudict.read_bytes()
    check_file(cmu, CMUDICT_SHA256, args.cmudict)
    english = {line.partition(" ")[0] for line in cmu.decode("utf-8").splitlines()}
    words = {}
    with args.unidic.open("rb") as file, mmap.mmap(file.fileno(), 0, access=mmap.ACCESS_READ) as data:
        check_file(data, UNIDIC_SHA256, args.unidic)
        for word, kana in foreign_words(data):
            # Prefer full forms over abbreviations. Reviewed spellings in
            # words.tsv take precedence at build time.
            if word not in english or len(word) > 2.6 * len(kana):
                continue
            if word not in words or len(kana) > len(words[word]):
                words[word] = kana
    lines = ["# UniDic 3.1.0 + CMUdict. See data/licenses/ and tools/import_unidic.py.\n"]
    lines.extend(f"{word}\t{kana}\n" for word, kana in sorted(words.items()))
    temp = OUTPUT.with_suffix(".tsv.tmp")
    temp.write_bytes("".join(lines).encode("utf-8"))
    temp.replace(OUTPUT)
    print(f"{len(words)} imported spellings")


if __name__ == "__main__":
    main()
