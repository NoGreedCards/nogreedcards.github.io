# Turnierseite der CollectorsGuild im Stil der übrigen Seiten (Kopf, Fuß und Grund-CSS kommen aus page()).
# Neuer Termin: in SEASON eintragen und "stand" weiterschieben ("war" = gespielt, "next" = als Nächstes).
PA_LIGA = "https://playagainst.xyz/e/collectors-guild"
PA_TURNIER_1 = "https://playagainst.xyz/e/collectors-guild/2026-12-27"
INSTAGRAM = "https://www.instagram.com/nogreedcards/"

T_KARTEN = '<img src="bilder/karte-holo.webp" alt="" width="420" height="587"><img src="bilder/karte-ex.webp" alt="" width="420" height="587">'
SEASON = [  # Feld auf der Karte, Datum, Name, Text, Stand
    ("#1", "So, 27.12.2026", "Turnier #1", "Gespielt mit 12 Leuten.", "war"),
    ("#2", "Termin folgt", "Turnier #2", "Swiss, Best of 3. Punkte für die Rangliste.", "next"),
    (T_KARTEN, "Termin folgt", "Trade Night", "Kostenlos. Tauschen ja, Verkaufen nein.", "handel"),
    ("#3", "Termin folgt", "Turnier #3", "Swiss, Best of 3. Punkte für die Rangliste.", ""),
    ("Top 8", "Termin folgt", "Finale", "Die Top 8 der Rangliste. Swiss, Best of 3, Ticket 9&nbsp;€.", "finale"),
]
def tu_season():
    return "".join(f'<li class="{s}"><span class="tu-feld" aria-hidden="true">{f}</span>'
                   + ('<em class="tu-next">Als Nächstes</em>' if s == "next" else "")
                   + f'<div><h3>{n}</h3><b>{d}</b><p>{t}</p></div></li>' for f, d, n, t, s in SEASON)

def tu_bloecke(voll, leer=0):
    return '<span class="tu-bl" aria-hidden="true">' + "<i></i>" * voll + '<i class="frei"></i>' * leer + "</span>"

