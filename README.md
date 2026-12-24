# Breeze Guide

The tutorial for Breeze, Breezehand, emuhost, pchost and Breeze Studio: installing them, using cheats and making them. It is a website made from the Markdown files in `docs/`, and it is also packed as a zip that works without internet.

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

## Keep it right

- After a release that changes a button, a key or a file name, search `docs/` for the old one.
- Then update the versions in `docs/reference.md` and in the "Checked against" line at the end of the page.
- Pictures are copies from Breeze-Beta's `docs/images`.
- Pages are in the order of `nav` in `mkdocs.yml`.
