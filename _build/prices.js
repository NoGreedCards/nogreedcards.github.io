// PREISE in Cent je Karte. Seit 22.12.2026: Bulk nach Stückzahl und Kategorie statt nach Gewicht.
// Gleiche Werte stehen in den Preis-Kacheln auf der Startseite. Formular und Bulk-Wert-Seite rechnen daraus.
var NGC_PREISE = {
  MIN: 500,          // Mindestmenge Bulk in Karten, alle Kategorien zusammen
  cu: 1.5,           // Common & Uncommon: 1,5 ct je Karte = 15 € je 1.000
  holo: 4,           // Holo & Reverse Holo: 4 ct je Karte = 40 € je 1.000
  ex: 40,            // EX, V, GX, VMAX, VSTAR, ex: 0,40 € je Karte
  fa: 50,            // Full Art: 0,50 € je Karte
  gKarte: 1.8,       // 100 Karten wiegen etwa 180 g (nur zum Umrechnen beim Wiegen)
  quote: 0.8         // Einzelkarten: 80 % vom Cardmarket-Preis
};
var NGC_SORTEN = ['cu','holo','ex','fa'];
var NGC_WIEGBAR = ['cu','holo'];   // diese Kategorien kann man auch in kg angeben
// WhatsApp-Business-Nummer im internationalen Format ohne + und Leerzeichen, z. B. "4915123456789".
// Leer = Link öffnet WhatsApp ohne festen Empfänger (nur für die Vorschau).
var NGC_WA = "4915679839831";
// Zahl mit Tausenderpunkt (Stückzahlen, Euro)
function ngcNum(s){ var v=parseFloat(String(s).replace(/\./g,'').replace(',','.')); return isFinite(v)&&v>0?v:0; }
// m: {cu, holo, ex, fa} in Karten -> Teilbeträge in Cent, Anzahl, Summe
function ngcBulk(m){
  var P=NGC_PREISE, r={anzahl:0, cent:0};
  NGC_SORTEN.forEach(function(k){
    var n=Math.floor(m[k]||0);
    r[k]=Math.round(n*P[k]); r.anzahl+=n; r.cent+=r[k];
  });
  r.ok = r.anzahl>=P.MIN;
  return r;
}
// Kilogramm: Komma oder Punkt als Dezimalzeichen
function ngcKg(s){ var v=parseFloat(String(s).replace(/\s|kg/gi,'').replace(',','.')); return isFinite(v)&&v>0?Math.round(v*100)/100:0; }
function ngcKgZuKarten(kg){ return Math.round(kg*1000/NGC_PREISE.gKarte/10)*10; }
function ngcKartenZuKg(n){ return Math.round(n*NGC_PREISE.gKarte/100)/10; }
var ngcKgFmt=new Intl.NumberFormat('de-DE',{maximumFractionDigits:2});
// WhatsApp-Link mit vorausgefülltem Text
function ngcWaLink(text){ return 'https://wa.me/'+NGC_WA+(text?'?text='+encodeURIComponent(text):''); }
var ngcEur=new Intl.NumberFormat('de-DE',{style:'currency',currency:'EUR'});
function ngcFmt(cent){ return ngcEur.format(cent/100); }
