#!/usr/bin/env python3
"""Einmalige Uebernahme bestehender Seiten in _tools/content/.

Liest die ausgelieferte Seite (Stand vor dem Umbau), zerlegt sie in
  head     – alle Head-Tags ausser charset/viewport/style/Font-Links (byte-gleich)
  main     – sichtbarer Inhalt zwischen Kopf und Footer (wortgleich);
             der alte Kopfbereich (page-hero/article-hero/legal-hero) wird
             unveraendert in ein Banner <section class="lh page"> gesetzt
  applinks – app-eigene Footer-Links (nur App-Seiten)
  scripts  – externe Skripte (z. B. app-name.js); Inline-Skripte entfallen,
             ihre Aufgaben uebernimmt assets/site.js
Aufruf: python3 _tools/migrate.py <pfad.html> [...]
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(ROOT, '_tools')
sys.path.insert(0, TOOLS)
from site_config import BANNER, DEFAULT_BANNER, IMG_SIZE, app_of, kind_of  # noqa: E402

DROP_HEAD = [
    r'[ \t]*<meta charset="[^"]*">[ \t]*\n?',
    r'[ \t]*<meta name="viewport"[^>]*>[ \t]*\n?',
    r'[ \t]*<style>.*?</style>[ \t]*\n?',
    r'[ \t]*<link rel="stylesheet" href="[./]*fonts/fonts\.css">[ \t]*\n?',
    r'[ \t]*<link rel="stylesheet" href="[./]*assets/site\.css">[ \t]*\n?',
]


def matching_close(s, start, tag):
    """Index hinter dem schliessenden Tag des bei start beginnenden Elements."""
    pat = re.compile(r'<(/?)%s\b[^>]*>' % tag)
    depth = 0
    for m in pat.finditer(s, start):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return m.end()
    raise ValueError('kein Ende fuer <%s>' % tag)


def head_of(t):
    h = t[t.index('<head>') + 6:t.index('</head>')]
    for p in DROP_HEAD:
        h = re.sub(p, '', h, flags=re.S)
    h = '\n'.join(l.rstrip() for l in h.strip('\n').split('\n') if l.strip())
    return h + '\n'


def bannerize(region, path):
    m = re.search(r'<(div) class="legal-hero">|<(section) class="(?:page-hero|article-hero)"', region)
    if not m:
        raise SystemExit(path + ': kein Kopfbereich gefunden')
    tag = m.group(1) or m.group(2)
    a = m.start()
    b = matching_close(region, a, tag)
    hero = region[a:b]
    P = '../' * path.count('/')
    img = BANNER.get(path, DEFAULT_BANNER)
    w, h = IMG_SIZE[img]
    banner = ('<section class="lh page"><img width="%d" height="%d" src="%s%s" alt="">'
              '<div class="in">\n  %s\n</div></section>') % (w, h, P, img, hero.strip())
    return region[:a] + banner + region[b:]


def migrate(path):
    with open(os.path.join(ROOT, path), encoding='utf-8') as f:
        t = f.read()
    kind = kind_of(path)
    head = head_of(t)
    if kind in ('home', 'legal'):
        a = t.index('<main id="top">') + len('<main id="top">')
        main = t[a:t.index('</main>', a)]
    else:
        a = t.index('</header>') + len('</header>')
        b = t.rindex('<footer')
        main = bannerize(t[a:b], path)
    main = main.strip('\n') + '\n'
    parts = ['<!-- head -->\n' + head + '<!-- /head -->']
    if app_of(path):
        ft = t[t.rindex('<footer'):]
        links = re.findall(r'<a\b[^>]*>.*?</a>', ft, re.S)
        app_links = []
        for l in links:
            if '<img' in l:
                continue
            if '>Interim IT-Leitung<' in l:
                break
            app_links.append(re.sub(r'\s+', ' ', l))
        parts.append('<!-- applinks -->\n' + ''.join(app_links) + '\n<!-- /applinks -->')
    parts.append('<!-- main -->\n' + main + '<!-- /main -->')
    scripts = re.findall(r'<script src="[^"]+"></script>', t)
    scripts = [s for s in scripts if 'site.js' not in s]
    parts.append('<!-- scripts -->\n' + ''.join(s + '\n' for s in scripts) + '<!-- /scripts -->')
    out = os.path.join(TOOLS, 'content', path)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w', encoding='utf-8') as f:
        f.write('\n'.join(parts) + '\n')
    return out


if __name__ == '__main__':
    for p in sys.argv[1:]:
        print('uebernommen:', migrate(p))
