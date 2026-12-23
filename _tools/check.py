#!/usr/bin/env python3
"""Belegt, dass Inhalte und Head-Daten beim Umbau gleich geblieben sind.

Aufruf: python3 _tools/check.py <git-ref> <pfad.html> [...]
Vergleicht je Seite den Stand <git-ref> mit der Arbeitskopie:
  HEAD  – title, description, robots, canonical, og:*, twitter:*, article:*, JSON-LD (byte-gleich)
  TEXT  – sichtbarer Text des Inhaltsbereichs (ohne Kopf/Footer), Wort fuer Wort
Exit-Code 1, wenn es Abweichungen gibt. Abweichungen werden ausgegeben.
"""
import difflib
import html
import re
import subprocess
import sys

HEAD_TAG = re.compile(
    r'<title[^>]*>.*?</title>'
    r'|<meta (?:name|property)="(?:description|robots|og:[^"]+|twitter:[^"]+|article:[^"]+)"[^>]*>'
    r'|<link rel="canonical"[^>]*>'
    r'|<script type="application/ld\+json">.*?</script>', re.S)


def head_tags(t):
    h = t[t.index('<head>'):t.index('</head>')]
    return HEAD_TAG.findall(h)


def region(t):
    if '<main id="top">' in t:
        a = t.index('<main id="top">') + len('<main id="top">')
        return t[a:t.index('</main>', a)]
    a = t.index('</header>') + len('</header>')
    return t[a:t.rindex('<footer')]


def words(fragment):
    s = re.sub(r'<(script|style|svg)\b.*?</\1>', ' ', fragment, flags=re.S)
    s = re.sub(r'<!--.*?-->', ' ', s, flags=re.S)
    s = re.sub(r'<[^>]+>', ' ', s)
    return html.unescape(s).split()


def main():
    ref, paths = sys.argv[1], sys.argv[2:]
    bad = 0
    for p in paths:
        old = subprocess.check_output(['git', 'show', '%s:%s' % (ref, p)]).decode('utf-8')
        new = open(p, encoding='utf-8').read()
        ho, hn = head_tags(old), head_tags(new)
        wo, wn = words(region(old)), words(region(new))
        msgs = []
        if ho != hn:
            msgs.append('HEAD weicht ab:\n' + '\n'.join(difflib.unified_diff(ho, hn, lineterm='', n=0)))
        if wo != wn:
            d = [l for l in difflib.unified_diff(wo, wn, lineterm='', n=3) if not l.startswith(('---', '+++'))]
            msgs.append('TEXT weicht ab:\n' + ' '.join(d))
        status = 'OK ' if not msgs else 'ABW'
        print('%s %-42s head=%d tags  text=%d Woerter' % (status, p, len(hn), len(wn)))
        for m in msgs:
            print('   ' + m.replace('\n', '\n   '))
        bad += bool(msgs)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
