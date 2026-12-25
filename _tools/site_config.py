# Gemeinsame Konfiguration fuer build.py und migrate.py
APPS = {
    # slug: (Anzeigename-Markup, hat support/, Fristenfuchs-Akzent)
    'stille':       ('Stille', False),
    'fristenfuchs': ('Fristenfuchs', True),
    'neustart31':   ('Neustart 31', False),
    'spar52':       ('Spar 52', False),
    'kauffrei':     ('Kauffrei', True),
    'schulkind':    ('Bald Schulkind', True),
    'babynamen':    ('<span data-app-name>Namensfinale</span>', True),
    'tiermappe':    ('<span data-app-name>Tiermappe</span>', True),
    'eingeloest':   ('<span data-app-name>Eingelöst</span>', True),
    'crazytoast':   ('<span data-app-name>Crazy Toast</span>', True),
}

# Zweisprachige Seiten: Pfad -> (Sprache, Pfad der anderen Fassung)
LANG = {
    'crazytoast/index.html':                ('de', 'crazytoast/en/support/index.html'),
    'crazytoast/support/index.html':        ('de', 'crazytoast/en/support/index.html'),
    'crazytoast/datenschutz/index.html':    ('de', 'crazytoast/en/privacy/index.html'),
    'crazytoast/en/support/index.html':     ('en', 'crazytoast/support/index.html'),
    'crazytoast/en/privacy/index.html':     ('en', 'crazytoast/datenschutz/index.html'),
}


def lang_of(path):
    return LANG.get(path, ('de', None))

# Banner je Seite (nur fuer Seiten, deren alter Kopfbereich in ein Banner uebernommen wird)
BANNER = {
    'interim-it-leitung.html': 'bilder/leistung-interim.jpg',
    'it-bestandsaufnahme.html': 'bilder/leistung-bestandsaufnahme-v2.jpg',
    'informationssicherheit.html': 'bilder/leistung-security-v2.jpg',
    'ueber-uns.html': 'bilder/erfahrung.jpg',
}
DEFAULT_BANNER = 'bilder/hero.jpg'
IMG_SIZE = {
    'bilder/hero.jpg': (1600, 685),
    'bilder/leistung-interim.jpg': (1024, 1536),
    'bilder/leistung-bestandsaufnahme-v2.jpg': (1200, 1600),
    'bilder/leistung-security-v2.jpg': (1200, 1600),
    'bilder/erfahrung.jpg': (1122, 1402),
}

# Aktiver Navigationspunkt
ACTIVE = {
    'interim-it-leitung.html': 'interim',
    'it-bestandsaufnahme.html': 'bestand',
    'informationssicherheit.html': 'security',
    'ueber-uns.html': 'ueber',
    'kontakt.html': 'kontakt',
}


def app_of(path):
    first = path.split('/')[0]
    return first if first in APPS else None


def kind_of(path):
    if path == 'index.html':
        return 'home'
    if path in ('impressum.html', 'datenschutz.html'):
        return 'legal'
    if app_of(path):
        return 'app'
    if path.startswith('blog/') and path != 'blog/index.html':
        return 'article'
    return 'page'


def active_of(path):
    if path.startswith('blog/'):
        return 'blog'
    return ACTIVE.get(path, '')
