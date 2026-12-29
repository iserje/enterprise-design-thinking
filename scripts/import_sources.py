"""Build the optional offline Markdown library using MuPDF's mutool."""
import argparse
import hashlib
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory
import time
from http.client import HTTPException
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "references/local"


def filename_for(title):
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-") + ".md"


def convert(pdf, title, source):
    content = subprocess.check_output(
        ["mutool", "draw", "-q", "-F", "txt", "-o", "-", str(pdf)],
        stderr=subprocess.PIPE,
    ).decode("utf-8")
    pages = content.rstrip("\x0c\n").split("\x0c")
    if not any(page.strip() for page in pages):
        raise ValueError(f"No text extracted from {title}")
    filename = filename_for(title)
    header = f"# {title}\n\nSource: {source}\n\nPDF SHA-256: {hashlib.sha256(pdf.read_bytes()).hexdigest()}\n"
    body = "".join(f"\n## Page {i}\n\n{page.strip()}\n" for i, page in enumerate(pages, 1))
    output = OUT / filename
    with TemporaryDirectory(dir=OUT) as work:
        draft = Path(work) / filename
        draft.write_text(header + body, encoding="utf-8")
        draft.replace(output)
    return filename


def download(url, pdf):
    with urlopen(url, timeout=30) as response, pdf.open("wb") as output:
        length = response.headers.get("Content-Length")
        total = int(length) if length and length.isdecimal() else None
        received = 0
        started = last_report = time.monotonic()
        while chunk := response.read1(256 * 1024):
            output.write(chunk)
            received += len(chunk)
            now = time.monotonic()
            if now - started > 300:
                raise TimeoutError("download exceeded five minutes")
            if now - last_report >= 5:
                size = f"{received / 2**20:.1f} MiB"
                if total:
                    size += f" / {total / 2**20:.1f} MiB"
                print(f"  Downloaded {size}", flush=True)
                last_report = now
        if total is not None and received != total:
            raise OSError(f"incomplete download ({received} of {total} bytes)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--download", action="store_true", help="Refresh toolkit decks from IBM")
    source.add_argument("--cache", type=Path, help="Numbered PDFs in toolkit guide order, starting at 1")
    source.add_argument("--briefs", type=Path, help="Directory of locally supplied PDF briefs")
    parser.add_argument("--missing-only", action="store_true", help="Reuse extracts with a matching source URL")
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    if args.briefs:
        files = sorted(args.briefs.glob("*.pdf"))
        if not files:
            parser.error("No PDF briefs found")
        for pdf in files:
            convert(pdf, pdf.stem, pdf.name)
        return
    guide = (ROOT / "references/toolkit.md").read_text()
    entries = re.findall(r"^- \*\*\[([^\]]+)\]\((https://www\.ibm\.com/downloads/[^)]+)\)", guide, re.M)
    if not entries:
        parser.error("No IBM deck links found in guide")
    reused = 0
    with TemporaryDirectory() as work:
        for index, (title, url) in enumerate(entries, 1):
            existing = OUT / filename_for(title)
            if args.missing_only and existing.is_file():
                with existing.open(encoding="utf-8") as extract:
                    if extract.readline().strip() == f"# {title}" and extract.readline() == "\n" and extract.readline().strip() == f"Source: {url}":
                        reused += 1
                        continue
            label = f"[{index}/{len(entries)}] {title}"
            if shutil.which("mutool") is None:
                parser.exit(1, f"{label}: mutool is required to build missing extracts.\n")
            try:
                if args.cache:
                    pdf = args.cache / f"{index}.pdf"
                else:
                    pdf = Path(work) / "deck.pdf"
                    print(f"{label}: downloading from IBM", flush=True)
                    download(url, pdf)
                print(f"{label}: converting to Markdown", flush=True)
                convert(pdf, title, url)
                print(f"{label}: saved", flush=True)
            except (OSError, HTTPException, ValueError, subprocess.SubprocessError) as error:
                parser.exit(1, f"{label}: {error}\n")
    print(f"Toolkit extracts ready: {len(entries)} decks ({reused} reused).", flush=True)


if __name__ == "__main__":
    main()
