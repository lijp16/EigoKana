"""Build the offline Windows release from a clean list of project files."""

import hashlib
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from build import OUTPUT, ROOT, build_dictionary

NAME = "EigoKana-0.2.0-Windows"
FILES = (
    "Install.cmd", "Uninstall.cmd", "EigoKana.txt", "LICENSE",
    "README.md", "README.zh-CN.md", "README.ja.md", "assets/eigokana.jpg",
    "windows/Manage.ps1", "windows/DictionaryStore.cs", "tools/mozc/LICENSE",
    "data/licenses/UniDic.txt", "data/licenses/CMUdict.txt",
)


def main():
    generated, _ = build_dictionary()
    if OUTPUT.read_bytes() != generated:
        raise SystemExit("EigoKana.txt is stale. Run python tools/build.py first.")

    destination = ROOT / "dist"
    destination.mkdir(exist_ok=True)
    package = destination / (NAME + ".zip")
    temp = package.with_suffix(".zip.tmp")
    with ZipFile(temp, "w") as archive:
        for filename in FILES:
            data = (ROOT / filename).read_bytes()
            if Path(filename).suffix in {".ps1", ".cmd"}:
                data = data.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")
            info = ZipInfo(f"{NAME}/{filename}", (2026, 12, 18, 0, 0, 0))
            info.create_system = 0
            info.external_attr = 0x20
            archive.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=9)
    with ZipFile(temp) as archive:
        if archive.testzip() or archive.read(f"{NAME}/{OUTPUT.name}") != generated:
            raise RuntimeError("Package verification failed")
    temp.replace(package)
    digest = hashlib.sha256(package.read_bytes()).hexdigest()
    checksum = package.with_suffix(".zip.sha256")
    checksum.write_bytes(f"{digest}  {package.name}\n".encode("ascii"))
    print(package)
    print(digest)


if __name__ == "__main__":
    main()
