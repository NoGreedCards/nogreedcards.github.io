# Seiten für die Google-Suche: Saarland, Einzelkarten, Ratgeber.
# Wird von build.py per exec() eingebunden und nutzt dessen page(), PR, eur(), num(), foto(), ARTIKEL.

# Orte, die auf der Saarland-Seite als Beispiele genannt werden (nur Orte, in die du wirklich fährst)
ABHOLORTE = "Saarlouis, Dillingen, Lebach, Völklingen oder Saarbrücken"

from urllib.parse import quote as _q
_WA_NR = re.search(r'NGC_WA = "(\d*)"', _pj).group(1)
WA_ICON = re.search(r'<svg class="wa-ic".*?</svg>', landing, re.S).group(0)
def wa_knopf(label, text, extra=""):
    return f'<a class="btn btn-wa{extra}" href="https://wa.me/{_WA_NR}?text={_q(text)}" target="_blank" rel="noopener">{WA_ICON} {label}</a>'
def krumen(name, titel, ueber=None):
    """Brotkrumen für Google. ueber = (Datei, Titel) der Zwischenseite."""
    teile = [("", "Start")] + ([ueber] if ueber else []) + [(name, titel)]
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": t, "item": SITE + d} for i, (d, t) in enumerate(teile, 1)]}
def ld(*teile): return json.dumps(list(teile), ensure_ascii=False)
def fragen_html(fragen):
    return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in fragen)
_link = lambda href, text: f'<a href="{href}" style="color:var(--gold-soft)">{text}</a>'
QUOTE = int(PR["quote"] * 100)

