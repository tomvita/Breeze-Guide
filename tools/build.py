"""Builds the guide and checks it.

    .venv/Scripts/python tools/build.py             the site (site/) and the offline zip (dist/)
    .venv/Scripts/python tools/build.py --links     also asks every outside link if it still answers

Both builds run at the same time. Any warning, missing picture, dead link or file the
pages fetch from the internet fails the run.
"""
import concurrent.futures as cf
import html
import os
import pathlib
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"


def build(out, offline):
    env = dict(os.environ, OFFLINE="true" if offline else "false", NO_MKDOCS_2_WARNING="1")
    r = subprocess.run([sys.executable, "-m", "mkdocs", "build", "--strict", "-q", "-d", str(ROOT / out)],
                       cwd=ROOT, env=env, capture_output=True, text=True)
    return out, r.returncode, (r.stdout + r.stderr).strip()


def page_problems(out):
    """Local links and anchors that lead nowhere, and anything loaded from the internet."""
    site, bad, ids = ROOT / out, [], {}
    pages = {p: p.read_text(encoding="utf-8") for p in site.rglob("*.html")}
    for p, t in pages.items():
        ids[p] = set(re.findall(r'\bid="?([^"\s>]+)', t))
    for p, t in pages.items():
        name = p.relative_to(site).as_posix()
        if name == "404.html":
            continue
        for tag, url in re.findall(r'<(script|img|link|iframe)\b[^>]*?\b(?:src|href)="?([^"\s>]+)', t):
            if re.match(r"(https?:)?//", url) and 'rel="canonical"' not in t[t.find(url) - 80:t.find(url)] \
                    and not (tag == "link" and "tomvita.github.io" in url):
                bad.append("%s loads %s" % (name, url))
        for url in re.findall(r'\b(?:src|href)="?([^"\s>]+)', t):
            url = html.unescape(url)
            if re.match(r"[a-z]+:|//", url):
                continue
            path, _, frag = url.partition("#")
            target = (p.parent / urllib.parse.unquote(path)).resolve() if path else p
            if target.is_dir():
                target = target / "index.html"
            if not target.exists():
                bad.append("%s -> %s" % (name, url))
            elif frag and target in ids and urllib.parse.unquote(frag) not in ids[target]:
                bad.append("%s -> %s (no such heading)" % (name, url))
    return sorted(set(bad))


def ask(url):
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, method=method, headers={"User-Agent": "Mozilla/5.0 link-check"})
            with urllib.request.urlopen(req, timeout=15) as r:
                return url, r.status
        except urllib.error.HTTPError as e:
            code = e.code
        except Exception as e:  # no answer at all
            code = type(e).__name__
    return url, code


def main():
    failed = False
    with cf.ThreadPoolExecutor() as pool:
        for out, rc, text in pool.map(lambda a: build(*a), [("site", False), ("site-offline", True)]):
            print("%-13s %s" % (out, "built" if rc == 0 else "FAILED"))
            if text:
                print(text)
            failed |= rc != 0
        if failed:
            return 1
        for out in ("site", "site-offline"):
            bad = page_problems(out)
            print("%-13s %d problem(s)" % (out, len(bad)))
            print("".join("  %s\n" % b for b in bad), end="")
            failed |= bool(bad)

        text = "\n".join(p.read_text(encoding="utf-8") for p in DOCS.rglob("*.md"))
        unused = [p.name for p in (DOCS / "images").iterdir() if p.name not in text]
        if unused:
            print("pictures no page uses:", ", ".join(unused))

        if "--links" in sys.argv:
            urls = sorted(set(re.findall(r"\]\((https?://[^)\s#]+)", text)))
            dead = [(u, c) for u, c in pool.map(ask, urls) if not (isinstance(c, int) and c < 400)]
            print("outside links: %d asked, %d dead" % (len(urls), len(dead)))
            for u, c in dead:
                print("  %s  %s" % (c, u))
            failed |= bool(dead)

    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    target = dist / "breeze_guide_offline.zip"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted((ROOT / "site-offline").rglob("*")):
            if p.is_file():
                z.write(p, "breeze-guide/" + p.relative_to(ROOT / "site-offline").as_posix())
    print("%s  %.1f MB" % (target.relative_to(ROOT).as_posix(), target.stat().st_size / 1e6))
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