T_BODY = f'''<main class="tu">
  <div class="buehne tu-kopf">
    <div class="wrap">
      <h1><em>CollectorsGuild</em><span>Pokémon-Turniere im Saarland</span></h1>
      <div>
        <p class="lead">Die Pokémon-TCG-Liga von NoGreedCards in der Trading Card Cave in Dillingen. Standard, Swiss, Best of 3: drei Turniere, eine Trade Night und ein Finale. Punkte und Rangliste laufen über PlayAgainst.</p>
        <div class="hero-actions"><a class="btn btn-gold" href="#anmeldung">Ticket &amp; Anmeldung</a><a class="btn btn-line" href="#season">Alle Termine</a></div>
      </div>
    </div>
    <img class="tu-tisch" src="bilder/spieltisch.webp" alt="Spieltisch mit zwei Matten, Kartenstapeln und Würfeln, zwei Karten stehen sich gegenüber" width="1870" height="860">
  </div>

  <section id="season" class="szene land"><div class="kulisse" aria-hidden="true"></div>
    <div class="wrap">
      <div class="sec-head">
        <h2>Drei Turniere, eine Trade Night, ein Finale</h2>
        <p class="lead">Turnier&nbsp;#1 ist gespielt. Die übrigen Termine stehen hier, sobald sie feststehen. Du musst nicht bei jedem Termin mitspielen.</p>
      </div>
      <div class="tu-karte">
        <svg viewBox="0 0 1000 200" preserveAspectRatio="none" aria-hidden="true"><path class="da" d="M100 160H200V100H300"/><path d="M300 100H400V130H500H600V70H700H800V20H900"/></svg>
        <ol>{tu_season()}</ol>
      </div>
    </div>
  </section>

  <section id="anmeldung" class="szene glatt">
    <div class="wrap tu-an">
      <div>
        <h2>Anmelden auf PlayAgainst</h2>
        <p class="lead">Auf PlayAgainst siehst du die freien Plätze und meldest dich an. Am Turniertag laufen dort auch Paarungen, Ergebnisse und die Rangliste der Season. Ein kostenloser Account reicht, eine App brauchst du nicht.</p>
        <ol class="steps">
          <li><b>Account anlegen</b><span>Kostenlos auf playagainst.xyz registrieren.</span></li>
          <li><b>Turnier wählen</b><span>Termin öffnen und anmelden. Ist es voll, rückst du von der Warteliste automatisch nach. Anmeldeschluss ist einen Tag vorher.</span></li>
          <li><b>Ticket bezahlen</b><span>9&nbsp;€ pro Termin, auch fürs Finale. Vorab per PayPal, dafür schreibst du mir auf Instagram. Oder vor Ort, bar oder per PayPal.</span></li>
          <li><b>Einchecken</b><span>Am Turniertag im Laden einchecken und losspielen.</span></li>
        </ol>
        <div class="hero-actions"><a class="btn btn-gold" href="{PA_LIGA}" target="_blank" rel="noopener">Zur Liga auf PlayAgainst&nbsp;↗</a><a class="text-link" href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram&nbsp;↗</a></div>
      </div>
      <div class="dlg tu-pa">
        <span class="tu-pa-kopf"><span>PlayAgainst</span><span>Beendet</span></span>
        <h3>Turnier #1</h3>
        <p>Sonntag, <span class="nb">27. Dezember 2026</span>, 14&nbsp;Uhr<br>Trading Card Cave, Dillingen</p>
        <p class="tu-voll"><b>12</b> von 16 Plätzen belegt</p>
        {tu_bloecke(12, 4)}
        <a class="btn btn-line" href="{PA_TURNIER_1}" target="_blank" rel="noopener">Ergebnisse ansehen&nbsp;↗</a>
      </div>
    </div>
  </section>

  <section id="termin" class="szene hell">
    <div class="wrap">
      <h2>So läuft ein Turniertag</h2>
      <div class="tu-tag">
        <figure class="tu-foto"><img src="fotos/turnier-spieltisch.jpg" alt="Laufendes Pokémon-TCG-Match auf einer Spielmatte mit Mega-Rayquaza ex und Terapagos ex" width="1200" height="900" loading="lazy"></figure>
        <dl>
          <div><dt>Ort</dt><dd>Trading Card Cave, Marktstraße&nbsp;13, Dillingen/Saar</dd></div>
          <div><dt>Format</dt><dd>Standard, Swiss, Best of 3. Höchstens 16&nbsp;Plätze.</dd></div>
          <div><dt>Startzeit</dt><dd>Steht beim jeweiligen Termin auf PlayAgainst.</dd></div>
          <div><dt>Mitbringen</dt><dd>Dein Standard-Deck in Hüllen, Schadensmarker und Münze oder Würfel.</dd></div>
        </dl>
      </div>
      <div class="tu-mehr">
        <div>
          <h3>Wie viele Runden?</h3>
          <ul class="tu-runden">
            <li><span>4 bis 8 Leute</span>{tu_bloecke(3)}<b>3 Runden</b></li>
            <li><span>9 bis 12 Leute</span>{tu_bloecke(4)}<b>4 Runden</b></li>
            <li><span>13 bis 16 Leute</span>{tu_bloecke(5)}<b>5 Runden</b></li>
          </ul>
          <p>Unter 4 Anmeldungen wird abgesagt und das Ticket erstattet.</p>
        </div>
        <div class="tu-preise">
          <img src="fotos/booster-und-boosterbundle.jpg" alt="Booster aus Delta-Herrschaft und ein Boosterbundle Reisegefährten" width="1200" height="900" loading="lazy">
          <div><h3>Tickets werden zu Preisen</h3><p>Was wir mit den Tickets einnehmen, stecken wir wieder in Preise für euch.</p></div>
        </div>
      </div>
    </div>
  </section>

  __CLIP__<section id="punkte" class="szene land"><div class="kulisse" aria-hidden="true"></div>
    <div class="wrap">
      <div class="sec-head">
        <h2>So sammelst du Punkte</h2>
        <p class="lead">Platz&nbsp;1 bekommt so viele Punkte, wie Leute mitspielen. Jeder weitere Platz bekommt einen weniger. Dazu gibt es 2&nbsp;Punkte fürs Mitspielen.</p>
      </div>
      <div class="tu-pkt">
        <table class="vk-tab">
          <thead><tr><th>Bei 16 Leuten</th><th>Platz</th><th>Mitspielen</th><th>Punkte</th></tr></thead>
          <tbody>
            <tr><th>Platz 1</th><td>16</td><td>+2</td><td>18</td></tr>
            <tr><th>Platz 2</th><td>15</td><td>+2</td><td>17</td></tr>
            <tr><th>Platz 8</th><td>9</td><td>+2</td><td>11</td></tr>
            <tr><th>Platz 16</th><td>1</td><td>+2</td><td>3</td></tr>
          </tbody>
        </table>
        <div class="tu-regeln">
          <h3>Deine besten 2 Turniere zählen</h3>
          <p>Größere Turniere bringen mehr Punkte, kleine weniger. Die Rangliste steht auf PlayAgainst.</p>
          <h3>Die Top 8 spielen das Finale</h3>
          <p class="tu-top"><span class="tu-bl acht" aria-hidden="true">{"".join(f"<i>{n}</i>" for n in range(1, 9))}<i class="frei">9</i><i class="frei">10</i></span>Sagt jemand ab, rückt Platz&nbsp;9 nach, dann Platz&nbsp;10. Gespielt wird wie sonst auch: Swiss, Best of 3.</p>
          <p class="tu-klein">Disqualifikation: 0&nbsp;Punkte für das Turnier, je nach Fall Bann für die Season. Die Regeln ändern sich während der Season nicht.</p>
          <a class="btn btn-line" href="{PA_LIGA}" target="_blank" rel="noopener">Rangliste ansehen&nbsp;↗</a>
        </div>
      </div>
    </div>
  </section>

  <section id="los" class="szene glatt">
    <div class="wrap st-los">
      <h2>Noch nie ein Turnier gespielt?<br>Anfänger sind willkommen.</h2>
      <a class="btn btn-gold" href="{INSTAGRAM}" target="_blank" rel="noopener">Auf Instagram fragen&nbsp;↗</a>
    </div>
  </section>
</main>'''

