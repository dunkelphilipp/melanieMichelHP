# Projekt-Handbuch — melaniemichel.ch

Dieses Dokument ist die Übergabe. Es beschreibt, was die Website ist, wie sie
aufgebaut ist, was bisher gemacht wurde und welche Regeln gelten. Es richtet
sich an zwei Leserinnen: an **Melanie**, die hier mit Claude Code weiterbaut,
und an **Claude Code selbst**, das dieses Dokument zu Beginn jeder Sitzung
lesen soll.

Stand: Dezember 2026 — zuletzt ergänzt: Arbeitsweise und Vorschaudateien.

> **Übergabe:** Ab hier wird aus einem **anderen Claude-Konto** weitergebaut.
> Dieses Konto kennt die bisherige Unterhaltung **nicht** — es kennt nur dieses
> Repository und dieses Dokument. Alles, was nicht hier steht, ist weg. Das ist
> der Grund für die Regel im nächsten Abschnitt, und sie ist ab jetzt nicht
> mehr nur Ordnung, sondern die einzige Überlieferung.

---

## 📝 Dieses Dokument lebt mit

**Das hier ist kein Schnappschuss, sondern das laufende Gedächtnis des
Projekts.** Es wird während des ganzen Umbaus weitergeschrieben.

**Regel:** Wer etwas Neues herausfindet oder entscheidet, trägt es hier ein —
im selben Arbeitsschritt, nicht später. Das gilt für:

- **jeden gebauten Abschnitt**: was entstanden ist und warum so;
- **jede Entscheidung**, die man später hinterfragen könnte, mitsamt Begründung
  (sonst wird sie irgendwann ahnungslos wieder umgedreht);
- **jede neue Konvention**: Ordner, Namensmuster, Bildgrössen;
- **jede Stolperfalle**, über die jemand gestolpert ist — einmal reicht;
- **jeden offenen Punkt**, der auffällt, auch wenn er gerade nicht dran ist;
- **jede erledigte Aufgabe**: abhaken statt stehen lassen.

Für Claude Code ist das verbindlich: **ein Arbeitsschritt gilt erst als fertig,
wenn dieses Dokument den neuen Stand zeigt.** Lieber ein Satz zu viel als eine
Entscheidung, deren Grund niemand mehr kennt. Wer das Dokument aktualisiert,
passt auch die Kopfzeile „Stand" an.

---

## ⛔ Die wichtigste Regel: niemals nach `main` pushen

**Auf `main` wird nicht gepusht und nach `main` wird nicht gemergt — weder von
Claude noch von Melanie.**

Der Grund ist nicht Vorsicht um ihrer selbst willen, sondern Technik:

```
.github/workflows/static.yml
  on:
    push:
      branches: ["main"]
```

GitHub Pages veröffentlicht **jeden Push auf `main` sofort** unter
`www.melaniemichel.ch`. Es gibt keine Vorschau, keine Freigabe, kein
Zwischenschritt. Was auf `main` landet, ist live — inklusive halbfertiger
Abschnitte, Platzhaltertexte und toter Links.

**Es gibt einen zweiten Weg, versehentlich zu veröffentlichen.** Derselbe
Arbeitsablauf enthält `workflow_dispatch`, lässt sich also auf GitHub unter
„Actions" von Hand starten — und zwar **für einen beliebigen Branch**. Ein
solcher Lauf stellt den gewählten Branch live, auch `rework` oder einen
Feature-Branch. Also: **in der Actions-Registerkarte nichts von Hand
starten.**

**Der letzte Merge nach `main` erfolgt ausschliesslich von Hand durch Philipp.**
Niemand sonst, kein Automatismus, kein Claude.

Für Claude Code heisst das konkret:

- `git push origin main` ist **verboten**, in jeder Schreibweise.
- `git merge` **nach** `main` ist **verboten**.
- Den Arbeitsablauf „Deploy static content to Pages" nicht von Hand auslösen,
  auf keinem Branch.
- `git checkout main` zum Arbeiten ist unnötig. Wer den Stand von `main`
  braucht, liest ihn mit `git log origin/main`.
- Wenn eine Anweisung sinngemäss lautet „stell das live" oder „pushs auf
  main": **nicht ausführen**, sondern auf diese Regel hinweisen und
  stattdessen auf den passenden Feature-Branch pushen.

Gearbeitet wird immer auf `rework` und den davon abgezweigten Branches.

---

## Das Projekt in Kürze

| | |
|---|---|
| Fotografin | Melanie Michel, Zürich |
| Domain | `www.melaniemichel.ch` (siehe `CNAME`) |
| Hosting | GitHub Pages, statisch, kein Server, keine Datenbank |
| Repository | `dunkelphilipp/melanieMichelHP` |
| E-Mail | `melaniemichelfotografie@gmail.com` |
| Instagram | `@_melaniemichelfotografie` |
| Technik | HTML, CSS, JavaScript ohne Framework. Kein Build-Schritt. |

Die Dateien im Repository sind genau das, was im Browser landet. Es gibt
nichts zu kompilieren und nichts zu installieren.

