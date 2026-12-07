(function(){
  var int=new Intl.NumberFormat('de-DE');
  function $(id){return document.getElementById(id);}

  // Einzelkarten: 70 % vom Cardmarket-Preis
  var cm=$('cm-price'), cmOut=$('calc-val');
  function single(){var v=ngcNum(cm.value);cmOut.textContent=v?ngcFmt(Math.round(v*100*NGC_PREISE.quote)):'–';}
  cm.addEventListener('input',single);single();

  // Bulk-Rechner nach Gewicht: deutsch, englisch, Prize Pack
  var box=$('bulk-calc'), out=$('bulk-val'), hint=$('bulk-hint'), info=$('bulk-info'), hintText=hint.textContent;
  var ids=['de','en','pp'];
  function bulk(){
    var m={}; ids.forEach(function(k){ m[k]=ngcKg($('bc-'+k).value); });
    var r=ngcBulk(m);
    ids.forEach(function(k){ $('bc-'+k+'-v').textContent=ngcFmt(r[k]); });
    info.textContent = r.kg ? ngcKgFmt.format(r.kg)+' kg sind etwa '+int.format(r.karten)+' Karten.' : '';
    if (!r.ok){ out.textContent='–'; box.classList.add('bad'); hint.textContent='Ich kaufe Bulk ab '+int.format(NGC_PREISE.MIN)+' Karten an, das sind etwa '+ngcKgFmt.format(NGC_MIN_KG)+' kg.'; return; }
    box.classList.remove('bad'); hint.textContent=hintText; out.textContent=ngcFmt(r.cent);
  }
  ids.forEach(function(k){
    var el=$('bc-'+k);
    el.addEventListener('input',bulk);
    el.addEventListener('blur',function(){var n=ngcKg(el.value);el.value=n?ngcKgFmt.format(n):'';bulk();});
  });
  bulk();
})();
