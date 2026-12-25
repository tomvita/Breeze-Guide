# Breeze Guide

The tutorial for Breeze, Breezehand, emuhost, pchost and Breeze Studio: installing them, using cheats and making them. **Read it here: https://tomvita.github.io/Breeze-Guide/** (test version, nothing to install).

It is a website made from the Markdown files in `docs/`, and it is also packed as a zip that works without internet.

It teaches the way through and links to the full documentation in [Breeze-Beta](https://github.com/tomvita/Breeze-Beta/tree/master/docs) for the details, so each fact is kept in one place.

## Work on it

Once, in this folder:

```powershell
py -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
```

See your changes as you write, at http://127.0.0.1:8000:

```powershell
.venv/Scripts/python -m mkdocs serve
```

Build and check everything (add `--links` to test the outside links too):

```powershell
.venv/Scripts/python tools/build.py
```

This makes `site/` for the web and `dist/breeze_guide_offline.zip` for reading offline (unzip, then open `index.html`).

Put it online (it goes to the `gh-pages` branch, which GitHub shows at the address above):

```powershell
.venv/Scripts/python tools/build.py
.venv/Scripts/python -m ghp_import -n -p -m "Publish the site" site
```

When a page changes in a way readers should know, add a line to `docs/whats-new.md`; at a release, also change the version line on `docs/index.md`. The "Last updated" date comes from git by itself.

`test_version` in `mkdocs.yml` turns the test banner on or off, together with the line that asks search engines not to list the site.

## Keep it right

- After a release that changes a button, a key or a file name, search `docs/` for the old one.
- Then update the versions in `docs/reference.md` and in the "Checked against" line at the end of the page.
- Pictures are copies from Breeze-Beta's `docs/images`.
- Pages are in the order of `nav` in `mkdocs.yml`.