T_CLIP = '''<section id="clip-sec" class="szene">
    <div class="wrap">
      <figure class="c4k-film">
        <video id="clip" muted playsinline preload="metadata" poster="video/stuttgart-regional-2026.jpg" width="1280" height="528" aria-label="Drei Leinwände über der Bühne der Stuttgart Regional Championships"><source src="video/stuttgart-regional-2026.mp4" type="video/mp4"></video>
        <figcaption>Stuttgart Regional Championships 2026</figcaption>
      </figure>
    </div>
  </section>

  '''

# Kurzer Clip ohne Ton: läuft einmal, sobald er im Bild ist, und bleibt dann auf dem letzten Bild stehen
T_JS = r"""(function(){
  var v=document.getElementById('clip');
  if(v && 'IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches){
    new IntersectionObserver(function(e){ if(e[0].isIntersecting){ v.currentTime=0; var p=v.play(); if(p) p.catch(function(){}); } else v.pause(); },{threshold:.6}).observe(v);
  }
})();"""

page("turniere.html", "Pokémon-Turniere im Saarland: CollectorsGuild-Liga in Dillingen",
     "Pokémon-TCG-Turniere im Saarland: die CollectorsGuild-Liga in der Trading Card Cave in Dillingen. Standard, Swiss, Best of 3, Ticket 9 €. Termine, Punkte und Anmeldung.",
     "turniere", T_BODY.replace("__CLIP__", T_CLIP), T_JS, bild="vorschau-turniere.jpg", css=read("turniere.css"))
