// PREISE in Cent je Kilogramm Karten (ohne Verpackung, Hüllen, Alben). Seit 07.12.2026: Bulk nach Gewicht, ohne Sortieren.
// Gleiche Werte stehen in der Preistabelle auf der Startseite.
var NGC_PREISE = {
  MIN: 500,          // Mindestmenge Bulk in Karten, alle Sorten zusammen
  gKarte: 1.8,       // 100 Karten wiegen etwa 180 g
  de: 400,           // deutscher Bulk, 4,00 € je kg
  en: 250,           // englischer Bulk, 2,50 € je kg
  pp: 500,           // Prize-Pack-Bulk, 5,00 € je kg
  quote: 0.7         // Einzelkarten: 70 % vom Cardmarket-Preis
};
// Zahl mit Tausenderpunkt (Stückzahlen, Euro)
function ngcNum(s){ var v=parseFloat(String(s).replace(/\./g,'').replace(',','.')); return isFinite(v)&&v>0?v:0; }
// Kilogramm: Komma oder Punkt als Dezimalzeichen
function ngcKg(s){ var v=parseFloat(String(s).replace(/\s|kg/gi,'').replace(',','.')); return isFinite(v)&&v>0?Math.round(v*100)/100:0; }
var NGC_MIN_KG = Math.round(NGC_PREISE.MIN*NGC_PREISE.gKarte/100)/10;   // 0,9 kg
// m: {de, en, pp} in kg -> Teilbeträge in Cent, Gewicht, Summe
function ngcBulk(m){
  var P=NGC_PREISE, r={};
  r.de=Math.round((m.de||0)*P.de); r.en=Math.round((m.en||0)*P.en); r.pp=Math.round((m.pp||0)*P.pp);
  r.kg=Math.round(((m.de||0)+(m.en||0)+(m.pp||0))*100)/100;
  r.karten=Math.round(r.kg*1000/P.gKarte/50)*50;
  r.cent=r.de+r.en+r.pp;
  r.ok = r.kg>=NGC_MIN_KG;
  return r;
}
var ngcEur=new Intl.NumberFormat('de-DE',{style:'currency',currency:'EUR'});
var ngcKgFmt=new Intl.NumberFormat('de-DE',{maximumFractionDigits:2});
function ngcFmt(cent){ return ngcEur.format(cent/100); }