# ---------------- Saarland ----------------
SAAR = "pokemon-karten-verkaufen-saarland.html"
_saar_fragen = [
    ("Holst du auch in meinem Ort ab?", f"Schreib mir deine PLZ und deinen Ort, zum Beispiel aus {ABHOLORTE}. Ich sage dir zusammen mit dem Angebot, ob und wann ich vorbeikommen kann. Passt es nicht, schickst du die Karten einfach per Post, das Versandetikett bekommst du von mir."),
    ("Ab welcher Menge lohnt sich das?", f"Bulk kaufe ich ab {num(PR['MIN'])} Karten an, alle Kategorien zusammen. Je mehr du hast, desto eher lohnt sich die Abholung statt eines Pakets."),
    ("Bekomme ich wirklich Bargeld?", "Ja, wenn du das willst. Ich zähle und prüfe die Karten vor Ort und zahle dir den Betrag direkt bei der Übergabe aus. Wenn dir PayPal oder Überweisung lieber ist, geht das genauso."),
    ("Hast du einen Laden, in den ich kommen kann?", "Nein, NoGreedCards hat kein Ladengeschäft. Dafür komme ich zu dir oder du schickst die Karten per Post."),
    ("Zahlst du bei Abholung weniger als beim Versand?", "Nein. Es gelten dieselben festen Preise je Karte, egal wie die Karten zu mir kommen."),
]
_haken = '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M4 12.5 L9.5 18 L20 6" stroke="var(--green)" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
saar = f'''<main>
  <div class="wrap page-hero">
    <div class="crumbs"><a href="index.html">Start</a> / Saarbrücken und Saarland</div>
    <h1>Pokémon-Karten verkaufen in <em>Saarbrücken</em> und im Saarland</h1>
    <p class="lead">NoGreedCards sitzt in Saarwellingen im Landkreis Saarlouis. Wohnst du in der Nähe, musst du kein Paket packen: Ich hole deinen Bulk nach Absprache bei dir ab und zahle auf Wunsch sofort in bar.</p>
    <div class="hero-actions" style="margin-top:8px">
      <a class="btn btn-gold" href="ankauf.html#bulk">Abholung anfragen</a>
      {wa_knopf("Per WhatsApp fragen", "Hallo Steven, ich wohne im Saarland und möchte Pokémon-Karten verkaufen. Mein Ort: ")}
    </div>
  </div>

  <section style="padding-top:24px">
    <div class="wrap">
      <div class="sec-head"><div class="eyebrow">Abholung</div><h2>Vier Schritte, ein Termin.</h2></div>
      <ol class="steps" style="margin-top:0" aria-label="So läuft die Abholung ab">
        <li><b>Menge und Ort schicken</b><span>Im Formular „Bitte abholen“ wählen oder per WhatsApp ein Foto, die grobe Menge und deinen Ort schicken.</span></li>
        <li><b>Angebot bekommen</b><span>Du bekommst einen festen Betrag und einen Terminvorschlag. Unverbindlich.</span></li>
        <li><b>Übergabe bei dir</b><span>Ich zähle die Karten vor Ort nach und prüfe die Stapel per Stichprobe.</span></li>
        <li><b>Geld bekommen</b><span>Bar auf die Hand, per PayPal oder per Überweisung. Dazu gibt es einen Ankaufbeleg.</span></li>
      </ol>
      {foto("lugia-und-ho-oh.jpg", "Lugia- und Ho-Oh-Karten in vier Stapeln vor einer 151-Box und einem Dragoran-Plüschtier", "Karten bei mir auf dem Schreibtisch, nach Stapeln sortiert.")}
    </div>
  </section>

  <hr class="tear">

  <section>
    <div class="wrap">
      <div class="sec-head"><div class="eyebrow">Deine Wahl</div><h2>Abholen lassen oder verschicken?</h2>
        <p class="lead">Der Preis ist derselbe. Es kommt nur darauf an, was dir lieber ist.</p></div>
      <div class="tbl stack">
        <table>
          <thead><tr><th scope="col"></th><th scope="col">Abholung im Saarland</th><th scope="col">Versand per Post</th></tr></thead>
          <tbody>
            <tr><th scope="row">Verpacken</th><td data-l="Abholung">nicht nötig, vier Stapel reichen</td><td data-l="Versand">stabiler Karton, siehe {_link("versand.html", "Versandanleitung")}</td></tr>
            <tr><th scope="row">Kosten</th><td data-l="Abholung">keine</td><td data-l="Versand">Etikett kommt von mir, bis 10 € übernehme ich</td></tr>
            <tr><th scope="row">Geld</th><td data-l="Abholung">auf Wunsch sofort in bar</td><td data-l="Versand">PayPal oder Überweisung, 2 Werktage nach Eingang</td></tr>
            <tr><th scope="row">Passt gut, wenn</th><td data-l="Abholung">du viele oder schwere Kartons hast</td><td data-l="Versand">du weiter weg wohnst oder keinen Termin willst</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <hr class="tear">

  <section>
    <div class="wrap">
      <div class="sec-head"><div class="eyebrow">Preise</div><h2>Das zahle ich im Saarland und überall sonst.</h2></div>
      <div class="grid2">
        <div class="card">
          <h3>Bulk, Preis je Karte</h3>
          <dl class="summary nums">
            <div><dt>Common &amp; Uncommon</dt><dd>{eur(PR["cu"]*1000)}<small class="dd-sub">je 1.000 Karten</small></dd></div>
            <div><dt>Holo &amp; Reverse Holo</dt><dd>{eur(PR["holo"]*1000)}<small class="dd-sub">je 1.000 Karten</small></dd></div>
            <div><dt>EX, V, GX, VMAX, ex</dt><dd>{eur(PR["ex"])}<small class="dd-sub">je Karte</small></dd></div>
            <div><dt>Full Art</dt><dd>{eur(PR["fa"])}<small class="dd-sub">je Karte</small></dd></div>
          </dl>
          <p style="font-size:14px">{_link("bulk-wert.html", "Beispiele: Was ist mein Bulk wert? →")}</p>
        </div>
        <div class="card">
          <h3>Einzelkarten</h3>
          <div class="big">{QUOTE}&nbsp;%<small>vom Cardmarket-Preis</small></div>
          <p>Gute Karten bezahle ich einzeln. Schick mir vorab eine Liste oder Fotos, dann steht der Betrag fest, bevor wir uns treffen.</p>
          <p style="font-size:14px">{_link("einzelkarten-verkaufen.html", "So funktioniert der Einzelkarten-Ankauf →")}</p>
        </div>
      </div>
    </div>
  </section>

  <div class="band">
    <section>
      <div class="wrap">
        <div class="sec-head"><div class="eyebrow">Häufige Fragen</div><h2>Ankauf im Saarland.</h2></div>
        <div style="max-width:780px">{fragen_html(_saar_fragen)}</div>
        <p class="sort-foot">Du spielst auch selbst? In Dillingen richte ich die {_link("turniere.html", "Pokémon-Turniere der CollectorsGuild")} aus.</p>
        <div class="hero-actions" style="margin-top:28px"><a class="btn btn-gold" href="ankauf.html#bulk">Abholung anfragen</a><a class="text-link" href="index.html#bewertungen">Bewertungen lesen →</a></div>
      </div>
    </section>
  </div>
</main>'''
page(SAAR, "Pokémon-Karten verkaufen in Saarbrücken und Saarland · NoGreedCards",
     "Pokémon-Karten im Saarland verkaufen: Abholung in Saarbrücken, Saarlouis und Umgebung nach Absprache, feste Preise je Karte, auf Wunsch sofort Bargeld.",
     "", saar, jsonld=ld(krumen(SAAR, "Saarbrücken und Saarland"), {
         "@context": "https://schema.org", "@type": "Service", "name": "Ankauf von Pokémon-Karten mit Abholung im Saarland",
         "serviceType": "Ankauf von Pokémon-Karten", "provider": {"@id": SITE + "#nogreedcards"},
         "areaServed": {"@type": "State", "name": "Saarland"}, "url": SITE + SAAR}))

