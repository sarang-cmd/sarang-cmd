#!/usr/bin/env python3
"""Check this repository's docs.

Checks:
  1. Relative links and images in Markdown files point to files that exist.
  2. No em dash (U+2014) or en dash (U+2013) appears in a text file.

With --remote, also checks http(s) links with a real request. A few hosts that
block automated requests are skipped and listed at the end.

Exit status is 0 when every check passes, 1 when something fails.
"""
from __future__ import annotations

import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".cache", "dist"}
TEXT_SUFFIXES = {
    ".md", ".txt", ".yml", ".yaml", ".py", ".cff", ".json", ".toml",
    ".cfg", ".ini", ".css", ".html", ".js", ".ts", ".svg",
}
TEXT_NAMES = {
    "LICENSE", ".gitignore", ".gitattributes", ".editorconfig", "CODEOWNERS",
}
# Hosts that block bots with 999, 406 or similar. Check these by hand in a browser.
REMOTE_SKIP_HOSTS = {"linkedin.com", "www.linkedin.com", "linktr.ee"}
TEMPLATE_DIRS = {".github"}
DASHES = {"\u2014": "em dash", "\u2013": "en dash"}

MD_INLINE = re.compile(r"\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
MD_REFERENCE = re.compile(r"^\s*\[[^\]]+\]:\s*<?(\S+?)>?\s*$", re.MULTILINE)
HTML_LINK = re.compile(r"(?:src|href)\s*=\s*\"([^\"]+)\"")
FENCE = re.compile(r"```.*?```", re.DOTALL)


def text_files() -> list[Path]:
    files = []
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.suffix.lower() in TEXT_SUFFIXES or path.name in TEXT_NAMES:
            files.append(path)
    return files


def markdown_files() -> list[Path]:
    return [p for p in text_files() if p.suffix.lower() == ".md"]


def strip_code(text: str) -> str:
    text = FENCE.sub("", text)
    text = re.sub(r"`[^`\n]*`", "", text)
    return text


def check_dashes(files: list[Path]) -> list[str]:
    errors = []
    for path in files:
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for line_no, line in enumerate(text.splitlines(), 1):
            for char, name in DASHES.items():
                if char in line:
                    rel = path.relative_to(ROOT)
                    errors.append(f"{rel}:{line_no}: {name} found")
    return errors


def link_targets(path: Path) -> list[str]:
    text = strip_code(path.read_text(encoding="utf-8"))
    targets = MD_INLINE.findall(text)
    targets += MD_REFERENCE.findall(text)
    targets += HTML_LINK.findall(text)
    return targets


def is_remote(target: str) -> bool:
    return target.lower().startswith(("http://", "https://"))


def check_local_links(files: list[Path]) -> tuple[list[str], list[str]]:
    errors = []
    remote = []
    for path in files:
        rel = path.relative_to(ROOT)
        # Links in issue and pull request templates resolve from the repo root.
        base = ROOT if path.parent.name in TEMPLATE_DIRS else path.parent
        for target in link_targets(path):
            if not target or target.startswith(("#", "mailto:", "data:")):
                continue
            if is_remote(target):
                remote.append(target)
                continue
            local = urllib.parse.unquote(target.split("#", 1)[0].split("?", 1)[0])
            if not local:
                continue
            candidate = (base / local).resolve()
            if not candidate.exists():
                errors.append(f"{rel}: missing {target}")
    return errors, remote


def fetch_status(url: str) -> int:
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": (
                "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                "(KHTML, like Gecko) Chrome/120 Safari/537.36"
            )
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=25) as response:
            return response.status
    except urllib.error.HTTPError as error:
        return error.code
    except Exception as error:  # noqa: BLE001 - report the failure, do not crash
        return f"error: {error}"


def check_remote_links(urls: list[str]) -> list[str]:
    errors = []
    seen = set()
    for url in urls:
        clean = url.split("#", 1)[0]
        if clean in seen:
            continue
        seen.add(clean)
        host = urllib.parse.urlparse(clean).netloc.lower()
        status = fetch_status(clean)
        ok = isinstance(status, int) and 200 <= status < 400
        if host in REMOTE_SKIP_HOSTS:
            print(f"skip {host} ({status}): {clean}")
            continue
        if not ok:
            errors.append(f"remote {status}: {clean}")
    return errors


def main() -> int:
    remote_mode = "--remote" in sys.argv[1:]
    files = text_files()
    md_files = [p for p in files if p.suffix.lower() == ".md"]

    errors = check_dashes(files)
    local_errors, urls = check_local_links(md_files)
    errors += local_errors

    if remote_mode:
        errors += check_remote_links(urls)

    if errors:
        print("Checks failed:")
        for error in errors:
            print(f"  {error}")
        print(f"{len(errors)} problem(s) found.")
        return 1

    count = sum(len(link_targets(p)) for p in md_files)
    print(f"OK: {len(files)} text files, no em or en dashes.")
    print(f"OK: {count} links and images in {len(md_files)} Markdown files.")
    if remote_mode:
        print(f"OK: remote links checked ({len(urls)} references).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
