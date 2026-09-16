"""Check local HTML/CSS links, assets and fragments with case-sensitive paths.

Run from any directory with Python 3: python scripts/check_site.py
External services and visual appearance are not validated by this check.
"""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import html
import posixpath
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
IGNORE = {".git", "tmp", "__pycache__", "node_modules"}


class Page(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.ids = set()
        self.feed(source)

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "a" and attrs.get("name"):
            self.ids.add(attrs["name"])
        for key in ("href", "src", "poster", "action", "data-src"):
            if attrs.get(key):
                self.links.append((attrs[key], self.getpos()[0]))
        if attrs.get("srcset"):
            for candidate in attrs["srcset"].split(","):
                self.links.append((candidate.strip().split()[0], self.getpos()[0]))
        if tag == "meta" and attrs.get("http-equiv", "").lower() == "refresh":
            match = re.search(r"url=(.*)", attrs.get("content", ""), re.I)
            if match:
                self.links.append((match[1].strip(), self.getpos()[0]))
        for url in re.findall(r"url\(['\"]?([^)'\"]+)", attrs.get("style", "")):
            self.links.append((url, self.getpos()[0]))


def run():
    files = {p.relative_to(ROOT).as_posix(): p for p in ROOT.rglob("*")
             if p.is_file() and not any(part in IGNORE for part in p.relative_to(ROOT).parts)}
    pages = {name: Page(path.read_text(encoding="utf-8-sig"))
             for name, path in files.items() if name.endswith(".html")}
    errors = []
    count = 0
    sources = {name: page.links for name, page in pages.items()}
    for name, path in files.items():
        if name.endswith(".css"):
            sources[name] = [(url, 0) for url in re.findall(
                r"url\(['\"]?([^)'\"]+)", path.read_text(encoding="utf-8"))]
    for name, links in sources.items():
        for value, line in links:
            url = urlsplit(html.unescape(value))
            if url.scheme or url.netloc:
                continue
            count += 1
            if url.path.startswith("/"):
                errors.append(f"{name}:{line}: root-relative URL breaks project hosting: {value}")
                continue
            target = posixpath.normpath(posixpath.join(posixpath.dirname(name), unquote(url.path))) if url.path else name
            if target in (".", ""):
                target = "index.html"
            elif target not in files:
                target = target.rstrip("/") + "/index.html"
            if target not in files:
                errors.append(f"{name}:{line}: missing/case-mismatched target: {value}")
            elif url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
                errors.append(f"{name}:{line}: missing fragment: {value}")
    for error in errors:
        print(error)
    print(f"Checked {len(pages)} HTML files and {count} local references; {len(errors)} errors.")
    return bool(errors)


if __name__ == "__main__":
    sys.exit(run())
