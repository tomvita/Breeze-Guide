"""mkdocs hook: puts "Last updated" at the bottom of every page, from git.

The date is the page's last commit, or today when it has changes that are not committed yet."""
import datetime
import pathlib
import subprocess

from mkdocs.utils import get_relative_url

ROOT = pathlib.Path(__file__).resolve().parent.parent


def git(*args):
    return subprocess.run(("git", "-C", str(ROOT)) + args, capture_output=True, text=True, check=True).stdout.strip()


def on_page_content(html, page, config, files):
    path = "docs/" + page.file.src_uri
    day = "" if git("status", "--porcelain", "--", path) else git("log", "-1", "--format=%as", "--", path)
    day = datetime.date.fromisoformat(day) if day else datetime.date.today()
    news = get_relative_url("whats-new.html", page.url)
    link = "" if page.file.src_uri == "whats-new.md" else ' &middot; <a href="%s">What\'s new in this guide</a>' % news
    return html + '\n<p class="updated">Last updated %d %s%s</p>\n' % (day.day, day.strftime("%B %Y"), link)
