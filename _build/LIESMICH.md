# Bau-Skript der Website

Alle Seiten im Hauptordner werden aus diesen Dateien erzeugt:

    python3 _build/build.py . /tmp/vorschau

- `landing_main.html`: Inhalt der Startseite
- `prices.js`: Ankaufpreise je Karte nach Kategorie (seit 22.12.2026)
- `datenschutz.html`: Text der Datenschutzerklärung
- `glass.css`: Glas-Optik (Kopfzeile, Karten, Knöpfe, Farbflächen), wird an das CSS aller Ankaufseiten angehängt
- `turniere.py` und `turniere.css`: Turnierseite. Termine und Stand der Season stehen oben in `SEASON`. Die Ebenen `bilder/spieltisch-*.webp` kommen aus `quelle-bilder/spieltisch.js` und `spieltisch-ebenen.js`.
- `build.py`: Unterseiten (Ankauf, Danke, Versand, Ablauf, Impressum, Datenschutz) und gemeinsames Design
- `seiten.py`: Seiten für die Google-Suche (Saarland, Einzelkarten, Ratgeber). `ABHOLORTE` oben nennt die Beispielorte.

Zweiter Ordner im Aufruf immer ein anderer als `.`, sonst fehlt der Startseite der Dokumentkopf.

Einstellungen in `build.py`:

- `GSC_CODE`: Bestätigung der Google Search Console
- `GOOGLE_PROFIL_URL`: Link zum Google-Unternehmensprofil. Erst damit erscheinen die Google-Rezensionen auf der Startseite.
- Echte Fotos liegen in `fotos/` (ohne Standortdaten, etwa 1.500 px breit): `pokemon-karten-sortiert.jpg` (Saarland-Seite), `ex-und-v-karten.jpg` (Einzelkarten-Seite), `bulk-auf-der-waage.jpg` (Bulk-Seite). Fehlt eine Datei, lässt der Build das Foto weg.
- `sitemap.xml` und `robots.txt` entstehen automatisch. Seiten mit `noindex=True` stehen nicht darin.

Schriften liegen in `fonts/` (Rubik für Überschriften, Text und Zahlen, SIL Open Font License). Ordner mit `_` am Anfang veröffentlicht GitHub Pages nicht.
