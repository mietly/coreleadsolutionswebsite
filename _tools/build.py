#!/usr/bin/env python3
"""Erzeugt die ausgelieferten HTML-Seiten aus _tools/content/ und _tools/templates/.

Aufruf (im Repo-Root):  python3 _tools/build.py            # alle Seiten aus content/
                        python3 _tools/build.py faq.html   # nur bestimmte Seiten
Siehe _tools/README.md.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(ROOT, '_tools')
sys.path.insert(0, TOOLS)
from site_config import APPS, app_of, kind_of, active_of, lang_of  # noqa: E402

ON = ' class="on" aria-current="page"'


def tpl(name):
    with open(os.path.join(TOOLS, 'templates', name), encoding='utf-8') as f:
        return f.read()


def fill(s, **kw):
    for k, v in kw.items():
        s = s.replace('{{' + k + '}}', v)
    left = re.findall(r'\{\{[A-Z_]+\}\}', s)
    if left:
        raise SystemExit('Unbekannte Platzhalter: %s' % left)
    return s


def section(text, name, path):
    m = re.search(r'<!-- %s -->\n(.*?)<!-- /%s -->' % (name, name), text, re.S)
    if not m:
        raise SystemExit('%s: Abschnitt %s fehlt' % (path, name))
    return m.group(1)


def header(path, P):
    app = app_of(path)
    if app:
        name, has_support = APPS[app]
        lang, other = lang_of(path)
        en = lang == 'en'
        base = '/' + app + '/' + ('en/' if en else '')
        sup = base + 'support/' if has_support else base
        ds = base + ('privacy/' if en else 'datenschutz/')
        in_ds = path.startswith(app + ('/en/privacy/' if en else '/datenschutz/'))
        in_sup = (path == app + ('/en' if en else '') + '/support/index.html') or (
            not in_ds and path == app + '/index.html' and
            (not has_support or app in ('schulkind', 'babynamen', 'tiermappe', 'eingeloest', 'crazytoast')))
        switch = ''
        if other:
            href = '/' + other[:-len('index.html')]
            switch = ('<a class="lang" href="%s" hreflang="de" lang="de">Deutsch</a>' % href if en else
                      '<a class="lang" href="%s" hreflang="en" lang="en">English</a>' % href)
        return fill(tpl('header-app.html'), APPNAME=name, SUPPORT=sup, DS=ds,
                    DS_LABEL='Privacy' if en else 'Datenschutz', NAV_LABEL='App', LANGSWITCH=switch,
                    ON_SUP=ON if in_sup else '', ON_DS=ON if in_ds else '')
    a = active_of(path)
    on = {k: (ON if a == k else '') for k in ('interim', 'bestand', 'security', 'ueber', 'blog')}
    return fill(tpl('header.html'), P=P, ON_INTERIM=on['interim'], ON_BESTAND=on['bestand'],
                ON_SECURITY=on['security'], ON_UEBER=on['ueber'], ON_BLOG=on['blog'],
                CTA_CLS='cta on" aria-current="page' if a == 'kontakt' else 'cta')


def build(path):
    src = os.path.join(TOOLS, 'content', path)
    with open(src, encoding='utf-8') as f:
        text = f.read()
    P = '../' * path.count('/')
    app = app_of(path)
    applinks = section(text, 'applinks', path).strip() if '<!-- applinks -->' in text else ''
    body_cls = 'k-' + kind_of(path) + (' ff' if app == 'fristenfuchs' else '')
    lang = lang_of(path)[0]
    # Footer-Firmenteil ist deutsch; auf englischen Seiten wird er als deutsch ausgezeichnet
    footer = fill(tpl('footer.html'), P=P, APPLINKS=applinks, FT_CLS='ft app' if app else 'ft',
                  FT_LANG=' lang="de"' if lang != 'de' else '')
    page = fill(tpl('page.html'),
                HEAD=section(text, 'head', path).rstrip('\n'),
                P=P, BODY_CLS=body_cls, LANG=lang,
                HEADER=header(path, P).rstrip('\n'),
                MAIN=section(text, 'main', path).rstrip('\n'),
                FOOTER=footer.rstrip('\n'),
                SCRIPTS=section(text, 'scripts', path).rstrip('\n'))
    page = re.sub(r'\n{3,}', '\n\n', page)
    out = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w', encoding='utf-8') as f:
        f.write(page)
    return out


def all_content():
    base = os.path.join(TOOLS, 'content')
    for d, _, fs in os.walk(base):
        for fn in fs:
            if fn.endswith('.html'):
                yield os.path.relpath(os.path.join(d, fn), base)


if __name__ == '__main__':
    paths = sys.argv[1:] or sorted(all_content())
    for p in paths:
        build(p)
    print('gebaut:', len(paths), 'Seiten')