# ---------------- Einzelkarten ----------------
EINZEL = "einzelkarten-verkaufen.html"
_einzel_fragen = [
    ("Welchen Cardmarket-Preis nimmst du?", "Den Preis am Tag der Prüfung, für den passenden Zustand und die passende Sprache. Eine deutsche Karte mit Gebrauchsspuren vergleiche ich also nicht mit einer englischen in bestem Zustand."),
    ("Muss ich Fotos schicken?", "Bei der ersten Anfrage reicht die Liste. Bei wertvolleren Karten frage ich eventuell nach Fotos von Vorder- und Rückseite, damit mein Angebot auch nach der Prüfung noch stimmt."),
    ("Was passiert, wenn der Zustand schlechter ist als angegeben?", f"Dann melde ich mich mit Fotos und einem angepassten Betrag. Du entscheidest, ob du annimmst oder die Karten zurückhaben willst. Alles dazu steht in den {_link('ablauf.html#bedingungen', 'Ankaufbedingungen')}."),
    ("Kaufst du auch japanische Karten?", "Schreib es bitte in die Nachricht. Für andere Sprachen als Deutsch und Englisch mache ich ein eigenes Angebot."),
    ("Kann ich Bulk und Einzelkarten zusammen verkaufen?", "Ja. Im Formular gibt es dafür „Bulk + Einzelkarten“. Du bekommst ein Angebot über alles und brauchst nur ein Paket."),
]
def _karte(preis):
    return f'<tr><td>{eur(preis*100)}</td><td class="n"><b style="color:var(--gold-soft)">{eur(preis*PR["quote"]*100)}</b></td></tr>'
einzel = f'''<main>
  <div class="wrap hero" style="padding-bottom:24px">
    <div>
      <div class="crumbs"><a href="index.html">Start</a> / Einzelkarten verkaufen</div>
      <h1 class="h1-key" style="margin-top:14px">Pokémon-<em>Einzelkarten</em> verkaufen</h1>
      <p class="lead">Du bekommst {QUOTE} % vom aktuellen Cardmarket-Preis. Du musst nichts inserieren, nicht auf Käufer warten und keine Verkaufsgebühren zahlen. Du schreibst auf, was du hast, und bekommst ein festes Angebot.</p>
      <div class="hero-actions">
        <a class="btn btn-gold" href="ankauf.html#einzel">Einzelkarten anfragen</a>
        {wa_knopf("Fotos per WhatsApp", "Hallo Steven, ich möchte Pokémon-Einzelkarten verkaufen. Ich schicke dir gleich Fotos.")}
      </div>
      <img class="ph-bild unten" src="bilder/einzel.webp" alt="" width="922" height="650">
    </div>
    <aside class="receipt" aria-label="Einzelkarten-Rechner">
      <div class="receipt-head"><span class="eyebrow">Einzelkarten-Rechner</span></div>
      <label class="receipt-in" for="ek-preis"><span>Cardmarket-Preis deiner Karte</span>
        <span class="field"><input id="ek-preis" type="text" inputmode="decimal" value="12,00" autocomplete="off"><span>€</span></span></label>
      <div class="receipt-row"><span>Ankaufsquote</span><span class="mono">{QUOTE} %</span></div>
      <div class="receipt-total"><span>Du bekommst</span><b id="ek-wert" aria-live="polite">9,60 €</b></div>
      <p class="receipt-foot">Schätzung. Deinen festen Betrag bekommst du im Angebot.</p>
    </aside>
  </div>

  <section>
    <div class="wrap">
      <div class="sec-head"><div class="eyebrow">Einzeln oder als Bulk?</div><h2>Ab wann sich eine Karte einzeln lohnt.</h2>
        <p class="lead">Fast jede Karte könntest du einzeln anbieten. Bei den meisten bringt es dir aber nur Arbeit. Eine einfache Rechnung hilft.</p></div>
      <div class="grid2" style="align-items:start">
        <div class="card">
          <h3>Der Vergleich</h3>
          <p>Als Bulk bekommst du für eine Holo {eur(PR["holo"]).replace(" €", "")} € und für eine EX- oder V-Karte {eur(PR["ex"])}. Einzeln bekommst du {QUOTE} % vom Cardmarket-Preis.</p>
          <ul>
            <li><b style="color:var(--fg)">EX, V, GX, ex:</b> Einzeln bringt mehr, sobald die Karte auf Cardmarket über {eur(PR["ex"]/PR["quote"])} kostet.</li>
            <li><b style="color:var(--fg)">Full Art:</b> Einzeln bringt mehr, sobald sie über {eur(-(-PR["fa"]//PR["quote"]))} kostet.</li>
            <li><b style="color:var(--fg)">Holo:</b> Rechnerisch schon ab {eur(PR["holo"]/PR["quote"])}. Heraussuchen lohnt sich trotzdem erst bei Karten, die ein paar Euro wert sind.</li>
          </ul>
        </div>
        <div class="tbl">
          <table>
            <thead><tr><th scope="col">Preis auf Cardmarket</th><th scope="col" class="n">Du bekommst</th></tr></thead>
            <tbody>{"".join(_karte(x) for x in (2, 5, 10, 25, 50, 100))}</tbody>
          </table>
        </div>
      </div>
      {foto("ex-und-v-karten.jpg", "Pokémon-Karten in Hüllen, darunter Lucario ex, Greninja ex und Hisuian Electrode V", "V- und ex-Karten in Hüllen.")}
    </div>
  </section>

  <hr class="tear">

  <section>
    <div class="wrap">
      <div class="sec-head"><div class="eyebrow">Deine Liste</div><h2>Diese fünf Angaben brauche ich.</h2>
        <p class="lead">Eine Zeile je Karte reicht. Je genauer sie ist, desto schneller hast du dein Angebot.</p></div>
      <div class="tbl stack">
        <table>
          <thead><tr><th scope="col">Angabe</th><th scope="col">Wo du sie findest</th><th scope="col">Beispiel</th></tr></thead>
          <tbody>
            <tr><th scope="row">Name</th><td data-l="Wo">oben auf der Karte, mit Zusatz wie ex oder VMAX</td><td data-l="Beispiel">Glurak ex</td></tr>
            <tr><th scope="row">Nummer und Set</th><td data-l="Wo">unten auf der Karte, zum Beispiel 199/165</td><td data-l="Beispiel">151, 199/165</td></tr>
            <tr><th scope="row">Sprache</th><td data-l="Wo">am Text erkennbar</td><td data-l="Beispiel">Deutsch</td></tr>
            <tr><th scope="row">Zustand</th><td data-l="Wo">Ecken, Kanten und Rückseite bei hellem Licht ansehen</td><td data-l="Beispiel">wie neu, leichte Kratzer, bespielt</td></tr>
            <tr><th scope="row">Anzahl</th><td data-l="Wo">wie oft du die Karte hast</td><td data-l="Beispiel">2×</td></tr>
          </tbody>
        </table>
      </div>
      <p class="sort-foot">Du bist unsicher, welche Karten sich lohnen? Lies zuerst {_link("ratgeber-bulk-oder-wertvoll.html", "Bulk oder wertvoll? So erkennst du es")}. Wie die Karten heil ankommen, steht in der {_link("versand.html", "Versandanleitung")}.</p>
    </div>
  </section>

  <div class="band">
    <section>
      <div class="wrap">
        <div class="sec-head"><div class="eyebrow">Häufige Fragen</div><h2>Rund um Einzelkarten.</h2></div>
        <div style="max-width:780px">{fragen_html(_einzel_fragen)}</div>
        <div class="hero-actions" style="margin-top:32px"><a class="btn btn-gold" href="ankauf.html#einzel">Einzelkarten anfragen</a><a class="text-link" href="bulk-wert.html">Bulk verkaufen →</a></div>
      </div>
    </section>
  </div>
</main>'''
einzel_js = _pj + """
(function(){
  var i=document.getElementById('ek-preis'), o=document.getElementById('ek-wert');
  function r(){ var v=ngcNum(i.value); o.textContent=v?ngcFmt(Math.round(v*100*NGC_PREISE.quote)):'–'; }
  i.addEventListener('input',r); r();
})();"""
page(EINZEL, f"Pokémon-Einzelkarten verkaufen: {QUOTE} % vom Cardmarket-Preis · NoGreedCards",
     f"Pokémon-Einzelkarten verkaufen ohne Inserat und Gebühren: {QUOTE} % vom aktuellen Cardmarket-Preis, festes Angebot per WhatsApp oder E-Mail. Mit Rechner.",
     "", einzel, einzel_js, jsonld=ld(krumen(EINZEL, "Einzelkarten verkaufen")))

