// PREISE in Cent je Karte. Seit 22.12.2026: Bulk nach Stückzahl und Kategorie statt nach Gewicht.
// Gleiche Werte stehen in den Preis-Kacheln auf der Startseite. Formular und Bulk-Wert-Seite rechnen daraus.
var NGC_PREISE = {
  MIN: 500,          // Mindestmenge Bulk in Karten, alle Kategorien zusammen
  cu: 1.5,           // Common & Uncommon: 1,5 ct je Karte = 15 € je 1.000
  holo: 4,           // Holo & Reverse Holo: 4 ct je Karte = 40 € je 1.000
  ex: 40,            // EX, V, GX, VMAX, VSTAR, ex: 0,40 € je Karte
  fa: 50,            // Full Art: 0,50 € je Karte
  quote: 0.8         // Einzelkarten: 80 % vom Cardmarket-Preis
};
var NGC_SORTEN = ['cu','holo','ex','fa'];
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
var ngcEur=new Intl.NumberFormat('de-DE',{style:'currency',currency:'EUR'});
function ngcFmt(cent){ return ngcEur.format(cent/100); }
