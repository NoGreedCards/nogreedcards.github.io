(function(){
  var int=new Intl.NumberFormat('de-DE');
  function $(id){return document.getElementById(id);}

  // Einzelkarten: 80 % vom Cardmarket-Preis
  var cm=$('cm-price'), cmOut=$('calc-val');
  function single(){var v=ngcNum(cm.value);cmOut.textContent=v?ngcFmt(Math.round(v*100*NGC_PREISE.quote)):'–';}
  cm.addEventListener('input',single);single();

  // Statische WhatsApp-Knöpfe
  document.querySelectorAll('.wa-link[data-text]').forEach(function(a){ a.href=ngcWaLink(a.getAttribute('data-text')); });

  // Bulk-Rechner: "Ich zähle" (Stück, 1.000er-Schritte) oder "Ich wiege" (kg für C/U und Holo)
  var box=$('bulk-calc'), out=$('bulk-val'), hint=$('bulk-hint'), info=$('bulk-info'), hintText=hint.textContent;
  var NAMEN={cu:'Common & Uncommon', holo:'Holo & Reverse Holo', ex:'EX, V, GX, ex', fa:'Full Art'};
  var mode='stk';
  function wiegbar(k){ return mode==='kg' && NGC_WIEGBAR.indexOf(k)>=0; }
  function schritt(k){ return wiegbar(k) ? 0.5 : (NGC_WIEGBAR.indexOf(k)>=0 ? 1000 : 10); }
  function wert(k){ var v=$('bc-'+k).value; return wiegbar(k) ? ngcKg(v) : Math.floor(ngcNum(v)); }
  function karten(k){ return wiegbar(k) ? ngcKgZuKarten(wert(k)) : wert(k); }
  function zeig(k,x){ $('bc-'+k).value = wiegbar(k) ? (x?ngcKgFmt.format(x):'0') : int.format(x); }
  var last=null;
  function bulk(){
    var m={}; NGC_SORTEN.forEach(function(k){ m[k]=karten(k); });
    var r=ngcBulk(m); last=r;
    NGC_SORTEN.forEach(function(k){
      $('bc-'+k+'-v').textContent=ngcFmt(r[k]);
      var c=$('bc-'+k+'-c'); if(c) c.textContent = wiegbar(k) && m[k] ? 'ca. '+int.format(m[k])+' Karten' : '';
    });
    info.textContent = r.anzahl ? (mode==='kg'?'ca. ':'')+int.format(r.anzahl)+' Karten insgesamt.' : '';
    if (!r.ok){ out.textContent='–'; box.classList.add('bad'); hint.textContent='Ich kaufe Bulk ab '+int.format(NGC_PREISE.MIN)+' Karten an, alle Kategorien zusammen.'; }
    else { box.classList.remove('bad'); hint.textContent=hintText; out.textContent=ngcFmt(r.cent); }
    // Stapel auf der Bühne: gleiche Skala für alle, damit mehr Karten immer ein höherer Stapel sind
    document.querySelectorAll('.turm').forEach(function(t){
      var n=m[t.getAttribute('data-t')]||0;
      t.style.setProperty('--h', Math.min(1, Math.log(1+n)/Math.log(20001)).toFixed(3)); t.classList.toggle('leer', !n);
    });
    // Weiter zum Formular mit dieser Menge
    var q=['modus='+mode]; NGC_SORTEN.forEach(function(k){ q.push(k+'='+encodeURIComponent($('bc-'+k).value)); });
    $('bc-go').href='ankauf.html?'+q.join('&')+'#bulk';
    // WhatsApp-Nachricht mit der Schätzung
    var t='Hallo Steven, ich möchte Pokémon-Karten an NoGreedCards verkaufen.\n';
    NGC_SORTEN.forEach(function(k){ if(wert(k)) t+=NAMEN[k]+': '+(wiegbar(k)?ngcKgFmt.format(wert(k))+' kg':int.format(wert(k))+' Karten')+'\n'; });
    t+='Rechner-Schätzung: '+(r.ok?'ca. '+ngcFmt(r.cent):'unter 500 Karten');
    $('bc-wa').href=ngcWaLink(t);
  }
  function setMode(m, init){
    if (m===mode && !init) return;
    var alt={}; NGC_SORTEN.forEach(function(k){ alt[k]=karten(k); });
    mode=m;
    $('ct-stk').setAttribute('aria-selected', m==='stk'); $('ct-kg').setAttribute('aria-selected', m==='kg');
    NGC_SORTEN.forEach(function(k){
      var w=NGC_WIEGBAR.indexOf(k)>=0;
      $('bc-'+k+'-e').textContent = wiegbar(k) ? 'kg' : 'Stück';
      $('bc-'+k).setAttribute('inputmode', wiegbar(k)?'decimal':'numeric');
      if (w) zeig(k, m==='kg' ? ngcKartenZuKg(alt[k]) : alt[k]);
    });
    $('bc-unit').innerHTML = m==='kg'
      ? 'Wieg die Stapel ohne Hüllen und Alben, 100 Karten wiegen etwa 180 g. Die wenigen EX- und Full-Art-Karten zählst du einzeln. <a href="#sortieren" style="color:var(--gold-soft)">So sortierst du →</a>'
      : 'Mit + und − gehst du in 1.000er-Schritten, du kannst aber auch jede Zahl eintippen. <a href="#sortieren" style="color:var(--gold-soft)">So sortierst du →</a>';
    bulk();
  }
  $('ct-stk').addEventListener('click',function(){ setMode('stk'); });
  $('ct-kg').addEventListener('click',function(){ setMode('kg'); });
  NGC_SORTEN.forEach(function(k){
    var el=$('bc-'+k);
    el.addEventListener('input',bulk);
    el.addEventListener('blur',function(){ zeig(k, wert(k)); bulk(); });
    el.closest('.cr').querySelectorAll('.st-btn').forEach(function(b){
      b.addEventListener('click',function(){
        var s=schritt(k), x=wert(k)+(+b.getAttribute('data-d'))*s;
        x = Math.max(0, Math.round(x/s)*s);   // auf den Schritt einrasten
        zeig(k, Math.round(x*100)/100); bulk();
      });
    });
  });
  setMode('stk', true);

  // Textboxen tippen ihren Text einmal, sobald sie zu sehen sind (Text steht immer vollständig im HTML)
  if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion:reduce)').matches){
    var tippen=new IntersectionObserver(function(es){ es.forEach(function(e){
      if(!e.isIntersecting) return; tippen.unobserve(e.target);
      var el=e.target, t=el.textContent, n=0, h=el.offsetHeight; el.style.minHeight=h+'px'; el.setAttribute('aria-label',t);
      var a=document.createElement('span'), b=document.createElement('span'); b.style.opacity=0; el.textContent=''; var z=document.createElement('span'); z.append(a,b); el.append(z);
      var iv=setInterval(function(){ n++; a.textContent=t.slice(0,n); b.textContent=t.slice(n); if(n>=t.length){ clearInterval(iv); el.textContent=t; } },32);
    }); },{threshold:.6});
    document.querySelectorAll('[data-tippen]').forEach(function(el){ tippen.observe(el); });
  }

  // Handy-Knopfleiste: nur zeigen, wenn der Rechner nicht im Bild ist
  var leiste=$('leiste');
  if (leiste){
    var pruef=function(){ leiste.classList.toggle('da', box.getBoundingClientRect().bottom<0); };
    addEventListener('scroll', pruef, {passive:true}); addEventListener('resize', pruef); pruef();
  }
})();