# ---------------- Ratgeber ----------------
_MONATE = "Januar Februar März April Mai Juni Juli August September Oktober November Dezember".split()
def _datum(iso):
    j, m, t = iso.split("-"); return f"{int(t)}. {_MONATE[int(m)-1]} {j}"
ratgeber = f'''<main>
  <div class="wrap page-hero">
    <div class="crumbs"><a href="index.html">Start</a> / Ratgeber</div>
    <h1>Pokémon-Karten verkaufen: der <em>Ratgeber</em></h1>
    <p class="lead">Kurze Anleitungen für alle, die eine Sammlung loswerden wollen und sich nicht jeden Tag mit Pokémon-Karten beschäftigen.</p>
  </div>
  <div class="wrap" style="padding-bottom:80px">{ratgeber_karten(h="h2").replace("<h2>", '<h2 style="font-size:22px;line-height:1.2">')}</div>
</main>'''
page("ratgeber.html", "Ratgeber: Pokémon-Karten verkaufen · NoGreedCards",
     "Ratgeber zum Verkauf von Pokémon-Karten: Sammlung gefunden, wertvolle Karten erkennen, Ankauf, eBay und Kleinanzeigen im Vergleich.",
     "", ratgeber, jsonld=ld(krumen("ratgeber.html", "Ratgeber")))

