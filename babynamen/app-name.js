// App-Name der Seiten unter /babynamen/. Bei einer Umbenennung hier ändern.
// Hinweis: Fallback-Text, Titel und Meta-Angaben im HTML (für Suchmaschinen und ohne JavaScript) mit ersetzen.
const APP_NAME = 'Namensfinale';

document.querySelectorAll('[data-app-name]').forEach(el => { el.textContent = APP_NAME; });
const titleEl = document.querySelector('title[data-tpl]');
if (titleEl) document.title = titleEl.dataset.tpl.replace('{app}', APP_NAME);