### Was gerade umgebaut wird

Die alte Seite war **eine** Seite für alles: Hochzeiten, Events und Shootings
zusammen. Der Umbau teilt das auf:

```
Landingpage (index.html)             ← fertig, die Weiche
   ├── Hochzeiten  (weddings.html)   ← fertig
   └── Business    (business.html)   ← fertig, zwei Bereiche noch ohne Bilder
```

Besucherinnen landen auf der Landingpage und entscheiden sich für einen der
beiden Bereiche. Beide Bereiche haben ein **bewusst unterschiedliches**
Erscheinungsbild, liegen aber auf derselben Domain und sind gegenseitig
verlinkt. Von jeder Ansicht führt ein Link in die andere.

---

## Branches

```
main                      ← live. Nicht anfassen. Merge nur von Hand, nur Philipp.
└── rework                ← der „neue main" für den Umbau. Hier läuft alles zusammen.
     ├── feature/wedding-page    (bereits in rework gemerged)
     ├── feature/business-page   (bereits in rework gemerged)
     └── feature/...             ← jede neue Arbeit bekommt einen eigenen Branch
```

**Ablauf für jede neue Aufgabe:**

```bash
git checkout rework
git pull origin rework
git checkout -b feature/sprechender-name
# ... arbeiten, committen ...
git push -u origin feature/sprechender-name
```

Nach jeder Umsetzung fragt Claude: **„Ist das Feature abgeschlossen?"** Erst
wenn Melanie „Ja" sagt, wird der Feature-Branch nach `rework` gemerged. Bis
dahin bleibt alles im Feature-Branch:

```bash
git checkout rework
git merge --no-ff feature/sprechender-name
git push origin rework
```

Nach `main` geht erst ganz am Schluss etwas, und zwar von Hand durch Philipp.

---

## Was bisher gemacht wurde

Chronologisch, mit den Entscheidungen, die dahinterstehen.

### 1. `rework`-Branch angelegt

Abzweig von `main`. Dient als Sammelpunkt für den gesamten Umbau, damit `main`
und damit die Live-Seite während der ganzen Arbeit unberührt bleibt.

### 2. Hochzeits-Ansicht (`weddings.html`)

Eigene Seite im Stil einer hellen Papier-Gestaltung.

> **Zu den Design-Entwürfen:** Die Gestaltung folgt drei HTML-Entwürfen, die
> zu Beginn als Vorlage geliefert wurden (eine Landingpage, eine Hochzeits- und
> eine Business-Fassung). Diese Entwürfe liegen **nicht im Repository** — sie
> waren Anschauungsmaterial, keine Bausteine. Übernommen wurden Farbwelt,
> Typografie und Verhalten, nicht der Code: die Entwürfe laden Tailwind und
> Google Fonts über fremde Server, was hier bewusst nicht gemacht wird.

- **Portfolio als Kontaktbogen**: alle 15 vorhandenen Hochzeitsbilder in einem
  Raster. Im Raster liegen die kleinen Vorschaubilder (je ca. 25 KB), die volle
  Auflösung wird erst beim Anklicken in der Lightbox geladen.
- **Querformate belegen zwei Rasterspalten (8:5), Hochformate eine (4:5).** Die
  Vorlage benutzt ein 1:1-Raster; das hätte jedem Hochformat rund ein Drittel
  weggeschnitten, bei Hochzeitsbildern oft Köpfe oder Füsse.
- **Lightbox** mit Tastatur, Pfeiltasten, Wischgesten; der Fokus kehrt beim
  Schliessen auf das Bild zurück, von dem aus geöffnet wurde.