def artikel(datei, em, titel, desc, lead, text):
    """em = Wort der Überschrift, das golden wird; text = Inhalt als HTML."""
    _, h1, _, tag = next(a for a in ARTIKEL if a[0] == datei)
    body = f'''<main>
  <div class="wrap page-hero">
    <div class="crumbs"><a href="index.html">Start</a> / <a href="ratgeber.html">Ratgeber</a></div>
    <h1 style="font-size:clamp(33px,4.8vw,52px)">{h1.replace(em, f"<em>{em}</em>", 1)}</h1>
    <p class="lead">{lead}</p>
    <p class="byline">NoGreedCards · {_datum(tag)}</p>
  </div>
  <div class="wrap article">
    <article class="prose">{text}</article>
    <aside class="side">
      <div class="receipt">
        <div class="receipt-head"><span class="eyebrow">Meine Ankaufpreise</span></div>
        <dl class="summary nums">
          <div><dt>Common &amp; Uncommon</dt><dd>{eur(PR["cu"]*1000)}<small class="dd-sub">je 1.000 Karten</small></dd></div>
          <div><dt>Holo &amp; Reverse Holo</dt><dd>{eur(PR["holo"]*1000)}<small class="dd-sub">je 1.000 Karten</small></dd></div>
          <div><dt>EX, V, GX, ex</dt><dd>{eur(PR["ex"])}<small class="dd-sub">je Karte</small></dd></div>
          <div><dt>Full Art</dt><dd>{eur(PR["fa"])}<small class="dd-sub">je Karte</small></dd></div>
          <div><dt>Einzelkarten</dt><dd>{QUOTE} %<small class="dd-sub">vom Cardmarket-Preis</small></dd></div>
        </dl>
        <div class="calc-cta"><a class="btn btn-gold" href="ankauf.html">Angebot holen</a>{wa_knopf("Foto per WhatsApp", "Hallo Steven, ich habe Pokémon-Karten gefunden und möchte wissen, was du dafür zahlst.")}</div>
      </div>
    </aside>
  </div>
  <section style="padding-top:0"><div class="wrap">
    <div class="sec-head" style="margin-bottom:24px"><h2 style="font-size:clamp(24px,3vw,31px)">Weiterlesen</h2></div>
    {ratgeber_karten(ohne=datei).replace('class="guides"', 'class="grid2"')}
  </div></section>
</main>'''
    page(datei, titel, desc, "", body, jsonld=ld(krumen(datei, h1, ("ratgeber.html", "Ratgeber")), {
        "@context": "https://schema.org", "@type": "Article", "headline": h1, "description": desc, "datePublished": tag, "inLanguage": "de",
        "image": SITE + "vorschau.jpg", "mainEntityOfPage": SITE + datei,
        "author": {"@type": "Organization", "name": "NoGreedCards", "url": SITE}, "publisher": {"@id": SITE + "#nogreedcards"}}))

artikel("ratgeber-sammlung-gefunden.html", "was jetzt?",
    "Alte Pokémon-Karten gefunden: Was tun? · NoGreedCards",
    "Alte Pokémon-Karten im Kinderzimmer oder Keller gefunden? Sechs Schritte: schützen, sortieren, Wert prüfen und zum passenden Preis verkaufen.",
    "Beim Ausmisten taucht ein Schuhkarton voller Pokémon-Karten auf. Wegwerfen wäre schade, und verschenken solltest du ihn auch nicht, bevor du einmal hineingeschaut hast.",
    f'''
<h2>1. Erst mal nichts kaputt machen</h2>
<p>Der Zustand entscheidet mit über den Preis. Lass Karten in Hüllen und Alben erst einmal dort, wo sie sind. Versuch nicht, Flecken abzuwischen oder Knicke zu glätten, das macht es meistens schlimmer. Gummibänder direkt um die Karten drücken Kerben in die Kanten, nimm sie lieber ab.</p>
<h2>2. Klären, wem die Karten gehören</h2>
<p>Das klingt banal, spart aber Ärger. Frag deine Kinder, auch wenn sie längst ausgezogen sind, oder deine Geschwister. Wer noch minderjährig ist, darf bei mir nur mit Einverständnis der Eltern verkaufen.</p>
<h2>3. Das Alter bestimmen</h2>
<p>Ganz unten auf jeder Karte steht klein eine Copyright-Zeile mit Jahreszahlen. Schau auf die letzte davon. Liegt sie um das Jahr 2000, stammt die Karte aus der ersten Pokémon-Welle. Solche Karten schaust du am besten einzeln an, besonders wenn sie glänzen oder links unter dem Bild den Stempel „Edition 1“ tragen.</p>
<h2>4. In vier Stapel sortieren</h2>
<ul>
<li><b>Common und Uncommon:</b> Kreis ● oder Raute ◆ am unteren Rand, kein Glanz</li>
<li><b>Holo und Reverse Holo:</b> das Bild oder der Rest der Karte glänzt</li>
<li><b>EX, V, GX, VMAX, ex:</b> der Zusatz steht hinter dem Namen</li>
<li><b>Full Art:</b> das Bild geht über die ganze Karte</li>
</ul>
<p>Eine Hilfe mit Beispielen findest du in der <a href="index.html#sortieren">Sortierhilfe</a>.</p>
<h2>5. Wiegen statt zählen</h2>
<p>Leg den Stapel auf die Küchenwaage. 100 Karten ohne Hüllen wiegen etwa 180 g, 1.000 Karten also ungefähr 1,8 kg. Das ist genau genug für eine erste Schätzung.</p>
<div class="tbl"><table><thead><tr><th scope="col">Gewicht</th><th scope="col">Karten, etwa</th><th scope="col" class="n">als Common/Uncommon</th></tr></thead><tbody>
<tr><td>0,9 kg</td><td>500</td><td class="n">{eur(500*PR["cu"])}</td></tr>
<tr><td>1,8 kg</td><td>1.000</td><td class="n">{eur(1000*PR["cu"])}</td></tr>
<tr><td>9 kg</td><td>5.000</td><td class="n">{eur(5000*PR["cu"])}</td></tr></tbody></table></div>
<p>Die Beträge rechnen mit meinem Ankaufpreis für die einfachste Kategorie. Holos, <span class="nobr">EX-Karten</span> und Full Arts kommen dazu, mit dem <a href="index.html#bulk-calc">Bulk-Rechner</a> siehst du die Summe.</p>
<h2>6. Die guten Karten herausziehen und dann verkaufen</h2>
<p>Schau dir vor dem Verkauf die Holos und die alten Karten in Ruhe an. Wie das geht, steht in <a href="ratgeber-bulk-oder-wertvoll.html">Bulk oder wertvoll?</a>. Danach entscheidest du, ob du selbst verkaufst oder alles auf einmal abgibst. Den Vergleich findest du in <a href="ratgeber-ankauf-ebay-kleinanzeigen.html">Ankauf, eBay oder Kleinanzeigen?</a>.</p>
<p>Wenn du dir das alles sparen willst: Mach ein Foto vom Karton, wieg ihn und schreib mir. Wohnst du im Saarland, <a href="pokemon-karten-verkaufen-saarland.html">hole ich deinen Bulk nach Absprache ab</a>.</p>
''')

