#!/usr/bin/env python3
"""Baut aus einer Seite eine einzelne HTML-Datei zum Anschauen.

Melanie soll den Stand eines Feature-Branches per Doppelklick im Browser
öffnen können, ohne Terminal und ohne Branch-Wechsel. Dafür werden CSS,
JavaScript, Schriften und Bilder in die Datei eingebettet.

    python3 tools/vorschau.py ZIELORDNER [seite.html ...]

Ohne Seitenangabe: index.html, weddings.html und business.html. Die Dateien
behalten ihre Namen, damit die Links zwischen ihnen im selben Ordner
funktionieren. Die Ergebnisse gehören nicht ins Repository.
"""
import base64
import json
import mimetypes
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
mimetypes.add_type('image/webp', '.webp')
mimetypes.add_type('font/woff2', '.woff2')

# Ein Teil der Bildpfade entsteht erst im Skript (Lightbox, Projektansicht).
# Dieser Vorspann tauscht sie beim Setzen von img.src gegen die eingebettete
# Fassung. Ausserdem darf replaceState bei lokalen Dateien scheitern, ohne
# den Sprachwechsel abzubrechen.
SHIM = """
(function () {
    var bilder = %s;
    var d = Object.getOwnPropertyDescriptor(HTMLImageElement.prototype, 'src');
    Object.defineProperty(HTMLImageElement.prototype, 'src', {
        configurable: true, enumerable: true, get: d.get,
        set: function (v) { d.set.call(this, bilder[v] || v); }
    });
    var ersetzen = history.replaceState;
    history.replaceState = function () {
        try { return ersetzen.apply(history, arguments); } catch (e) { /* file:// */ }
    };
})();
"""


def data_uri(path):
    mime = mimetypes.guess_type(path.name)[0]
    return f'data:{mime};base64,' + base64.b64encode(path.read_bytes()).decode()


def baue(seite, ziel):
    html = (ROOT / seite).read_text(encoding='utf-8')
    skripte = []

    def css(m):
        datei = ROOT / m[1]
        text = re.sub(r"url\('([^':]+)'\)",
                      lambda u: f"url('{data_uri((datei.parent / u[1]).resolve())}')",
                      datei.read_text(encoding='utf-8'))
        return f'<style>\n{text}\n</style>'

    def js(m):
        skripte.append((ROOT / m[1]).read_text(encoding='utf-8'))
        return ''

    # Vorladen ist sinnlos, wenn alles schon in der Datei steckt
    html = re.sub(r'<link rel="preload"[^>]*>', '', html)
    html = re.sub(r'<link rel="stylesheet" href="([^"]+)"[^>]*>', css, html)
    html = re.sub(r'<script src="([^"]+)"[^>]*></script>', js, html)

    # Pfade, die erst das Skript als Bildquelle setzt
    pfade = set(re.findall(r'data-full="([^"]+)"', html))
    for text in skripte:
        basis = re.search(r"const base = '([^']+)'", text)
        if basis:
            pfade |= {basis[1] + p for p in re.findall(r"src: base \+ '([^']+)'", text)}
    bilder = {p: data_uri(ROOT / p) for p in sorted(pfade) if (ROOT / p).is_file()}

    html = re.sub(r'(<img\b[^>]*?\ssrc=")(img/[^"]+)"',
                  lambda m: f'{m[1]}{data_uri(ROOT / m[2])}"', html)
    html = re.sub(r"url\('(img/[^']+)'\)",
                  lambda m: f"url('{data_uri(ROOT / m[1])}')", html)

    # Die Skripte liefen mit defer, also nach dem Inhalt: ans Ende des body
    alle = [SHIM % json.dumps(bilder)] + skripte
    block = ''.join('<script>\n' + s.replace('</script', '<\\/script') + '\n</script>\n'
                    for s in alle)
    vor, nach = html.rsplit('</body>', 1)
    (ziel / seite).write_text(vor + block + '</body>' + nach, encoding='utf-8')
    print(f'{ziel / seite}: {(ziel / seite).stat().st_size / 1e6:.1f} MB')


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    ziel = Path(sys.argv[1])
    ziel.mkdir(parents=True, exist_ok=True)
    for seite in sys.argv[2:] or ['index.html', 'weddings.html', 'business.html']:
        baue(seite, ziel)
