(function(){
  var int=new Intl.NumberFormat('de-DE');
  function $(id){return document.getElementById(id);}

  // Einzelkarten: 80 % vom Cardmarket-Preis
  var cm=$('cm-price'), cmOut=$('calc-val');
  function single(){var v=ngcNum(cm.value);cmOut.textContent=v?ngcFmt(Math.round(v*100*NGC_PREISE.quote)):'–';}
  cm.addEventListener('input',single);single();

  // Bulk-Rechner nach Stückzahl: Common/Uncommon, Holo/Reverse, EX/V, Full Art
  var box=$('bulk-calc'), out=$('bulk-val'), hint=$('bulk-hint'), info=$('bulk-info'), hintText=hint.textContent;
  function bulk(){
    var m={}; NGC_SORTEN.forEach(function(k){ m[k]=Math.floor(ngcNum($('bc-'+k).value)); });
    var r=ngcBulk(m);
    NGC_SORTEN.forEach(function(k){ $('bc-'+k+'-v').textContent=ngcFmt(r[k]); });
    info.textContent = r.anzahl ? int.format(r.anzahl)+' Karten insgesamt.' : '';
    if (!r.ok){ out.textContent='–'; box.classList.add('bad'); hint.textContent='Ich kaufe Bulk ab '+int.format(NGC_PREISE.MIN)+' Karten an, alle Kategorien zusammen.'; return; }
    box.classList.remove('bad'); hint.textContent=hintText; out.textContent=ngcFmt(r.cent);
  }
  NGC_SORTEN.forEach(function(k){
    var el=$('bc-'+k);
    el.addEventListener('input',bulk);
    el.addEventListener('blur',function(){var n=Math.floor(ngcNum(el.value));el.value=n?int.format(n):'0';bulk();});
  });
  bulk();
})();
