"""Controlla i link interni dei file .md: il file deve esistere e l'ancora (#sezione) deve esserci.

I link esterni (http, https, mailto) e i segnaposto tra < > non si controllano.
Uso: python3 check_links.py [cartella]   (default: la radice del repository)
"""
import pathlib
import re
import sys
from urllib.parse import unquote

ROOT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parents[2]
LINK = re.compile(r"\]\(([^)\s]+)\)")
HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$", re.M)
HTML_ID = re.compile(r'<a id="([^"]+)">')
SKIP = ("http://", "https://", "mailto:", "<")


def slug(heading):
    """L'ancora come la genera GitHub: minuscolo, senza punteggiatura, spazi come trattini."""
    heading = re.sub(r"[^\w\s-]", "", heading.strip().lower())
    return re.sub(r"\s", "-", heading)


def anchors(text):
    found, seen = set(HTML_ID.findall(text)), {}
    for heading in HEADING.findall(text):
        base = slug(heading)
        count = seen.get(base, 0)
        found.add(base if count == 0 else f"{base}-{count}")
        seen[base] = count + 1
    return found


def main():
    files = [f for f in ROOT.rglob("*.md") if not any(p.startswith(".") for p in f.relative_to(ROOT).parts)]
    cache = {f.resolve(): anchors(f.read_text(encoding="utf-8")) for f in files}
    broken = 0
    for f in sorted(files):
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            for target in LINK.findall(line):
                if target.startswith(SKIP):
                    continue
                path, _, fragment = target.partition("#")
                dest = (f.parent / unquote(path)).resolve() if path else f.resolve()
                if dest.is_dir():
                    continue
                if not dest.exists():
                    problem = "file inesistente"
                elif fragment and dest.suffix == ".md" and unquote(fragment) not in cache.get(dest, set()):
                    problem = "sezione inesistente"
                else:
                    continue
                print(f"{f.relative_to(ROOT)}:{n}  {problem}  {target}")
                broken += 1
    print(f"{len(files)} file controllati, {broken} link rotti")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