artikel("ratgeber-bulk-oder-wertvoll.html", "wertvoll",
    "Wertvolle Pokémon-Karten erkennen: Bulk oder nicht? · NoGreedCards",
    "Wertvolle Pokémon-Karten erkennen: Seltenheitssymbole, Kartennummer, Alter und Zustand einfach erklärt, dazu die Preissuche auf Cardmarket.",
    "Die meisten Karten einer Sammlung sind Bulk, also Massenware. Ein paar können trotzdem mehr wert sein als der ganze Rest. Mit vier Blicken findest du sie.",
    f'''
<h2>Blick 1: das Symbol am unteren Rand</h2>
<p>Neben der Kartennummer steht ein kleines Zeichen. Es verrät, wie selten die Karte ist. Bei Karten aus der Reihe Karmesin und Purpur, also seit 2023, bedeuten die Zeichen:</p>
<div class="tbl"><table><thead><tr><th scope="col">Zeichen</th><th scope="col">Seltenheit</th><th scope="col">Was tun?</th></tr></thead><tbody>
<tr><td>Kreis</td><td>Common</td><td>Bulk</td></tr>
<tr><td>Raute</td><td>Uncommon</td><td>Bulk</td></tr>
<tr><td>ein schwarzer Stern</td><td>Rare</td><td>meist Bulk</td></tr>
<tr><td>zwei schwarze Sterne</td><td>Double Rare (ex)</td><td>Preis nachsehen</td></tr>
<tr><td>zwei silberne Sterne</td><td>Ultra Rare</td><td>Preis nachsehen</td></tr>
<tr><td>ein goldener Stern</td><td>Illustration Rare</td><td>Preis nachsehen</td></tr>
<tr><td>zwei goldene Sterne</td><td>Special Illustration Rare</td><td>unbedingt nachsehen</td></tr>
<tr><td>drei goldene Sterne</td><td>Hyper Rare</td><td>unbedingt nachsehen</td></tr></tbody></table></div>
<p class="byline">Quelle der Symbole: <a href="https://ebay.de/blog/collectibles/pokemon-karten-symbole-erklaert" target="_blank" rel="noopener">eBay-Magazin</a>, abgerufen im Dezember 2026.</p>
<h2>Blick 2: die Nummer</h2>
<p>Auf jeder Karte steht eine Nummer wie 025/165. Die erste Zahl ist die Karte, die zweite die offizielle Größe des Sets. Ist die erste Zahl größer als die zweite, zum Beispiel 199/165, hast du eine Karte, die über das normale Set hinausgeht. Solche Karten sind seltener, sieh den Preis immer nach.</p>
<h2>Blick 3: das Alter</h2>
<p>Unten steht das Copyright-Jahr. Karten aus den ersten Jahren, etwa bis 2003, solltest du nie ungeprüft in den Bulk legen. Auch einfache Karten von damals können gesucht sein, vor allem mit dem Stempel „Edition 1“ und in gutem Zustand.</p>
<h2>Blick 4: der Zustand</h2>
<p>Halte die Karte schräg ins Licht und dreh sie um. Weiße Stellen an den Kanten der Rückseite, Kratzer im Glanz und Knicke drücken den Preis deutlich. Dieselbe Karte kann in bestem Zustand ein Vielfaches einer bespielten kosten.</p>
<h2>So findest du den Preis</h2>
<ol>
<li>Such auf Cardmarket nach dem Namen und der Nummer, zum Beispiel „Glurak ex 199“.</li>
<li>Prüf am Bild, ob es wirklich deine Karte ist. Viele Pokémon gibt es in Dutzenden Versionen.</li>
<li>Filter nach deiner Sprache und deinem Zustand.</li>
<li>Nimm nicht das teuerste Angebot als Maßstab, sondern die günstigsten passenden.</li>
</ol>
<h2>Wann sich der Aufwand lohnt</h2>
<p>Als Bulk zahle ich für eine EX- oder V-Karte {eur(PR["ex"])}, einzeln {QUOTE} % vom Cardmarket-Preis. Ein Beispiel: Eine V-Karte, die auf Cardmarket 3,00 € kostet, bringt dir einzeln {eur(300*PR["quote"])} statt {eur(PR["ex"])}. Steht sie dort für 0,40 €, ist sie im Bulk besser aufgehoben, denn einzeln wären es nur {eur(40*PR["quote"])}.</p>
<p>Mehr dazu und einen Rechner findest du unter <a href="einzelkarten-verkaufen.html">Einzelkarten verkaufen</a>.</p>
<h2>Vorsicht vor Fälschungen</h2>
<p>Verdächtig sind verschwommener Druck, falsche Schriftarten, Rechtschreibfehler und eine Rückseite, deren Blau deutlich von anderen Karten abweicht. Leg eine Karte daneben, von der du sicher weißt, dass sie echt ist. Fälschungen kaufe ich nicht an, und du darfst sie auch sonst nicht als echt verkaufen.</p>
''')

