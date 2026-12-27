"""Rebuild the private, offline reference index from Markdown."""

import json
import os
import runpy
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
RECORDS = ROOT / "records"


# Keep the format readable in plain text and treat imported notes as data.
def record(path):
    title, header, notes = path.read_text(encoding="utf-8").split("\n\n", 2)
    item = {"title": title.removeprefix("# ").strip(), "notes": notes.strip(), "file": "records/" + path.name}
    for line in header.splitlines():
        key, value = line.split(": ", 1)
        if key in ("url", "category", "date", "collection", "tags", "provider"):
            item[key] = value.strip()
    url = urlsplit(item["url"])
    if url.scheme not in ("http", "https") or not url.hostname or not item["category"]:
        raise ValueError(path)
    item["domain"] = url.hostname.removeprefix("www.")
    for suffix in (".jpg", ".png", ".webp"):
        preview = ROOT / "previews" / (path.stem + suffix)
        if preview.is_file():
            item["image"] = "previews/" + preview.name
            break
    # Only expose a matching local capture explicitly linked by the record.
    second = ROOT / "previews" / (path.stem + "-second.jpg")
    link = f"[Second view](../previews/{second.name})"
    if item["notes"].endswith(link):
        if not second.is_file():
            raise ValueError(second)
        item["second"] = "previews/" + second.name
        item["notes"] = item["notes"].removesuffix(link).rstrip()
    return item


def build():
    items = [record(p) for p in sorted(RECORDS.glob("*.md"))]
    items.sort(key=lambda x: x.get("date", ""), reverse=True)
    # Escape closing script tags in third-party text before embedding the data.
    data = json.dumps(items, ensure_ascii=False).replace("<", r"\u003c")
    template = (ROOT / "template.html").read_text(encoding="utf-8")
    # Validate external links before exposing them in the offline viewer.
    sources = []
    for line in (ROOT / "sources.jsonl").read_text(encoding="utf-8").splitlines():
        source = json.loads(line)
        url = urlsplit(source["url"])
        if url.scheme != "https" or not url.hostname or not all(source[key] for key in ("title", "category", "notes")):
            raise ValueError(source)
        sources.append(source)
    # Split the template first so literal markers inside notes remain data.
    prefix, rest = template.split("/*RECORDS*/")
    middle, suffix = rest.split("/*SOURCES*/")
    directory = json.dumps(sources, ensure_ascii=False).replace("<", r"\u003c")
    # Run by path so isolated setup (-I) needs no package imports.
    folder = ROOT / "typography"
    catalog = runpy.run_path(str(folder / "catalog.py"))["compile_catalog"]()
    payload = json.dumps(catalog, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    view = (folder / "view.html").read_text(encoding="utf-8").replace("/*TYPE_DATA*/", payload)
    page = prefix.replace("<!--TYPE-->", view) + data + middle + directory + suffix
    temp = ROOT / "index.tmp"
    temp.write_text(page, encoding="utf-8")
    os.replace(temp, ROOT / "index.html")
    print(len(items), "records,", sum("image" in i for i in items), "offline previews")


if __name__ == "__main__":
    build()
