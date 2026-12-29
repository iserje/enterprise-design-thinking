"""Build the optional offline Markdown library using MuPDF's mutool."""
import argparse
import hashlib
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "references/local"


def convert(pdf, title, source):
    content = subprocess.check_output(
        ["mutool", "draw", "-q", "-F", "txt", "-o", "-", str(pdf)],
        stderr=subprocess.PIPE,
    ).decode("utf-8")
    pages = content.rstrip("\x0c\n").split("\x0c")
    if not any(page.strip() for page in pages):
        raise ValueError(f"No text extracted from {title}")
    filename = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-") + ".md"
    header = f"# {title}\n\nSource: {source}\n\nPDF SHA-256: {hashlib.sha256(pdf.read_bytes()).hexdigest()}\n"
    body = "".join(f"\n## Page {i}\n\n{page.strip()}\n" for i, page in enumerate(pages, 1))
    output = OUT / filename
    with TemporaryDirectory(dir=OUT) as work:
        draft = Path(work) / filename
        draft.write_text(header + body, encoding="utf-8")
        draft.replace(output)
    return filename


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--download", action="store_true", help="Refresh toolkit decks from IBM")
    source.add_argument("--cache", type=Path, help="Numbered PDFs in toolkit guide order, starting at 1")
    source.add_argument("--briefs", type=Path, help="Directory of locally supplied PDF briefs")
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
    with TemporaryDirectory() as work:
        for index, (title, url) in enumerate(entries, 1):
            if args.cache:
                pdf = args.cache / f"{index}.pdf"
            else:
                pdf = Path(work) / "deck.pdf"
                with urlopen(url, timeout=180) as response:
                    pdf.write_bytes(response.read())
            convert(pdf, title, url)


if __name__ == "__main__":
    main()