artikel("ratgeber-ankauf-ebay-kleinanzeigen.html", "Ankauf",
    "Pokémon-Karten verkaufen: Ankauf, eBay, Kleinanzeigen? · NoGreedCards",
    "Wo Pokémon-Karten verkaufen? Ankauf, eBay, Cardmarket und Kleinanzeigen im ehrlichen Vergleich: Kosten, Aufwand, Risiko und wann sich was lohnt.",
    "Ich kaufe selbst Karten an, bin also nicht neutral. Trotzdem ist der Ankauf nicht für jede Karte der beste Weg. Hier steht, wann du woanders mehr bekommst.",
    f'''
<h2>Die vier Wege auf einen Blick</h2>
<div class="tbl stack"><table><thead><tr><th scope="col">Weg</th><th scope="col">Kosten für dich</th><th scope="col">Aufwand</th><th scope="col">Passt zu</th></tr></thead><tbody>
<tr><th scope="row">Ankauf</th><td data-l="Kosten">keine Gebühren, dafür weniger als der Marktpreis</td><td data-l="Aufwand">klein: sortieren, abgeben</td><td data-l="Passt zu">Bulk, ganzen Sammlungen, wenig Zeit</td></tr>
<tr><th scope="row">eBay</th><td data-l="Kosten">für Privatleute innerhalb Deutschlands keine Verkaufsprovision</td><td data-l="Aufwand">mittel: Fotos, Text, Versand je Verkauf</td><td data-l="Passt zu">einzelnen wertvollen Karten, Paketen</td></tr>
<tr><th scope="row">Cardmarket</th><td data-l="Kosten">Provision je Verkauf</td><td data-l="Aufwand">groß: jede Karte einstellen und verschicken</td><td data-l="Passt zu">vielen Karten mit etwas Wert</td></tr>
<tr><th scope="row">Kleinanzeigen</th><td data-l="Kosten">private Anzeigen sind in der Regel kostenlos</td><td data-l="Aufwand">mittel: Nachrichten, Verhandeln, Treffen</td><td data-l="Passt zu">Sammlungen zum Abholen in deiner Nähe</td></tr></tbody></table></div>
<p class="byline">Stand Dezember 2026, eBay-Angabe laut <a href="https://kosten.org/rechner/ebay-gebuehren-rechner" target="_blank" rel="noopener">kosten.org</a>. Prüf die Gebühren vor dem Verkauf direkt beim Anbieter.</p>
<h2>Eine einzelne teure Karte: selbst verkaufen bringt mehr</h2>
<p>Nehmen wir eine Karte, die auf Cardmarket 50 € kostet. Bei mir bekommst du dafür {eur(5000*PR["quote"])}, sicher und ohne Wartezeit. Verkaufst du sie privat auf eBay, können es bis zu 50 € werden. Dafür fotografierst du, schreibst den Text, verpackst sicher und kümmerst dich, falls etwas nicht ankommt. Wenn dir das nichts ausmacht, ist das der bessere Weg.</p>
<h2>Ein Karton Bulk: der Ankauf spart die meiste Arbeit</h2>
<p>Bei Karten für ein paar Cent dreht sich die Rechnung um. Einzeln verkaufen lohnt sich nicht, weil Porto und Umschlag mehr kosten als die Karte. Als Paket musst du einen Käufer finden, der genau so viele gemischte Karten haben will.</p>
<p>Ein Beispiel mit meinen Preisen: 1.700 Common und Uncommon, 250 Holos, 40 EX- und V-Karten und 10 Full Arts ergeben zusammen {eur(1700*PR["cu"]+250*PR["holo"]+40*PR["ex"]+10*PR["fa"])}. Weitere Rechnungen stehen unter <a href="bulk-wert.html">Bulk verkaufen</a>.</p>
<h2>Die Mischung ist oft am besten</h2>
<ol>
<li>Zieh die Karten heraus, die deutlich mehr als ein paar Euro wert sind. Wie, steht in <a href="ratgeber-bulk-oder-wertvoll.html">Bulk oder wertvoll?</a>.</li>
<li>Verkauf die teuersten selbst, wenn du Lust und Zeit hast.</li>
<li>Gib den Rest als Bulk ab, statt ihn wieder in den Schrank zu stellen.</li>
</ol>
<h2>Woran du einen fairen Ankäufer erkennst</h2>
<ul>
<li>Die Preise stehen offen auf der Seite, bevor du etwas schickst.</li>
<li>Es gibt ein Impressum mit Name und Anschrift.</li>
<li>Du bekommst ein festes Angebot, bevor deine Karten das Haus verlassen.</li>
<li>Es ist geregelt, was passiert, wenn der Ankäufer anders zählt als du.</li>
<li>Echte Bewertungen sind auf einer fremden Plattform nachlesbar.</li>
</ul>
<p>Wie das bei mir aussieht, kannst du nachlesen: <a href="index.html#preise">Preise</a>, <a href="ablauf.html#bedingungen">Ankaufbedingungen</a> und <a href="index.html#bewertungen">Bewertungen</a>.</p>
''')

