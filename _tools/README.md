# _tools – Generator für corelead.org

Dieser Ordner wird **nicht ausgeliefert**: GitHub Pages baut das Repo mit Jekyll (Legacy-Build, keine `.nojekyll`),
und Jekyll kopiert Ordner, die mit `_` beginnen, nicht in die Website. Geprüft: `https://corelead.org/_tools/README.md` liefert 404.
Wird jemals eine `.nojekyll` angelegt, wäre `_tools/` öffentlich – dann den Ordner in `.gitignore` aufnehmen oder verschieben.

## Aufbau
- `content/<pfad>.html` – Quelle je Seite, in Abschnitten:
  - `<!-- head -->` Titel, description, robots, canonical, OG/Twitter, JSON-LD (wird unverändert übernommen)
  - `<!-- applinks -->` nur App-Seiten: app-eigene Links vorne im Footer
  - `<!-- main -->` der Seiteninhalt
  - `<!-- scripts -->` externe Skripte der Seite (z. B. `app-name.js`)
- `templates/` – `page.html` (Gerüst), `header.html`, `header-app.html`, `footer.html`, `og-image.html` (Quelle für `/og-image.png`)
- `site_config.py` – Apps, Banner-Bilder, aktiver Navigationspunkt
- `build.py` – erzeugt die Seiten im Repo-Root aus `content/` + `templates/`
- `migrate.py` – einmalige Übernahme alter Seiten nach `content/` (für neue Seiten nicht nötig)
- `check.py` – Beleg, dass Text und Head-Daten gegenüber einem Git-Stand gleich sind

Gestaltung liegt in `/assets/site.css`, Verhalten (Menü, Inhaltsverzeichnis) in `/assets/site.js`, Schriften in `/fonts/`.

## Ändern
1. Inhalt in `_tools/content/<pfad>.html` bearbeiten (oder Kopf/Footer in `templates/`).
2. `python3 _tools/build.py` (alle Seiten) oder `python3 _tools/build.py faq.html`.
3. Prüfen: `python3 _tools/check.py <git-tag> <pfad.html> ...` zeigt jede Text-/Head-Abweichung gegenüber dem Tag.
4. Commit und Push auf `main` – GitHub Pages veröffentlicht in 1–3 Minuten.

Ausgelieferte HTML-Dateien nie direkt bearbeiten: der nächste Build überschreibt sie.
Neue Seite: Datei in `content/` anlegen (Abschnitte wie oben), ggf. in `site_config.py` eintragen, bauen, in `sitemap.xml` aufnehmen.

## og-image.png neu erzeugen
`templates/og-image.html` mit `fonts/` und `bilder/hero.jpg` daneben über einen lokalen Server (gleiche Herkunft, sonst laden die Schriften nicht)
in 1200×630 mit Playwright als PNG aufnehmen.