- Später: Bildnummern unter den Bildern wieder entfernt, die Fettstift-Ovale
  („select"-Markierungen) entfernt.

### 3. Eigener Cursor

Auf Geräten mit Maus wird der System-Cursor vollständig ersetzt:

- Ein weisser Kreis mit `mix-blend-mode: difference`. Weiss ergibt
  `255 − Wert`, also das **echte Negativ** von allem darunter — Text wie Bild.
  (Mit einem dunklen Kreis bliebe der Effekt praktisch unsichtbar; das war ein
  Fehler in der ersten Fassung.)
- **Keine Hand und kein Textbalken** über Links, Knöpfen und Eingabefeldern.
  `body { cursor: none }` allein genügt dafür nicht: die Browser setzen
  `cursor: pointer` direkt auf `a` und `button`, was die Vererbung übersteuert.
  Es braucht eine eigene Regel für diese Elemente.
- Über klickbaren Dingen wächst der Kreis.
- In der Vollbildansicht wandert das Cursor-Element **in den Dialog hinein**.
  Ein mit `showModal()` geöffnetes `<dialog>` liegt in der sogenannten
  Top-Layer und zeichnet über allem anderen, unabhängig von `z-index` — der
  Cursor wäre sonst unsichtbar.
- Auf Touchgeräten ist der eigene Cursor abgeschaltet.

### 4. Zweisprachigkeit Deutsch / Englisch

**Beide Sprachen sind ab jetzt Standard für alles, was im Umbau entsteht.**

Wie es funktioniert, steht weiter unten unter „Zweisprachigkeit".

### 5. Business-Ansicht (`business.html`)

Eigene Seite im dunklen, kontrastreichen Stil — das bewusste Gegenstück zur
hellen Hochzeits-Ansicht. Geteilt werden nur die
Schrift, der Akzentton und die Sprachmechanik.

- **Archiv mit vier Bereichen**: Events & Kultur (6 Bilder), Portrait & Shooting
  (8 Bilder) sowie zwei **reservierte Flächen** für Business & Branding und für
  Journalismus. Die reservierten Flächen sind gestrichelt umrandet und mit
  „Bilder folgen" beschriftet.
- Ein Klick auf einen gefüllten Bereich öffnet die ganze Strecke in einer hellen
  Projektansicht, die von unten hereinfährt.
- **Keine Hochzeitsbilder auf dieser Seite.** Das wurde geprüft: die Seite lädt
  18 Bilder, kein einziges davon aus `weddingGal`. Achtung,
  `img/frontpage/frontpage.webp` zeigt einen **Brautstrauss** und gehört
  deshalb nicht hierher.
- **Über mich** nutzt Melanies echte Biografie aus `index.html` (Zürcher
  Oberland, MAZ bis Sommer 2027, ZHAW, betreutes Wohnen).
- Statt des Masonry-Rasters der Vorlage ein **2×2-Raster**: bei genau vier
  gleichwertigen Bereichen verteilen Spalten nach Höhe und lassen eine Kachel
  allein stehen.

### 6. Animierter Halbton-Hintergrund

Hinter der Business-Ansicht liegt das animierte Halbton-GIF aus den
Design-Entwürfen (`img/background/halftone.gif`, 540×540, 50 Bilder, 2,5 s
Schleife, 1,9 MB).

- Wer `prefers-reduced-motion` gesetzt hat, bekommt ein Einzelbild
  (`img/background/halftone-static.webp`, 87 KB) statt einer endlos laufenden Animation.
  Das Vorladen des GIF ist an dieselbe Bedingung gekoppelt, damit diese Gruppe
  87 KB statt 1934 KB lädt.
- **Das ist ausdrücklich ein Prototyp.** Der Hintergrund wird im Lauf des
  Projekts ersetzt; er zeigt im Moment nur, wie ein bewegter Hintergrund
  wirkt. In jedem Einzelbild steht unten rechts ein fremdes Wasserzeichen
  („LIGHT PROCESSES"), bei hochkantnahen Fenstern ist es sichtbar. Das ist
  **für den Prototyp bewusst in Kauf genommen** und muss vor einer
  Veröffentlichung ersetzt sein.

### 7. Landingpage (`index.html`)

Die Weiche zwischen den beiden Bereichen — und die Seite, die die alte
Startseite **ersetzt** hat. Ihre Inhalte waren vorher schon verteilt worden:
Hochzeitsbilder in die Hochzeits-Ansicht, Events und Shootings in die
Business-Ansicht, die Biografie ins „Über mich" dort.

- Zwei Hälften über den ganzen Bildschirm, beide zuerst grau und unter dem
  Halbtonraster. **Die Hälfte, der man sich zuwendet, wird scharf, bunt und
  breiter**, die andere weicht zurück. Die Entscheidung wird sichtbar, bevor
  sie getroffen ist.
- Auf schmalen Geräten stapeln sich die Hälften. Dort gibt es kein Hover,
  deshalb sind die Bilder von Anfang an weniger stark verfremdet — sonst sähe
  man nur zwei graue Flächen.
- Eigene Bilder in `img/landing/`, auf die Fläche zugeschnitten (siehe
  „Bilder"). Die Originale wären mit 286 KB und 692 KB zu schwer für die erste
  Seite, die jemand sieht.
- Die Seite zeigt bewusst fast keinen Text. Für Suchmaschinen und Screenreader
  gibt es deshalb eine unsichtbare `<h1>` und eine ordentliche
  Meta-Beschreibung.
- Fusszeile mit Impressum und Datenschutz — die müssen von jeder Seite aus
  erreichbar sein.
- Der Cookie-Hinweis steht meist hier, weil es die erste Seite ist. Seine Höhe
  wird gemessen und als `--banner-h` weitergegeben, sonst läge „Eintreten"
  genau darunter. Auf breiten Schirmen bekommt der Textblock jeder Hälfte den
  Zuschlag (die Hälften sind bildschirmhoch), auf schmalen das Seitenende (dort
  stapeln sie sich und die Seite scrollt) — sonst klebte der Text weit über dem
  unteren Rand.

**Mitgeändert:** `impressum.html` und `datenschutz.html` hatten ein Menü mit
`index.html#about`, `#offers`, `#gallery`, `#ready`. Diese Abschnitte gibt es
auf der neuen Startseite nicht mehr; das Menü zeigt jetzt auf Start,
Hochzeiten und Business.

#### Zwei Fehler aus der Vorlage, die hier behoben sind

Beide betreffen das Wachsen der Hälften. Wer die Stellen anfasst, sollte sie
kennen:

1. **`flex: 1 1 50%` macht `flex-grow` wirkungslos.** `flex-grow` verteilt nur
   *freien* Raum. Bei zwei Basen von je 50 % ist nichts frei, also passiert
   nichts. Richtig ist `flex: 1 1 0%` — dann ist die ganze Breite frei und die
   Wachstumswerte greifen.
2. **`.split:hover .panel` schlägt `.panel:hover`.** Drei Klassen gegen zwei.
   Beim Überfahren einer Hälfte ist auch `.split` überfahren, also bekamen
   *beide* Hälften den kleineren Wert und es bewegte sich nichts. Die
   Hover-Regel muss mindestens gleich genau sein: `.split:hover .panel:hover`.

In der Vorlage war die Bewegung deshalb nie zu sehen.

### 8. Kapitel „Angebote" in der Hochzeits-Ansicht

Eigener Menüpunkt und eigenes Kapitel (`#angebote`) zwischen „Bilder" und dem
Halbton-Band. Quelle ist Melanies **Preisliste Hochzeit 2027** (gültig ab
1. Januar 2027).

- Aufgelistet sind die vier Pakete Mini, Classic, Premium und Deluxe mit
  Dauer, Anzahl Fotos und Beschreibung, **auf Melanies Wunsch ohne Preise**.
  Nur der Satz am Anfang nennt den Einstiegspreis: „Hochzeitspakete ab
  CHF 1200" (Paket Mini). Die übrigen Preise gehören nicht auf die Seite.
- Zeilen statt vier Spalten, weil „Hochzeitsreportage" als ein Wort eine
  schmale Spalte sprengt.
- Die deutschen Beschreibungen stammen aus der Preisliste, die englischen sind
  Übersetzungen davon.
- Bei einer neuen Preisliste: `weddings.html` und `angebote.*` in
  `js/i18n.weddings.js` anpassen, in beiden Sprachen.

---

## Aufbau der Dateien

```
index.html            Landingpage — die Weiche
weddings.html         Hochzeits-Ansicht
business.html         Business-Ansicht
impressum.html        nur das Menü angepasst
datenschutz.html      nur das Menü angepasst

css/landing.css       nur Landingpage
css/weddings.css      nur Hochzeits-Ansicht
css/business.css      nur Business-Ansicht
css/styles.css        Rest der alten Seite — siehe unten

js/landing.js         nur Landingpage
js/weddings.js        nur Hochzeits-Ansicht
js/business.js        nur Business-Ansicht
js/app.js             Rest der alten Seite — siehe unten

js/i18n.js            die Sprachmechanik (enthält selbst keine Texte)
js/i18n.common.js     Texte, die auf allen Seiten gleich sind
js/i18n.landing.js    Texte der Landingpage
js/i18n.weddings.js   Texte der Hochzeits-Ansicht
js/i18n.business.js   Texte der Business-Ansicht

fonts/                Inter, selbst gehostet, plus die Lizenz (SIL OFL)
img/                  alle Bilder
tools/vorschau.py     baut Vorschaudateien für den Chat
.github/workflows/static.yml   die Veröffentlichung nach main
```

**Jede Ansicht hat ihr eigenes CSS und JS.** Das ist Absicht: so kann an der
einen Ansicht gearbeitet werden, ohne die anderen zu gefährden.

`css/styles.css` und `js/app.js` gehörten zur alten Startseite. Seit die
Landingpage steht, benutzt sie **niemand mehr** — `impressum.html` und
`datenschutz.html` binden `styles.css` allerdings noch ein, also bleiben beide
Dateien vorerst liegen. Nicht anfassen, solange die beiden Rechtsseiten nicht
überarbeitet sind.

---

## Zweisprachigkeit

### Wie es funktioniert

- **Deutsch steht direkt im HTML.** Deutschsprachige Besucherinnen sehen sofort
  den richtigen Text, ohne auf JavaScript zu warten, und Suchmaschinen finden
  die deutsche Fassung auch ohne Rendering.
- Englisch wird zur Laufzeit eingesetzt, über `?lang=en` in der Adresse.
- Die Sprache wird **vor dem ersten Zeichnen** bestimmt, durch ein kleines
  Skript im `<head>`. Reihenfolge: `?lang=` in der Adresse → gespeicherte Wahl →
  Browsersprache → Deutsch.
- Nur für Englisch wird der Inhalt für einen Augenblick verborgen, damit kein
  deutscher Text aufblitzt. Ein Timeout gibt ihn notfalls trotzdem frei. **Ohne
  JavaScript greift die Regel nie**, die deutsche Fassung bleibt also immer
  sichtbar.
- Der Umschalter DE/EN steht in der Navigation. Umgeschaltet wird ohne Neuladen.

### Wie man Text übersetzbar macht

Im HTML wird die Stelle ausgezeichnet, der deutsche Text bleibt als Grundlage
stehen:

```html
<h3 data-i18n="haltung.1.h3">Du wirst nicht gestellt</h3>
```

Weitere Varianten:

| Auszeichnung | wirkt auf |
|---|---|
| `data-i18n="key"` | den Textinhalt |
| `data-i18n-html="key"` | den Textinhalt **mit** `<br>` (nur für eigene Texte) |
| `data-i18n-placeholder="key"` | `placeholder` von Eingabefeldern |
| `data-i18n-alt="key"` | `alt` von Bildern |
| `data-i18n-aria-label="key"` | `aria-label` |
| `data-i18n-content="key"` | `content` von Meta-Tags |
| `data-i18n-title="key"` | `title` |

Dann in der passenden Textdatei (`js/i18n.weddings.js` oder
`js/i18n.business.js`) **in beiden Sprachen** eintragen:

```js
de: { 'haltung.1.h3': 'Du wirst nicht gestellt' },
en: { 'haltung.1.h3': 'You are not posed' }
```

Übersetzt werden auch Seitentitel, Meta-Beschreibung, Open Graph,
Bildbeschreibungen, Platzhalter und die Betreffzeile der Anfrage-E-Mail.

### Eine neue Seite zweisprachig machen

1. `js/i18n.common.js`, die eigene Textdatei und `js/i18n.js` einbinden —
   **in dieser Reihenfolge**, alle mit `defer`.
2. Das Sprach-Skript aus dem `<head>` von `weddings.html` übernehmen.
3. Den Umschalter aus der Navigation übernehmen.
4. `.i18n-pending body { visibility: hidden; }` ins Stylesheet.

---

## Bilder

```
img/portfolio/wedding/weddingGal/     Hochzeit1..15  + Hochzeit1-thumb..15
img/portfolio/event/eventGal/         Event1..6      + Event1-thumb..6
img/portfolio/shooting/shootingGal/   Shooting1..8   + Shooting1-thumb..8
img/selfportrait/selfportrait.webp    Portrait von Melanie
img/background/                       Halbton-GIF plus Einzelbild
img/landing/                          die zwei Bilder der Startseite
img/frontpage/frontpage.webp          Brautstrauss — gehört zur Hochzeits-Seite
```

**Namensregel:** zu jedem Bild `Name.webp` gehört ein `Name-thumb.webp`.
Die Vorschaubilder sind 600 px breit, die vollen rund 2500 px. Im Raster wird
immer das Vorschaubild geladen, die volle Auflösung erst in der Lightbox oder
der Projektansicht. Das hält die Seite schnell.

**Ausnahme `img/landing/`:** Die Startseite zeigt zwei Bildflächen über den
ganzen Bildschirm. Dafür ist das Vorschaubild zu klein und das Original zu
schwer, deshalb liegen dort zugeschnittene Zwischengrössen (1400 px bzw.
2000 px breit, WebP, Qualität 80, zusammen rund 435 KB statt 978 KB). Wer die
Bilder der Startseite austauscht, erzeugt die neue Fassung nach demselben
Muster — nicht einfach das Original verlinken.

**Neue Bilder hinzufügen:** Datei und Vorschaubild nach demselben Muster
ablegen, dann in der jeweiligen Seite eintragen. Für die Business-Ansicht steht
in `js/business.js` unter `PROJECTS` ein vorbereiteter, auskommentierter Block
für Business und Journalismus; in `business.html` steht als Kommentar Schritt
für Schritt, wie aus einer reservierten Fläche eine richtige Kachel wird.

**Alt-Texte beschreiben, was zu sehen ist** — nicht „Bild 3". Sie stehen in den
i18n-Dateien und müssen in beiden Sprachen gepflegt werden.

---

## Wiederkehrende Entscheidungen

Diese Punkte wurden bewusst so entschieden. Wer sie ändert, sollte den Grund
kennen.

### Keine fremden Server

Die Seiten laden **nichts** von Dritten: keine Schriften von Google, kein
Tailwind über ein CDN, keine Analyse-Werkzeuge. Inter liegt selbst im
Repository unter `fonts/`.

Der Grund ist nicht nur Geschwindigkeit: Google Fonts überträgt die IP jeder
Besucherin in die USA. Die Datenschutzerklärung nennt als Dritten
**ausschliesslich Instagram**, und der Cookie-Hinweis verspricht ausdrücklich
keine Drittanbieter-Tools. Eine eingebundene CDN würde beidem widersprechen.

Die Content-Security-Policy in jeder Seite erlaubt deshalb nur `'self'`. Wer
etwas Externes einbindet, muss sie ändern — und sollte vorher zweimal
überlegen.

### Formulare schreiben eine E-Mail

GitHub Pages ist statisch, es gibt keinen Server, der eine Anfrage annehmen
könnte. Die Formulare bauen deshalb per JavaScript eine fertige E-Mail im
Mailprogramm der Besucherin. Ein Formular, das nur so tut, als ob es sendet,
würde echte Anfragen verlieren.

Wenn später ein richtiges Formular gewünscht ist, braucht es einen Dienst wie
Formspree — und einen Eintrag in der Datenschutzerklärung.

### Nichts erfinden

In beiden Ansichten stehen **Platzhalter** statt erfundener Angaben:

- **Kundenstimmen** sind als Platzhalter gekennzeichnet. Erfundene Bewertungen
  auf einer gewerblichen Seite sind rechtlich heikel. Sie müssen durch echte
  Rückmeldungen ersetzt (mit Einverständnis) oder die Abschnitte entfernt
  werden.
- **Preise**: Für Hochzeiten ist der Einstiegspreis bestätigt (2 Stunden ab
  CHF 900) und steht in der FAQ. Für die Business-Ansicht gibt es noch keine
  Zahl; dort ist im Quelltext mit `TODO` markiert, wo sie hingehört. **Zahlen
  kommen von Melanie, nicht aus der Schätzung.**
- **Lieferfristen** sind ohne feste Wochenangabe formuliert.

Dieselbe Regel gilt weiter: Claude soll keine Zahlen, Fristen, Referenzen oder
Zitate erfinden, sondern die Stelle markieren und nachfragen.

### Barrierefreiheit

- Jedes Bild hat einen beschreibenden Alt-Text.
- Die Lightbox und die Projektansicht sind `<dialog>`-Elemente: Fokusfalle und
  Escape kommen damit vom Browser.
- Der Fokus kehrt nach dem Schliessen dorthin zurück, wo er herkam.
- `prefers-reduced-motion` schaltet Bewegung ab, inklusive des animierten
  Hintergrunds.
- Die Navigation ist auf schmalen Geräten über ein Menü erreichbar: Business
  unter 880 px, Hochzeiten unter 960 px (sechs Menüpunkte brauchen mehr Platz).

---

## Vorschau aus dem Chat

Melanie möchte den Stand eines Branches ansehen, ohne im Terminal den Branch zu
wechseln. Dieses Werkzeug baut je Seite **eine einzelne HTML-Datei**, in der
Gestaltung, Skripte, Schriften und Bilder schon enthalten sind. Sie lässt sich
per Doppelklick öffnen:

```bash
python3 tools/vorschau.py ZIELORDNER                  # Start, Hochzeiten, Business
python3 tools/vorschau.py ZIELORDNER weddings.html    # nur eine Seite
```

- Die Dateien sind 6 bis 9 MB gross und gehören **nicht** ins Repository.
- Links zwischen den Seiten funktionieren, wenn die Dateien unter ihrem
  Originalnamen im selben Ordner liegen. Impressum und Datenschutz sind nicht
  dabei.
- Bilder, deren Pfad erst im Skript entsteht, findet das Werkzeug über
  `data-full` und über `src: base + '...'` in `js/business.js`. Wer dieses
  Muster ändert, muss `tools/vorschau.py` anpassen.

## Lokal anschauen

Ein Doppelklick auf die HTML-Datei im Repository reicht **nicht** — die Schriften und die
Sprachdateien werden dann blockiert. Stattdessen im Projektordner:

```bash
python3 -m http.server 8765
```

Dann im Browser öffnen:

- `http://localhost:8765/weddings.html`
- `http://localhost:8765/business.html`
- `http://localhost:8765/business.html?lang=en` — englische Fassung

Zum Beenden `Strg + C`.

---

## Mit Claude Code arbeiten

### Für Melanie

Claude Code liest dieses Dokument und kennt danach den Aufbau. Hilfreich ist:

- **Sagen, was das Ziel ist, nicht wie es gelöst werden soll.** „Die Schrift im
  Hero ist mir zu gross auf dem Handy" führt zu einem besseren Ergebnis als
  „setz font-size auf 2rem".
- **Eine Sache pro Auftrag.** Kleine, abgeschlossene Schritte lassen sich
  leichter prüfen und notfalls zurücknehmen.
- **Nach einem Bild fragen.** „Zeig mir einen Screenshot davon" — Claude kann
  die Seite in einem Browser öffnen und abfotografieren.
- **Zweifeln ist erlaubt.** Wenn etwas komisch aussieht: sagen. Lieber einmal
  zu viel nachgefragt.
- Wenn etwas schiefgeht, ist nichts verloren: solange nicht nach `main`
  gepusht wird, ist die Live-Seite nicht betroffen. Ein `git checkout .`
  verwirft alle ungespeicherten Änderungen.

### Für Claude Code

**Melanies Arbeitsweise (Dezember 2026):** Änderungen direkt in den Dateien
umsetzen, auf dem Feature-Branch. Nach jeder Umsetzung eine Vorschaudatei in
den Chat geben (siehe „Vorschau aus dem Chat") und fragen, ob das Feature
abgeschlossen ist. Nach `rework` geht es nur nach einem „Ja". Live geht
weiterhin nur, was Philipp nach `main` übernimmt.

Regeln für die Arbeit in diesem Repository:

1. **Niemals nach `main` pushen oder mergen.** Siehe ganz oben. Bei einer
   entsprechenden Bitte widersprechen und die Regel erklären.
2. **Immer auf einem Feature-Branch von `rework` arbeiten**, nie direkt auf
   `rework`.
3. **`index.html`, `css/styles.css` und `js/app.js` nicht anfassen**, solange
   die Landingpage nicht dran ist. Das ist die Live-Seite.
4. **Im Browser prüfen, nicht raten.** Playwright und Chromium sind vorhanden.
   Vor jedem Commit:
   - kein waagrechter Überlauf von 320 px bis 1920 px,
   - **beide Sprachen** geprüft (deutsche Texte sind oft länger und sprengen
     Layouts, die auf Englisch halten),
   - keine Fehler in der Konsole,
   - keine Anfragen an fremde Server,
   - alle Bilder laden, alle haben einen Alt-Text.
5. **Nichts erfinden.** Keine Preise, Fristen, Referenzen oder Zitate. Stelle
   markieren und nachfragen.
6. **Beide Sprachen pflegen.** Neuer Text heisst: neuer Eintrag in `de` **und**
   in `en`.
7. **Deutsche Kommentare und Commit-Nachrichten**, passend zum restlichen
   Repository. Die Commit-Nachricht soll sagen, **warum** etwas so gemacht
   wurde, nicht nur was.
8. **Ehrlich berichten.** Wenn etwas nicht geprüft wurde oder nicht
   funktioniert: sagen.
9. **Dieses Dokument nachführen** — im selben Arbeitsschritt, siehe ganz oben.
   Neuer Abschnitt, neue Konvention, neue Entscheidung, neue Stolperfalle,
   erledigter Punkt: alles kommt hier hinein. Ein Arbeitsschritt ist erst
   fertig, wenn das Dokument stimmt.

---

## Offene Punkte

### Als Nächstes

- [x] ~~**Landingpage** (`index.html`)~~ — steht.
- [ ] **Bilder für Business & Branding und für Journalismus**. Die Flächen sind
      reserviert, die Anleitung steht in `business.html`.
- [ ] **`impressum.html` und `datenschutz.html` überarbeiten.** Beide hängen
      noch am Erscheinungsbild der alten Seite (`css/styles.css`, `js/app.js`)
      und sind einsprachig. Sobald sie auf das neue Erscheinungsbild umgestellt
      sind, können `styles.css` und `app.js` weg.
- [ ] **Hero-Zitat der alten Startseite ist heimatlos geworden:** „Zwischentöne
      erfassen, innere und äussere Welten in Einklang bringen — schlicht und
      natürlich neue Perspektiven eröffnen." Es steht auf keiner neuen Seite.
      Zu schade zum Wegwerfen — wohin damit?

### Geplant: Galerie nach Projekten statt nach Einzelbildern

**Das ist der nächste grössere Umbau.** Er betrifft vor allem die
Hochzeits-Ansicht.

**Heute** zeigt `weddings.html` einen Kontaktbogen aus 15 Einzelbildern. Die
stammen aus verschiedenen Hochzeiten, stehen aber alle gleichwertig
nebeneinander — man sieht nicht, was zusammengehört.

**Künftig** soll die Galerie nach Projekten geordnet sein:

- Die Übersicht zeigt **pro Projekt genau ein Bild** — das Titelbild dieser
  Hochzeit.
- Ein Klick darauf öffnet die **Strecke dieses Projekts mit rund 10 Bildern**.
- Die Darstellung der geöffneten Strecke orientiert sich an der
  **Projektansicht der Business-Ansicht**: heller Grund, von unten
  hereinfahrend, versetztes Raster, Bilder blenden beim Scrollen nacheinander
  ein. Nur eben je Projekt statt je Themenbereich.

**Das meiste davon existiert schon.** Die Business-Ansicht macht genau das,
nur auf Themenbereiche statt auf einzelne Hochzeiten bezogen:

| Was | Wo | Bemerkung |
|---|---|---|
| Daten der Strecken | `js/business.js`, `PROJECTS` | Muster zum Übernehmen |
| Ansicht und Mechanik | `js/business.js`, `initProjects()` | `<dialog>`, Staffelung, Cursor, Sprachwechsel |
| Gestaltung | `css/business.css`, Abschnitt „Projekt-Ansicht" | hell, versetztes 12-Spalten-Raster |
| Kacheln der Übersicht | `business.html`, `.archive` | 2×2-Raster, Titelbild plus Beschriftung |

**Wichtig:** Die Hochzeits-Ansicht ist hell gestaltet, die Business-Ansicht
dunkel. Die Mechanik lässt sich übernehmen, die **Farben und Typografie
jedoch nicht** — sie müssen in die Papier-Welt von `css/weddings.css` übersetzt
werden. Sonst fällt die Trennung der beiden Bereiche in sich zusammen.

#### Was dafür zuerst geklärt sein muss

- **Die Bilder müssen nach Projekten sortiert vorliegen.** Heute liegen alle
  Hochzeitsbilder flach in einem Ordner (`Hochzeit1..15`) und lassen sich
  keiner bestimmten Hochzeit zuordnen. Ohne diese Zuordnung lässt sich der
  Umbau nicht machen — **das ist der Engpass, nicht der Code.**
- **Rund 10 Bilder je Projekt** heisst: Melanie wählt aus und liefert sie
  geordnet.
- Vorschlag für den Aufbau, passend zum bisherigen Muster:

```
img/portfolio/wedding/projects/<projektname>/
    cover.webp          Titelbild für die Übersicht
    cover-thumb.webp    dessen Vorschaubild (600 px breit)
    01.webp  01-thumb.webp
    02.webp  02-thumb.webp
    ...
```

- **Namen der Projekte**: Paare werden in der Regel nicht mit vollem Namen
  genannt. Besser ein Ort oder eine knappe Beschreibung („Standesamt Zürich",
  „Scheune im Toggenburg"). Melanie entscheidet, und **die Namen brauchen das
  Einverständnis der Paare**, ebenso wie die Veröffentlichung der Bilder
  überhaupt.
- Jedes Projekt braucht Titel und Kurztext **in beiden Sprachen** in
  `js/i18n.weddings.js`, dazu je Bild eine Beschreibung für den Alt-Text.

#### Offene Entscheidungen

- Bleibt der Kontaktbogen als zusätzliche Ansicht bestehen, oder ersetzt die
  Projektgalerie ihn vollständig?
- Soll die Business-Ansicht ebenfalls nach einzelnen Aufträgen gegliedert
  werden, statt nach den vier Themenbereichen? Dort ist die heutige Gliederung
  vermutlich die bessere, weil Auftraggeber eher nach Art der Arbeit suchen als
  nach einem bestimmten Anlass.
- Wie viele Projekte zeigt die Übersicht, bevor es zu viel wird?

---

### Vor der Veröffentlichung auf `main`

- [ ] **Kundenstimmen**: echte Zitate einsetzen oder die Abschnitte entfernen.
      Betrifft beide Ansichten.
- [x] ~~**Preise** in den FAQ ergänzen~~ — Hochzeiten: **2 Stunden ab CHF 900**,
      von Melanie bestätigt und in `faq.a5` eingetragen (deutsch und englisch).
      Für die Business-Ansicht gibt es noch keine Zahl, dort steht weiterhin ein
      `TODO` in `faq.a4`.
- [ ] **Preis in der FAQ klären**: `faq.a5` nennt „Zwei Stunden ab CHF 900", das
      Kapitel „Angebote" beginnt bei CHF 1200 (3 Stunden). In der Preisliste
      2027 gibt es kein 2-Stunden-Paket. Melanie entscheidet, ob die FAQ
      angepasst wird.
- [ ] **Lieferfristen** festlegen (`TODO` im Quelltext).
- [ ] **Hintergrund-GIF ersetzen** — Prototyp mit fremdem Wasserzeichen.
- [ ] **Impressum und Datenschutz** prüfen: beide sind nur auf Deutsch. Im
      englischen Cookie-Hinweis ist das mit „(German)" gekennzeichnet. Ausserdem
      müsste die Datenschutzerklärung nachgeführt werden, falls später ein
      Formulardienst dazukommt.
- [ ] **Domain im README** stimmt nicht: dort steht
      `melaniemichelfotografie.ch`, in `CNAME` steht `www.melaniemichel.ch`.
- [ ] **README** beschreibt noch die alte, einteilige Seite.
- [ ] Alle Links prüfen, besonders zwischen den Ansichten.

### Bekannte Einschränkungen

- **Die englische Fassung braucht JavaScript**, damit Suchmaschinen sie sehen.
  Google rendert JavaScript, es funktioniert also — aber schwächer als echte
  Dateien. Falls englisches Ranking wichtig wird, wäre der nächste Schritt
  eigene Dateien unter `/en/`. Das bräuchte einen Build-Schritt, den es hier
  bisher nicht gibt.
- **`frame-ancestors` und `X-Frame-Options`** wirken nur als echte
  HTTP-Kopfzeilen. In einem `<meta>`-Tag ignorieren Browser sie. GitHub Pages
  kann keine eigenen Kopfzeilen setzen.

---

## Wer darf was

| | Melanie | Claude Code | Philipp |
|---|---|---|---|
| Feature-Branch anlegen, committen, pushen | ✅ | ✅ | ✅ |
| Nach `rework` mergen | ✅ | ✅ nur nach Melanies „Ja" | ✅ |
| **Nach `main` mergen** | ❌ | ❌ | ✅ **nur von Hand** |

Live geht etwas nur auf zwei Wegen: durch einen Push auf `main` oder durch
einen von Hand gestarteten Lauf in der Actions-Registerkarte. Beides ist
Philipps Sache. Alles andere — jeder Branch, jeder Commit, jeder Push auf
`rework` — ist sicher und für Besucherinnen unsichtbar.

> **Empfehlung an Philipp:** Ein Branch-Schutz auf `main` in den
> Repository-Einstellungen (Settings → Branches) würde die Regel erzwingen
> statt sie nur aufzuschreiben. Server-seitig, nicht umgehbar, unabhängig
> davon, welches Werkzeug jemand lokal benutzt.