# ---------------- Cards for Kids ----------------
# Angaben aus der Aufnahme vom 22.12.2026 und dem Instagram-Profil cards4kids.sb
C4K = "cards-for-kids.html"
C4K_INSTA = "https://www.instagram.com/cards4kids.sb/"
def film(name, text):
    """Video aus video/ mit gleichnamigem Standbild. Fehlt die Datei, bleibt die Stelle leer."""
    if not os.path.exists(os.path.join(HERE, "..", "video", name + ".mp4")): return ""
    return (f'<figure class="c4k-film"><video controls muted playsinline preload="none" poster="video/{name}.jpg" width="1280" height="720" aria-label="{text}">'
            f'<source src="video/{name}.mp4" type="video/mp4"></video><figcaption>{text}</figcaption></figure>')
c4k = f'''<main>
  <div class="wrap c4k-kopf">
    <div>
      <div class="crumbs"><a href="index.html">Start</a> / Cards for Kids</div>
      <h1><span style="white-space:nowrap">Cards for Kids</span> <em>Saarbrücken</em></h1>
      <p class="c4k-motto">Karten spenden – Karma sammeln</p>
      <p class="lead">Cards for Kids sammelt Kartenspenden aus der Community für die Kinderkrebshilfe Saar. NoGreedCards gehört seit Kurzem zum Team.</p>
      <div class="hero-actions" style="margin-top:24px">
        <a class="btn btn-gold" href="{C4K_INSTA}" target="_blank" rel="noopener">cards4kids.sb auf Instagram</a>
      </div>
    </div>
    {film("cards-for-kids-stand", "Der Stand von Cards for Kids mit Glücksrad.")}
  </div>

  <section style="padding-top:24px">
    <div class="wrap">
      <div class="sec-head"><div class="eyebrow">So funktioniert es</div><h2>Von deiner Kiste zur Kinderkrebshilfe.</h2></div>
      <ol class="c4k-weg">
        <li><b>Du spendest</b><span>Die Community gibt Sachspenden ab: Karten, Tins, Boxen und mehr.</span></li>
        <li><b>Wir packen Pakete</b><span>Aus den Spenden werden kleine Pakete.</span></li>
        <li><b>Wir stehen am Stand</b><span>Die Pakete verkaufen wir auf Veranstaltungen. Am Glücksrad kannst du auch etwas gewinnen.</span></li>
        <li><b>Der Erlös wird gespendet</b><span>Er geht vollständig an die Kinderkrebshilfe Saar.</span></li>
      </ol>
    </div>
  </section>

  <hr class="tear">

  <section>
    <div class="wrap c4k-duo">
      <div>
        <div class="eyebrow">Was gesucht wird</div>
        <h2>Das kannst du spenden.</h2>
        <ul class="c4k-liste">
          <li>Sammelkarten aller Art</li><li>Kartenzubehör</li><li>Tins und Boxen</li><li>Versiegelte Produkte</li>
          <li>Sammelfiguren</li><li>Actionfiguren</li><li>Videospiele</li><li>Konsolen</li>
        </ul>
      </div>
      <div>
        <div class="eyebrow">Zuletzt dabei</div>
        <h2>Hier waren wir.</h2>
        <dl class="c4k-orte">
          <div><dt>WeihNerdsmarkt 2026</dt><dd>Völklingen, 13. Dezember. Hier war NoGreedCards zum ersten Mal mit dabei.</dd></div>
          <div><dt>HiroCon</dt><dd>Ein Wochenende mit eigenem Stand.</dd></div>
        </dl>
      </div>
    </div>
  </section>

  <div class="band">
    <section>
      <div class="wrap">
        <div class="sec-head"><div class="eyebrow">Mitmachen</div><h2>Spende etwas oder komm am Stand vorbei.</h2>
          <p class="lead">Schreib Cards for Kids auf Instagram, wenn du etwas abgeben willst. Dort stehen auch die nächsten Veranstaltungen.</p></div>
        <div class="hero-actions"><a class="btn btn-gold" href="{C4K_INSTA}" target="_blank" rel="noopener">Cards for Kids schreiben</a><a class="text-link" href="https://www.instagram.com/kinderkrebshilfe.saar/" target="_blank" rel="noopener">Kinderkrebshilfe Saar auf Instagram →</a></div>
      </div>
    </section>
  </div>
</main>'''
page(C4K, "Cards for Kids Saarbrücken: Karten spenden · NoGreedCards",
     "Cards for Kids sammelt Pokémon-Karten und andere Sachspenden für die Kinderkrebshilfe Saar. So funktioniert die Aktion und so machst du mit.",
     "c4k", c4k, jsonld=ld(krumen(C4K, "Cards for Kids")))
