"""Baut die Website. Aufruf: python3 build.py <repo-ausgabe> <artifact-ausgabe>"""
import sys, os

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_OUT, ART_OUT = sys.argv[1], sys.argv[2]
read = lambda n: open(os.path.join(HERE, n), encoding="utf-8").read()

BASE_CSS = read("base.css")

EXTRA_CSS = r"""
[hidden]{display:none!important}
/* ---- Unterseiten ---- */
.page-hero{padding-block:56px 32px;display:grid;gap:14px}
.page-hero h1{font-size:clamp(36px,5.6vw,60px);font-weight:800;font-stretch:118%}
.page-hero h1 em{font-style:normal;color:var(--gold)}
.crumbs{font-size:13px;color:var(--muted)}
.crumbs a{color:var(--muted)}
nav a[aria-current="page"]{color:var(--gold-soft)}

/* Fortschritt: die 5 Stationen des Ankaufs */
.stepper{display:grid;grid-template-columns:repeat(5,1fr);gap:8px;margin:0;padding:0;list-style:none}
.stepper li{display:grid;gap:8px;font-size:13px;color:var(--muted);min-width:0}
.stepper li::before{content:"";height:3px;border-radius:2px;background:var(--line)}
.stepper li.done::before{background:color-mix(in srgb, var(--gold) 55%, var(--line))}
.stepper li.now::before{background:var(--gold)}
.stepper li.now{color:var(--fg);font-weight:600}
.stepper b{font-family:var(--font-mono);font-weight:400;font-size:11px;letter-spacing:.08em;color:var(--gold)}
@media (max-width:560px){ .stepper span{display:none} .stepper li.now span{display:inline} }

/* Formular */
.form-grid{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,.8fr);gap:32px;align-items:start;padding-bottom:80px}
@media (max-width:900px){ .form-grid{grid-template-columns:1fr} }
form{display:grid;gap:28px}
fieldset{border:1px solid var(--line-soft);border-radius:var(--r);background:var(--panel);padding:24px;margin:0;display:grid;gap:18px;min-width:0}
legend{font-family:var(--font-display);font-stretch:112%;font-weight:800;font-size:18px;padding:0 8px;margin-left:-8px}
.row2{display:grid;grid-template-columns:1fr 1fr;gap:16px}
@media (max-width:560px){ .row2{grid-template-columns:1fr} }
.f{display:grid;gap:6px;min-width:0}
.f > span{font-size:14px;font-weight:500}
.f small{font-size:12px;color:var(--muted)}
.f input,.f select,.f textarea{font:inherit;font-size:15px;color:var(--fg);background:var(--bg);border:1px solid var(--line);border-radius:8px;padding:11px 12px;width:100%;min-width:0}
.f textarea{min-height:130px;resize:vertical;font-family:var(--font-mono);font-weight:var(--mono-w);font-size:14px}
.f input:focus,.f select:focus,.f textarea:focus{outline:none;border-color:var(--gold)}
.f.bad input{border-color:var(--warn)}
.err{font-size:13px;color:var(--warn)}
.opts{display:flex;flex-wrap:wrap;gap:10px}
.opt{position:relative}
.opt input{position:absolute;opacity:0;inset:0;cursor:pointer}
.opt > span{display:block;padding:10px 14px;border:1px solid var(--line);border-radius:8px;font-size:14px;cursor:pointer;transition:border-color .15s, background .15s}
.opt input:checked + span{border-color:var(--gold);background:color-mix(in srgb, var(--gold) 12%, transparent);color:var(--gold-soft)}
.opt input:focus-visible + span{outline:2px solid var(--green);outline-offset:2px}
.opt-tag{font-style:normal;font-weight:400;color:var(--muted);font-size:12px}
.check{display:flex;gap:10px;align-items:flex-start;font-size:14px;color:var(--muted)}
.check input{margin-top:4px;accent-color:var(--gold)}
.tabs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
@media (max-width:640px){ .tabs{grid-template-columns:1fr} }
.tab{font:inherit;text-align:left;cursor:pointer;background:var(--panel);border:1px solid var(--line);border-radius:var(--r);padding:16px 18px;color:var(--fg);display:grid;gap:4px}
.tab b{font-family:var(--font-display);font-stretch:112%;font-size:17px}
.tab span{font-size:13px;color:var(--muted)}
.tab[aria-selected="true"]{border-color:var(--gold);background:color-mix(in srgb, var(--gold) 9%, var(--panel))}
.submit-row{display:flex;flex-wrap:wrap;gap:16px;align-items:center}
.demo-note{font-size:13px;color:var(--muted)}
.side{position:sticky;top:96px;display:grid;gap:16px}
.side .receipt{padding:22px}
.side-note{font-size:14px;color:var(--muted);border-left:2px solid var(--line);padding-left:14px;display:grid;gap:6px}
.side-note b{color:var(--fg);font-weight:600}

/* Zeitleiste und Karten */
.timeline{list-style:none;margin:0;padding:0;display:grid;gap:0}
.timeline > li{display:grid;grid-template-columns:56px minmax(0,1fr);gap:20px;padding-bottom:36px;position:relative}
.timeline > li::before{content:"";position:absolute;left:27px;top:44px;bottom:0;border-left:1px dashed var(--line)}
.timeline > li:last-child::before{display:none}
.t-num{width:56px;height:56px;border-radius:50%;border:2px solid var(--gold);display:grid;place-items:center;font-family:var(--font-mono);font-weight:var(--mono-w);color:var(--gold);background:var(--bg)}
.t-body{display:grid;gap:8px;padding-top:6px}
.t-body h3{font-size:22px}
.t-body p{color:var(--muted);max-width:62ch}
.t-meta{display:flex;flex-wrap:wrap;gap:8px}
.t-meta .chip{white-space:normal}
.card{background:var(--panel);border:1px solid var(--line-soft);border-radius:var(--r);padding:24px;display:grid;gap:12px;min-width:0}
.card p,.card li{color:var(--muted)}
.card ul{margin:0;padding-left:18px;display:grid;gap:6px}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
@media (max-width:860px){ .grid2,.grid3{grid-template-columns:1fr} }
.terms{counter-reset:t;display:grid;gap:14px;margin:0;padding:0;list-style:none;max-width:72ch}
.terms li{counter-increment:t;display:grid;grid-template-columns:40px 1fr;gap:12px;color:var(--muted)}
.terms li::before{content:"§" counter(t);font-family:var(--font-mono);font-weight:var(--mono-w);color:var(--gold)}
.terms b{color:var(--fg);font-weight:600}
details{border-bottom:1px dashed var(--line);padding-block:16px}
summary{cursor:pointer;font-weight:600;list-style:none;display:flex;justify-content:space-between;gap:16px}
summary::-webkit-details-marker{display:none}
summary::after{content:"+";font-family:var(--font-mono);font-weight:var(--mono-w);color:var(--gold)}
details[open] summary::after{content:"–"}
details p{color:var(--muted);margin-top:10px;max-width:66ch}
.ticket{border:1px dashed var(--gold);border-radius:var(--r);padding:24px;display:grid;gap:6px;background:var(--panel)}
.ticket .id{font-family:var(--font-mono);font-weight:var(--mono-w);font-size:clamp(24px,4vw,34px);color:var(--gold);letter-spacing:.04em}
.summary{display:grid;gap:0;margin:0}
.summary div{display:flex;justify-content:space-between;gap:16px;padding-block:10px;border-bottom:1px dashed var(--line-soft);font-size:15px}
.summary dt{color:var(--muted)}
.summary dd{margin:0;text-align:right;font-family:var(--font-mono);font-weight:var(--mono-w);font-size:14px;overflow-wrap:anywhere}
.summary.nums dd{white-space:nowrap}
.dd-sub{display:block;font-size:12px;color:var(--muted);white-space:nowrap}
.callout{border:1px solid color-mix(in srgb, var(--warn) 50%, transparent);background:color-mix(in srgb, var(--warn) 9%, transparent);border-radius:var(--r);padding:16px 18px;font-size:15px}
.callout b{color:var(--fg)}

/* Rechner mit Kategorien, Vertrauen, Sortierhilfe, Zwei-Schritt-Formular */
.text-link{font:inherit;font-weight:600;background:none;border:0;padding:0;cursor:pointer;color:var(--gold-soft);text-decoration:none}
.text-link:hover{text-decoration:underline}
.hero-actions{align-items:center}
.hero-actions .text-link{padding:12px 4px}
@media (max-width:420px){ header .btn-sm{white-space:nowrap;padding-inline:12px} header .brand span{font-size:15px} }
.seg{padding-top:14px}
.seg .opt{flex:1}
.seg .opt > span{text-align:center;padding:8px 10px}
.calc-row{display:grid;grid-template-columns:minmax(0,1fr) 92px 70px;gap:10px;align-items:center;padding-block:8px;font-size:14px}
.calc-row > span:first-child{display:grid;gap:2px}
.calc-row small{font-size:12px;color:var(--muted)}
.calc-row .field input{font-size:16px;padding-block:7px;text-align:right}
.calc-row > .mono{text-align:right;font-size:14px}
#bc-rows{padding-block:10px 6px}
.calc-row{grid-template-columns:minmax(0,1fr) 104px 70px}
.f .n-field{display:flex;align-items:center;gap:6px}
.f .n-field input{text-align:right}
.f .n-field span{font-size:14px;color:var(--muted)}
#bulk-calc.bad .receipt-foot#bulk-hint{color:var(--warn)}
.bonus{color:var(--green)}
.bonus:empty{display:none}
.trustband{border-top:1px solid var(--line-soft);padding-block:28px}
.trust-grid{display:grid;grid-template-columns:minmax(0,1.5fr) repeat(2,minmax(0,.8fr)) minmax(0,1.3fr);gap:16px;align-items:stretch}
@media (max-width:980px){ .trust-grid{grid-template-columns:1fr 1fr} }
@media (max-width:560px){ .trust-grid{grid-template-columns:1fr} }
.who{display:flex;gap:14px;align-items:center}
.who div,.promise{display:grid;gap:4px;font-size:14px;color:var(--muted)}
.who b,.promise b{color:var(--fg);font-weight:600;font-size:15px}
.avatar{flex:none;width:52px;height:52px;border-radius:50%;display:grid;place-items:center;background:var(--panel);border:2px solid var(--gold);font-family:var(--font-display);font-weight:800;font-size:22px;color:var(--gold)}
.mini-score{display:grid;gap:4px;align-content:center;background:var(--panel);border:1px solid var(--line-soft);border-radius:var(--r);padding:14px 16px;text-decoration:none;font-size:13px;color:var(--muted);transition:border-color .15s}
.mini-score:hover{border-color:var(--gold)}
.mini-score b{font-family:var(--font-display);font-stretch:112%;font-size:18px;color:var(--fg)}
.promise{border-left:2px solid var(--green);padding-left:14px;align-content:center}
.promise a{color:var(--gold-soft)}
.sort-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
@media (max-width:980px){ .sort-grid{grid-template-columns:1fr 1fr} }
@media (max-width:560px){ .sort-grid{grid-template-columns:1fr} }
.sym{font-family:var(--font-mono);font-weight:var(--mono-w);font-size:22px;color:var(--gold)}
.sort-grid h3{font-size:19px}
.rate-grid{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px}
@media (max-width:1080px){ .rate-grid{grid-template-columns:repeat(3,minmax(0,1fr))} }
@media (max-width:620px){ .rate-grid{grid-template-columns:1fr 1fr;gap:12px} }
.rate-tile{gap:8px;align-content:start}
.rate-tile h3{font-size:16px;line-height:1.25;min-height:2.5em}
@media (max-width:1080px){ .rt-gold{grid-column:span 2} }
@media (max-width:620px){ .rt-gold{grid-column:1 / -1} }
@media (min-width:981px){ .sort-grid h3{min-height:2.5em} }
.path-list{list-style:none;margin:0;padding:0;display:grid;gap:8px;font-size:14px;color:var(--muted)}
.path-list li{display:flex;gap:8px;align-items:flex-start}
.path-list svg{flex:none;width:16px;height:16px;margin-top:3px}
.rt-price{font-family:var(--font-display);font-weight:800;font-size:clamp(28px,3.4vw,38px);line-height:1;color:var(--gold);font-variant-numeric:tabular-nums;margin-top:4px}
.rt-unit{font-size:13px;color:var(--muted);line-height:1.4}
.rt-gold{border-color:color-mix(in srgb, var(--gold) 45%, transparent)}
@media (max-width:620px){ .rate-tile{padding:16px} .rate-tile h3{font-size:15px} }
/* Bulk-Rechner mit zwei Wegen: zählen oder wiegen */
.calc-q{margin:16px 0 8px;font-size:14px;font-weight:600;color:var(--fg)}
.calc-tabs{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.calc-tab{font:inherit;text-align:left;cursor:pointer;background:var(--bg);border:1px solid var(--line);border-radius:12px;padding:10px 12px;color:var(--fg);display:grid;gap:2px;transition:border-color .15s, background .15s}
.calc-tab b{font-size:15px;display:flex;align-items:center;gap:6px}
.ic{width:16px;height:16px;flex:none;vertical-align:-3px}
.opt .ic{margin-right:6px}
.qty .field input{flex:1 1 0;width:0;min-width:0}
.st-unit{flex:none}
.calc-tab span{font-size:12px;color:var(--muted)}
.calc-tab:hover{border-color:color-mix(in srgb, var(--gold) 60%, var(--line))}
.calc-tab[aria-selected="true"]{border-color:var(--gold);background:color-mix(in srgb, var(--gold) 13%, transparent)}
.calc-tab[aria-selected="true"] b{color:var(--gold-soft)}
.cr{display:grid;grid-template-columns:minmax(0,1fr) auto;grid-template-areas:"name val" "step step" "conv conv";gap:6px 10px;padding-block:10px;border-bottom:1px dashed var(--line-soft)}
.cr-name{grid-area:name;display:grid;gap:2px;font-size:14px}
.cr-name small{font-size:12px;color:var(--muted)}
.cr-val{grid-area:val;align-self:start;font-size:15px;text-align:right;white-space:nowrap}
.qty{grid-area:step;display:grid;grid-template-columns:44px minmax(0,1fr) 44px;gap:8px}
.st-btn{font:inherit;font-size:22px;line-height:1;height:44px;border-radius:10px;border:1px solid var(--line);background:var(--bg);color:var(--fg);cursor:pointer;transition:border-color .15s, transform .1s}
.st-btn:hover{border-color:var(--gold)}
.st-btn:active{transform:scale(.95)}
.qty .field{flex:none}
.qty .field input{text-align:right;font-size:17px;padding-block:9px}
.st-unit{font-size:13px;color:var(--muted);padding-left:6px;min-width:38px}
.cr-conv{grid-area:conv;font-size:12px;color:var(--gold-soft)}
.cr-conv:empty{display:none}
.calc-cta{display:grid;gap:10px;margin-top:18px}
.calc-cta .btn{justify-content:center}
.btn-wa{color:#05301c;background:linear-gradient(160deg,#bff6d4 0%,#62d394 45%,#22b263 100%);border-color:rgba(255,255,255,.55);box-shadow:inset 0 1px 0 rgba(255,255,255,.7),0 6px 16px -8px rgba(34,178,99,.8)}
.btn-wa:hover{filter:brightness(1.06)}
.wa-ic{width:20px;height:20px;flex:none}
.btn-wa-lg{font-size:17px;padding:16px 26px}
/* WhatsApp-Bereich */
.wa-box{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:32px;align-items:center;padding:clamp(24px,4vw,44px);border-radius:var(--r-lg, 18px);border:1px solid color-mix(in srgb, #22b263 45%, transparent);background:linear-gradient(150deg,rgba(34,178,99,.15),rgba(255,255,255,.04) 60%)}
@media (max-width:860px){ .wa-box{grid-template-columns:1fr;gap:22px} }
.wa-box h2{margin-top:10px}
.wa-box .lead{margin-top:14px}
.wa-steps{list-style:none;margin:20px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:10px}
.wa-steps li{display:flex;align-items:center;gap:8px;font-size:14px;background:rgba(255,255,255,.05);border:1px solid var(--line-soft);border-radius:999px;padding:6px 14px 6px 6px}
.wa-steps b{width:26px;height:26px;border-radius:50%;display:grid;place-items:center;background:#22b263;color:#05301c;font-size:13px}
.wa-act{display:grid;gap:12px;justify-items:start}
.wa-act small{font-size:13px;color:var(--muted)}
.wa-mini{display:flex;flex-wrap:wrap;align-items:center;gap:10px 16px;margin-top:14px;padding:12px 16px;border:1px solid color-mix(in srgb, #22b263 40%, transparent);border-radius:12px;background:rgba(34,178,99,.08);font-size:14px}
.wa-mini .btn{padding:9px 16px;font-size:14px}
.f small .conv{font-weight:500;color:var(--gold-soft)}
@media (min-width:861px){ .hero{align-items:start} .hero > div:first-child{position:sticky;top:110px;padding-top:8px} }
@media (min-width:861px){ .hero{grid-template-columns:minmax(0,1.08fr) minmax(0,1fr)} }
@media (min-width:1100px){
  .cr{grid-template-columns:minmax(0,1fr) 208px 66px;grid-template-areas:"name step val" "conv conv conv";align-items:center;padding-block:8px}
  .cr-val{align-self:center}
  .qty{grid-template-columns:40px minmax(0,1fr) 40px;gap:6px}
  .st-btn{height:40px;font-size:20px}
  .qty .field{padding-inline:8px 10px}
  .qty .field input{font-size:16px;padding-block:8px}
  .st-unit{min-width:0;font-size:12px}
  .cr-conv{text-align:right}
}
.sort-foot{margin-top:24px;color:var(--muted)}
.source-note{margin-top:32px;border-top:1px dashed var(--line);border-bottom:0}
.source-note a{color:var(--gold-soft)}
.part{display:grid;gap:28px}
.part-head{display:grid;grid-template-columns:auto 1fr;gap:4px 14px;align-items:baseline}
.part-head b{font-family:var(--font-display);font-stretch:112%;font-size:20px}
.part-bar{grid-column:1 / -1;height:3px;background:var(--line);border-radius:2px;overflow:hidden}
.part-bar i{display:block;height:100%;background:var(--gold)}
.row3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
@media (max-width:640px){ .row3{grid-template-columns:1fr} }
.row4{display:grid;grid-template-columns:1fr 1fr;gap:16px}
@media (max-width:420px){ .row4{grid-template-columns:1fr} }
#f-menge:has(.err[hidden]){display:none}

/* Rechtstexte */
.legal{max-width:72ch;display:grid;gap:14px;padding-bottom:80px;color:var(--muted)}
.legal h2{font-size:22px;color:var(--fg);margin-top:22px}
.legal h3{font-size:17px;color:var(--fg);margin-top:8px}
.legal b{color:var(--fg);font-weight:600}
.legal a{color:var(--gold-soft)}
.legal ul{margin:0;padding-left:20px;display:grid;gap:6px}
.legal address{font-style:normal;color:var(--fg);line-height:1.6}
.reviews-main{grid-template-columns:minmax(0,2.2fr) minmax(0,1fr);align-items:start}
@media (max-width:860px){ .reviews-main{grid-template-columns:1fr} }
.ebay-box{background:var(--panel);border:1px solid var(--line-soft);border-radius:var(--r);padding:28px;display:grid;gap:8px;min-width:0}
.ebay-head{display:grid;grid-template-columns:auto 1fr;gap:6px 24px;align-items:center;padding-bottom:8px}
.ebay-head > div{display:grid;gap:4px}
.ebay-head .score-num{grid-row:auto}
@media (max-width:560px){ .ebay-head{grid-template-columns:1fr} .ebay-head .score-num{font-size:44px} .ebay-box{padding:20px} }
.stars{grid-column:1 / -1;font-size:13px;color:var(--muted)}
.stars span{color:var(--gold);letter-spacing:2px;margin-right:6px}
.ebay-head .score-name{font-family:var(--font-display);font-stretch:112%;font-weight:800;font-size:22px}
.ebay-box .quotes{grid-template-columns:1fr;gap:16px}
.ebay-box .score-link{text-decoration:none}
.ebay-box .score-link:hover span:first-child{text-decoration:underline}
.score-stack{display:grid;gap:20px;align-content:start;min-width:0}
.score-cm{padding:20px;gap:4px 16px}
.score-cm .score-num{font-size:34px}
.score-cm .score-name{font-size:15px}
.score-cm .score-meta{font-size:13px}
.quotes .quote{margin:0;border-left-color:var(--gold)}
.quotes .quote p{font-size:17px;color:var(--fg)}

/* ---- Detailkorrekturen 11.11.2026 ---- */
.nobr{white-space:nowrap}
[id]{scroll-margin-top:96px}
.card{align-content:start}
.stepper li{align-content:start}
.sym{display:block;height:28px;line-height:28px}
.sort-grid .card{gap:14px}
.legal{max-width:1120px}
.legal > *{max-width:72ch}
.terms li{grid-template-columns:48px 1fr}
.terms li::before{content:"§\00a0" counter(t)}
.promise{border-left-color:var(--gold)}
.side-note{border-left-color:color-mix(in srgb, var(--gold) 45%, var(--line))}
.t-body > b{color:var(--fg);font-weight:600;font-size:16px}
.receipt-head{flex-wrap:wrap;gap:6px 12px}
.receipt-head > *{white-space:nowrap}
.score-cm{grid-template-columns:1fr;align-content:start}
.score-cm .score-num{grid-row:auto;margin-bottom:6px}
@media (max-width:560px){
  .big small{display:block;margin:8px 0 0;font-size:16px}
  .tab{padding:12px 16px}
  .card p,.card li,.path p,.legal p,.legal li,.f small{hyphens:auto;-webkit-hyphens:auto}
}

/* ---- Feinschliff ---- */
::selection{background:color-mix(in srgb, var(--gold) 35%, transparent);color:var(--fg)}
p,li,.lead,small{text-wrap:pretty}
a{text-underline-offset:3px;text-decoration-thickness:1px}
section{padding-block:clamp(56px, 8vw, 88px)}
.card,.path,.ebay-box,fieldset,.tab,.mini-score,.score{box-shadow:inset 0 1px 0 rgba(255,255,255,.035)}
.btn:active{transform:translateY(0) scale(.98)}
.tab{transition:border-color .15s, background .15s}
.tab:hover,.opt > span:hover{border-color:color-mix(in srgb, var(--gold) 55%, var(--line))}
.path{transition:border-color .2s}
.path:hover{border-color:var(--line)}
.f input:focus,.f select:focus,.f textarea:focus,.field:focus-within{border-color:var(--gold);box-shadow:0 0 0 3px color-mix(in srgb, var(--gold) 18%, transparent)}
.field{transition:border-color .15s, box-shadow .15s}
.eyebrow{font-variant-numeric:tabular-nums}
footer a{text-decoration:none;transition:color .15s}
footer a:hover{color:var(--gold-soft)}
nav a.nav-link{padding-block:10px}
@media (max-width:560px){ .part-head{grid-template-columns:1fr} }
footer nav a,footer a{display:inline-block;padding-block:6px}
.foot nav{row-gap:2px;column-gap:18px}
/* Turnier-Button: Grün aus dem NGC-Logo, runde Glas-Optik */
.btn-turnier{color:#0b3a30;background:linear-gradient(160deg,#bff0d6 0%,#6fd0ac 45%,#3fae8f 100%);border-color:rgba(255,255,255,.55);box-shadow:inset 0 1px 0 rgba(255,255,255,.7),0 6px 16px -8px rgba(63,174,143,.8)}
.btn-turnier:hover{filter:brightness(1.06)}
@media (max-width:480px){ header nav{gap:8px} header .brand-name{display:none} }
/* Fußzeile in Spalten */
.foot-brand{display:grid;gap:6px;align-content:start}
.foot-ort{margin-top:10px;line-height:1.7}
.foot .foot-cols{display:flex;align-items:flex-start;gap:20px clamp(28px,5vw,64px)}
.foot-cols > div{display:grid;gap:0;align-content:start}
.foot-cols b{color:var(--fg);font-weight:600;padding-bottom:4px}
.foot .foot-cols a{padding-block:7px}
.foot-ort a{padding-block:0}
/* Startseite: Suchbegriff als Überschrift, Spruch darunter */
.hero h1.h1-key{font-size:clamp(35px,5vw,58px);line-height:1.06}
.claim{font-family:var(--font-display);font-weight:700;font-size:clamp(21px,2.5vw,28px);line-height:1.2;margin-top:16px;color:var(--gold-soft)}
.hero .claim + .lead{margin-top:14px}
.saar-box{display:grid;grid-template-columns:minmax(0,1.5fr) auto;gap:20px 40px;align-items:center;padding:clamp(24px,4vw,40px)}
.saar-box h2{font-size:clamp(26px,3.4vw,36px)}
.saar-box .lead{margin-top:12px}
@media (max-width:860px){ .saar-box{grid-template-columns:1fr} .saar-box .btn{justify-self:start} }
/* Ratgeber */
.guides{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
@media (max-width:860px){ .guides{grid-template-columns:1fr} }
.guide{text-decoration:none;transition:border-color .15s, transform .15s;align-content:stretch}
.guide:hover{border-color:color-mix(in srgb, var(--gold) 60%, transparent);transform:translateY(-2px)}
.guide{grid-template-rows:auto 1fr auto}
.guide .shop-go{font-size:14px}
.path .hero-actions{margin-top:auto;gap:4px 16px}
.article{display:grid;grid-template-columns:minmax(0,1fr) 320px;gap:clamp(32px,5vw,64px);align-items:start;padding-bottom:80px}
@media (max-width:980px){ .article{grid-template-columns:minmax(0,1fr)} .article .side{position:static} }
.prose{display:grid;gap:16px;max-width:68ch;font-size:17px;line-height:1.7;color:#c9c0d2;min-width:0}
.prose h2{font-size:clamp(24px,3vw,31px);color:var(--fg);margin-top:28px}
.prose h3{color:var(--fg);margin-top:8px}
.prose b{color:var(--fg);font-weight:600}
.prose a{color:var(--gold-soft)}
.prose ul,.prose ol{margin:0;padding-left:22px;display:grid;gap:8px}
.prose li::marker{color:var(--gold)}
.byline{font-size:14px;color:var(--muted)}
.tbl{overflow-x:auto;border:1px solid var(--glass-line);border-radius:20px;background:rgba(255,255,255,.04)}
.tbl table{width:100%;border-collapse:collapse;font-size:15px;line-height:1.5}
.tbl th,.tbl td{text-align:left;vertical-align:top;padding:12px 16px;border-bottom:1px solid rgba(255,255,255,.1)}
.tbl th{color:var(--fg);font-weight:600}
.tbl tbody tr:last-child td,.tbl tbody tr:last-child th{border-bottom:0}
.tbl .n{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}
@media (max-width:640px){
  .tbl.stack thead{display:none}
  .tbl.stack tr{display:grid;padding:14px 16px;gap:4px;border-bottom:1px solid rgba(255,255,255,.1)}
  .tbl.stack tr:last-child{border-bottom:0}
  .tbl.stack th,.tbl.stack td{padding:0;border:0}
  .tbl.stack tbody th{font-size:17px;padding-bottom:4px}
  .tbl.stack td::before{content:attr(data-l) ": ";color:var(--muted)}
}
/* Echte Fotos: erscheinen, sobald die Datei in fotos/ liegt */
.foto{margin:0;display:grid;gap:8px}
.steps + .foto,.grid2 + .foto{margin-top:24px}
.foto img{width:100%;height:auto;display:block;border-radius:var(--r-lg, 24px);border:1px solid var(--glass-line)}
.foto figcaption{font-size:13px;color:var(--muted)}
/* Bewertungs-Kacheln: so hoch wie ihr Text, untereinander gleich hoch */
.minis{grid-column:span 2;align-self:center;display:grid;grid-auto-flow:column;grid-auto-columns:minmax(0,1fr);gap:16px}
.trust-grid.mit-google{grid-template-columns:minmax(0,1.5fr) repeat(3,minmax(0,.75fr)) minmax(0,1.3fr)}
.mit-google .minis{grid-column:span 3}
@media (max-width:1080px){ .trust-grid.mit-google{grid-template-columns:1fr 1fr} .trust-grid .minis{grid-column:1/-1;order:1;align-self:auto} }
@media (max-width:560px){ .trust-grid.mit-google{grid-template-columns:1fr} .trust-grid .minis{grid-auto-flow:row;order:0} }
@media (prefers-reduced-motion: reduce){
  html{scroll-behavior:auto}
  *,*::before,*::after{transition:none!important;animation:none!important}
  .btn:hover,.shop:hover,.btn:active{transform:none}
}
"""

CSS = BASE_CSS.replace("--green:#39ff8c;", "--green:#39ff8c;\n  --warn:#e8896b;     /* Hinweise und Fehler */") + EXTRA_CSS + read("glass.css") + read("neu.css")

# Schriften liegen lokal in /fonts (keine Verbindung zu Google, Lizenz: SIL OFL 1.1)
FONT_CSS = """
@font-face{font-family:"Rubik";font-style:normal;font-display:swap;font-weight:300 900;src:url(fonts/rubik-latin-wght-normal.woff2) format("woff2")}
"""
FONT_CSS_TURNIERE, FONTS_TURNIERE = FONT_CSS, '<link rel="preload" href="fonts/rubik-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>'  # Turnierseite bleibt bei Rubik
FONT_CSS = """
@font-face{font-family:"Exo 2";font-style:normal;font-display:swap;font-weight:100 900;src:url(fonts/exo-2-latin-wght-normal.woff2) format("woff2")}
@font-face{font-family:"Jersey 15";font-style:normal;font-display:swap;font-weight:400;src:url(fonts/jersey-15-latin-400-normal.woff2) format("woff2")}
@font-face{font-family:"Share Tech Mono";font-style:normal;font-display:swap;font-weight:400;src:url(fonts/share-tech-mono-latin-400-normal.woff2) format("woff2")}
""" + FONT_CSS.lstrip("\n")
FONTS = '<link rel="preload" href="fonts/exo-2-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>'

SEAL = '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M4 12.5 L9.5 18 L20 6" stroke="var(--green)" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def header(cur):
    def a(href, label, key):
        c = ' aria-current="page"' if key and key == cur else ''
        return f'<a class="nav-link" href="{href}"{c}>{label}</a>'
    return f'''<header>
  <div class="wrap bar">
    <a href="index.html" class="brand" aria-label="NoGreedCards Startseite">
      <img src="ngc-logo.png" alt="" width="36" height="36">
      <span class="brand-name">NOGREEDCARDS</span>
    </a>
    <nav aria-label="Hauptnavigation">
      {a("index.html#preise","Preise","")}
      {a("ablauf.html","So läuft der Ankauf","ablauf")}
      {a("index.html#bewertungen","Bewertungen","")}
      {a("index.html#shops","Shops","")}
      {a("cards-for-kids.html","Cards for Kids","c4k")}
      <a class="btn btn-turnier btn-sm" href="turniere.html">Turniere</a>
      <a class="btn btn-gold btn-sm" href="ankauf.html">Angebot holen</a>
    </nav>
  </div>
</header>'''

FOOTER = '''<footer class="szene">
  <div class="boden" aria-hidden="true"></div>
  <div class="wrap foot">
    <div class="foot-brand">
      <span class="foot-motto">Keep the Hobby Cheap.</span>
      <span>Faire Preise. Ehrlicher Bulk. Keine Abzocke.</span>
      <span class="foot-ort">NoGreedCards<br>66793 Saarwellingen, Saarland<br>WhatsApp: <a href="https://wa.me/4915679839831" target="_blank" rel="noopener">+49 15679 839831</a></span>
    </div>
    <nav class="foot-cols" aria-label="Fußzeile">
      <div><b>Karten verkaufen</b>
        <a href="bulk-wert.html">Bulk verkaufen</a>
        <a href="einzelkarten-verkaufen.html">Einzelkarten verkaufen</a>
        <a href="pokemon-karten-verkaufen-saarland.html">Saarbrücken und Saarland</a>
        <a href="ablauf.html">So läuft der Ankauf</a>
        <a href="versand.html">Versand</a></div>
      <div><b>Mehr</b>
        <a href="ratgeber.html">Ratgeber</a>
        <a href="turniere.html">Turniere</a>
        <a href="cards-for-kids.html">Cards for Kids</a>
        <a href="https://www.youtube.com/@NoGreedCollector" target="_blank" rel="noopener">YouTube</a></div>
      <div><b>Kontakt</b>
        <a href="mailto:nogreedtcg@gmail.com">E-Mail</a>
        <a href="impressum.html">Impressum</a>
        <a href="datenschutz.html">Datenschutz</a></div>
    </nav>
  </div>
</footer>'''

STEPS = ["Anfrage", "Angebot", "Versand", "Prüfung", "Auszahlung"]
def stepper(now):
    items = []
    for i, s in enumerate(STEPS, 1):
        cls = "now" if i == now else ("done" if i < now else "")
        cur = ' aria-current="step"' if i == now else ''
        items.append(f'<li class="{cls}"{cur}><b>0{i}</b><span>{s}</span></li>')
    return '<ol class="stepper" aria-label="Fortschritt des Ankaufs">' + "".join(items) + '</ol>'

import re
_SKIP = re.compile(r'(<script.*?</script>|<style.*?</style>|<option.*?</option>|<textarea.*?</textarea>|<[^>]+>)', re.S)
def _typo_text(t):
    t = t.replace(" →", "&nbsp;→")
    t = re.sub(r"(\d) (€|%)", r"\1&nbsp;\2", t)
    t = re.sub(r"(§|Art\.|Abs\.|lit\.|Nr\.) (?=\w)", r"\1&nbsp;", t)
    t = t.replace("z. B.", "z.&nbsp;B.")
    t = re.sub(r"\bE-Mail\b", '<span class="nobr">E-Mail</span>', t)
    return t
def typo(html):
    """Geschützte Leerzeichen und Umbruchschutz (deutsche Detailtypografie), nur im sichtbaren Text."""
    return "".join(part if _SKIP.fullmatch(part) else _typo_text(part) for part in _SKIP.split(html))

SITE = "https://www.nogreedcards.de/"

# Google: Werte eintragen, sobald sie da sind. Leer = der Teil erscheint nicht auf der Seite.
GSC_CODE = ""           # Bestätigung der Search Console: Inhalt von content="..." aus dem HTML-Tag
GOOGLE_PROFIL_URL = "https://share.google/hMmc7fOxVqJwTMhPt"  # Link zum Unternehmensprofil (Google Maps), zeigt die Google-Rezensionen

# Besucherzählung mit GoatCounter (ohne Cookies, keine IP-Speicherung).
# Code des GoatCounter-Kontos eintragen, z. B. "nogreedcards". Leer = keine Zählung.
GC_CODE = os.environ.get("NGC_GC_CODE", "nogreedcards")
def analytics():
    if not GC_CODE: return ""
    return f'<script data-goatcounter="https://{GC_CODE}.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>\n'

SITEMAP = []   # alle Seiten, die in Google erscheinen sollen (füllt meta_tags)
def meta_tags(name, title, desc, jsonld="", noindex=False, bild="vorschau.jpg"):
    url = SITE + ("" if name == "index.html" else name)
    if noindex:
        kopf = '<meta name="robots" content="noindex">\n'
    else:
        SITEMAP.append(url)
        kopf = f'<link rel="canonical" href="{url}">\n'
    if GSC_CODE and name == "index.html":
        kopf += f'<meta name="google-site-verification" content="{GSC_CODE}">\n'
    return (kopf +
            f'<meta property="og:type" content="website">\n'
            f'<meta property="og:site_name" content="NoGreedCards">\n'
            f'<meta property="og:locale" content="de_DE">\n'
            f'<meta property="og:title" content="{title}">\n'
            f'<meta property="og:description" content="{desc}">\n'
            f'<meta property="og:url" content="{url}">\n'
            f'<meta property="og:image" content="{SITE}{bild}">\n'
            f'<meta property="og:image:width" content="1200">\n'
            f'<meta property="og:image:height" content="630">\n'
            f'<meta name="twitter:card" content="summary_large_image">\n'
            + (f'<script type="application/ld+json">{jsonld}</script>\n' if jsonld else "")
            + analytics())

# Echte Fotos: Datei nach fotos/ legen (JPG, quer, etwa 1600 px breit), dann erscheint sie an ihrer Stelle.
def jpg_masse(pfad):
    """Breite und Höhe aus dem JPG-Kopf lesen, damit die Seite beim Laden nicht springt."""
    d = open(pfad, "rb").read(); i = 2
    while d[i+1] not in (0xC0, 0xC1, 0xC2): i += 2 + int.from_bytes(d[i+2:i+4], "big")
    return int.from_bytes(d[i+7:i+9], "big"), int.from_bytes(d[i+5:i+7], "big")

def foto(datei, alt, text=""):
    if not os.path.exists(os.path.join(HERE, "..", "fotos", datei)): return ""
    cap = f"<figcaption>{text}</figcaption>" if text else ""
    b, h = jpg_masse(os.path.join(HERE, "..", "fotos", datei))
    return f'<figure class="foto"><img src="fotos/{datei}" alt="{alt}" width="{b}" height="{h}" loading="lazy">{cap}</figure>'

ORBS = '<div class="orbs" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div>\n'

# Bild im Kopf der Unterseiten (aus der 3D-Bühne der Pixel-Arena)
KOPFBILD = {"pokemon-karten-verkaufen-saarland.html": ("geld", 910, 808),
            "versand.html": ("paket", 898, 818), "ablauf.html": ("paket", 898, 818), "ratgeber.html": ("einzel", 922, 650)}

# Bühne mit vier Stapeln: Geometrie aus quelle-bilder/szenen.html (teil), Höhe je Stapel über --h (0 bis 1)
def buehne(klasse="b3d", mengen=(1000, 1000, 10, 2)):
    import math
    T = [("cu", "common", 7.83, 17.67, 14.49, 14, "rgba(255,122,90,.6)", 584, 212), ("holo", "holo", 30.17, 16.92, 16.85, 8, "rgba(90,180,255,.6)", 581, 203),
         ("ex", "ex", 53.08, 16.58, 16.85, -8, "rgba(255,194,74,.6)", 581, 199), ("fa", "fullart", 74.5, 17.75, 14.49, -14, "rgba(150,120,255,.7)", 583, 213)]
    aus = f'<div class="{klasse}" aria-hidden="true"><img src="bilder/buehne.webp" alt="" width="1200" height="890">'
    for i, ((k, karte, x, w, b, dreh, licht, h0, w0), n) in enumerate(zip(T, mengen)):
        h = min(1, math.log(1+n)/math.log(20001))
        aus += (f'<div class="turm" data-t="{k}" style="--x:{x}%;--w:{w}%;--b:{b}%;--dreh:{dreh}deg;--l:{licht};--t:-{i*1.3:.1f}s;--h:{h:.3f}">'
                f'<img class="fk" src="bilder/karte-{karte}.webp" alt="" width="420" height="587"><div class="tm"><img src="bilder/turm-{k}.webp" alt="" width="{w0}" height="{h0}"></div></div>')
    return aus + '</div>'

def page(name, title, desc, cur, body, script="", jsonld="", noindex=False):
    body = body.replace("__BUEHNE__", buehne())
    if name == "bulk-wert.html":
        body = body.replace('<div class="wrap page-hero">', '<div class="wrap page-hero mit-bild">' + buehne("ph-bild b3d", (8000, 1500, 120, 30)))
    if name in KOPFBILD:
        b, w, h = KOPFBILD[name]
        assert body.count('<div class="wrap page-hero">') == 1, name
        body = body.replace('<div class="wrap page-hero">', f'<div class="wrap page-hero mit-bild"><img class="ph-bild" src="bilder/{b}.webp" alt="" width="{w}" height="{h}">')
    if name != "index.html":
        body = '<div class="kopf-szene" aria-hidden="true"><div class="boden"></div></div>\n' + body.replace('<div class="band">', '<div class="band szene land"><div class="kulisse" aria-hidden="true"></div>')
    head = f'''<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="icon-32.png">
<link rel="apple-touch-icon" href="icon-180.png">
<meta name="theme-color" content="#0b0410">
{meta_tags(name, title, desc, jsonld, noindex)}{FONTS}
<style>{FONT_CSS}{CSS}</style>
'''
    content = ORBS + typo(f"{header(cur)}\n{body}\n{FOOTER}\n") + (f"<script>{script}</script>\n" if script else "")
    full = ('<!doctype html>\n<html lang="de">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            + head + '</head>\n<body>\n' + content + '</body>\n</html>\n')
    open(os.path.join(REPO_OUT, name), "w", encoding="utf-8").write(full)
    # Startseite im Artifact ohne eigenes Gerüst (wird beim Veröffentlichen ergänzt)
    open(os.path.join(ART_OUT, name), "w", encoding="utf-8").write(head + content if name == "index.html" else full)

exec(read("turniere.py"))

# ---------------- Ratgeber: Übersicht der Artikel (Texte stehen in seiten.py) ----------------
# Datei, Überschrift, Kurztext, veröffentlicht am
ARTIKEL = [
    ("ratgeber-sammlung-gefunden.html", "Pokémon-Sammlung gefunden: was jetzt?", "Alte Karten aus Kinderzimmer oder Keller: sechs Schritte vom Fund bis zum Geld.", "2026-12-22"),
    ("ratgeber-bulk-oder-wertvoll.html", "Bulk oder wertvoll? So erkennst du es", "Welche Zeichen auf der Karte zählen und wo du den Preis nachschaust.", "2026-12-22"),
    ("ratgeber-ankauf-ebay-kleinanzeigen.html", "Ankauf, eBay oder Kleinanzeigen?", "Vier Wege im Vergleich: was sie kosten, was sie an Arbeit machen und wann sich welcher lohnt.", "2026-12-22"),
]
RATGEBER_BILD = {d: f'<img src="fotos/{b}" alt="" width="{jpg_masse(os.path.join(HERE, "..", "fotos", b))[0]}" height="{jpg_masse(os.path.join(HERE, "..", "fotos", b))[1]}" loading="lazy">'
    for d, b in (("ratgeber-sammlung-gefunden.html", "ratgeber-sammlung.jpg"), ("ratgeber-bulk-oder-wertvoll.html", "ratgeber-wertvoll.jpg"), ("ratgeber-ankauf-ebay-kleinanzeigen.html", "ratgeber-wege.jpg"))}
PFEIL = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def ratgeber_karten(ohne="", h="h3"):
    return '<div class="guides">' + "".join(
        f'<a class="card guide" href="{d}">{RATGEBER_BILD[d]}<{h}>{t}</{h}><p>{k}</p><span class="shop-go">Lesen {PFEIL}</span></a>'
        for d, t, k, _ in ARTIKEL if d != ohne) + '</div>'

# ---------------- Startseite ----------------
landing = read("landing_main.html").replace("RATGEBER_KARTEN", ratgeber_karten())
landing = landing.replace('<a class="btn btn-gold" href="kontakt.html">Bulk anbieten</a>', '<a class="btn btn-gold" href="ankauf.html#bulk">Bulk anbieten</a>')
landing = landing.replace('<a class="btn btn-line" href="#verkaufen">Preise und Ablauf</a>', '<a class="btn btn-line" href="ablauf.html">So läuft der Ankauf</a>')
landing = landing.replace('<a class="btn btn-line" href="kontakt.html">Bulk anbieten</a>', '<a class="btn btn-line" href="ankauf.html#bulk">Bulk anbieten</a>')
landing = landing.replace('<a class="btn btn-gold" href="kontakt.html">Karten anfragen</a>', '<a class="btn btn-gold" href="ankauf.html#einzel">Karten anfragen</a>')
_st = landing.index('      <ol class="steps"')
old_steps = landing[_st:landing.index('\n      </ol>', _st) + len('\n      </ol>')]
landing = landing.replace(old_steps, '''      <ol class="steps" aria-label="So läuft ein Ankauf ab">
        <li><b>Anfrage</b><span>Du füllst das Formular in 2 Minuten aus.</span></li>
        <li><b>Angebot</b><span>Du bekommst ein festes Angebot per WhatsApp oder E-Mail. Unverbindlich.</span></li>
        <li><b>Versand oder Abholung</b><span>Du schickst die Karten per Post. Das fertige Versandetikett bekommst du von mir per E-Mail, Versandkosten bis 10 € übernehme ich. Wohnst du im Umkreis, hole ich deinen Bulk auch gern bei dir ab.</span></li>
        <li><b>Auszahlung</b><span>Per PayPal oder Überweisung innerhalb von 2 Werktagen nach Eingang. Bei Abholung auf Wunsch sofort in bar.</span></li>
      </ol>
      <p style="margin-top:24px"><a href="ablauf.html" style="color:var(--gold-soft)">Alle Schritte und Ankaufbedingungen ansehen →</a></p>''')
assert landing.count("kontakt.html") == 0
import json
ORG_LD = json.dumps({
    "@context": "https://schema.org", "@type": "LocalBusiness", "@id": SITE + "#nogreedcards",
    "name": "NoGreedCards", "url": SITE, "logo": SITE + "ngc-logo.png", "image": SITE + "vorschau.jpg",
    "email": "nogreedtcg@gmail.com", "telephone": "+4915679839831",
    "address": {"@type": "PostalAddress", "postalCode": "66793", "addressLocality": "Saarwellingen", "addressRegion": "Saarland", "addressCountry": "DE"},
    "description": "Ankauf von Pokémon-Karten zu festen Preisen je Karte: Common und Uncommon 15 € je 1.000, Holo und Reverse Holo 40 € je 1.000, EX und V 0,40 € je Karte, Full Art 0,50 € je Karte, Einzelkarten zu 80 % des Cardmarket-Preises. Aus dem Saarland, Ankauf per Post oder Abholung im Umkreis.",
    "areaServed": [{"@type": "State", "name": "Saarland"}, {"@type": "Country", "name": "Deutschland"}],
    "knowsAbout": ["Pokémon-Sammelkarten", "Bulk-Ankauf"],
    "sameAs": ["https://www.youtube.com/@NoGreedCollector", "https://www.ebay.de/usr/nogreedcards", "https://www.cardmarket.com/de/Pokemon/Users/NoGreedCards"] + ([GOOGLE_PROFIL_URL] if GOOGLE_PROFIL_URL else [])
}, ensure_ascii=False)
# Google-Rezensionen: Kachel, Kasten und Prüfhinweis erscheinen erst mit GOOGLE_PROFIL_URL
def google_teil(html):
    if GOOGLE_PROFIL_URL:
        html = html.replace("GOOGLE_PROFIL_URL", GOOGLE_PROFIL_URL)
        return re.sub(r"<!--/?GOOGLE-->", "", re.sub(r"<!--OHNE-GOOGLE-->.*?<!--/OHNE-GOOGLE-->", "", html, flags=re.S))
    return re.sub(r"<!--/?OHNE-GOOGLE-->", "", re.sub(r"<!--GOOGLE-->.*?<!--/GOOGLE-->", "", html, flags=re.S))
landing = google_teil(landing)
page("index.html", "Pokémon-Karten verkaufen im Saarland und per Post · NoGreedCards",
     "Pokémon-Karten verkaufen zu festen Preisen: 15 € je 1.000 Karten Bulk, 40 € je 1.000 Holos, Einzelkarten zu 80 %. Abholung im Saarland oder per Post.",
     "", landing, read("prices.js") + read("landing.js"), ORG_LD)

# ---------------- Anfrage ----------------
ankauf = f'''<main>
  <div class="wrap page-hero">
    <div class="crumbs"><a href="index.html">Start</a> / Ankauf-Anfrage</div>
    <h1>Pokémon-Karten <em>anbieten</em></h1>
    <p class="lead">Sag mir, was du verkaufen willst: In 2 Minuten zu deinem festen Angebot, per WhatsApp oder E-Mail. Unverbindlich: Du entscheidest danach, ob du verkaufst. Bitte schick noch keine Karten, bevor du das Angebot hast.</p>
    <div class="wa-mini"><span>Keine Lust auf ein Formular? Schick mir ein Foto und die Menge.</span><a class="btn btn-wa wa-link" href="https://wa.me/" target="_blank" rel="noopener" data-text="Hallo Steven, ich möchte Pokémon-Karten an NoGreedCards verkaufen."><svg class="wa-ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .2-1.3c-.1-.1-.2-.2-.4-.3Z"/></svg> Auf WhatsApp schreiben</a></div>
    <div style="margin-top:12px">{stepper(1)}</div>
  </div>

  <div class="wrap form-grid">
    <!-- FORMULAR: Formspree-ID unten in FORM_ID eintragen. Ohne ID läuft das Formular im Vorschau-Modus. -->
    <form id="ankauf-form" novalidate>
      <div class="part" id="part1">
        <div class="part-head"><span class="eyebrow">Teil 1 von 2</span><b>Deine Karten</b><span class="part-bar"><i style="width:50%"></i></span></div>
        <div class="tabs" role="tablist" aria-label="Art des Ankaufs">
          <button type="button" class="tab" role="tab" id="tab-bulk" aria-controls="fs-bulk" aria-selected="true"><b>Bulk</b><span>feste Preise je Karte</span></button>
          <button type="button" class="tab" role="tab" id="tab-einzel" aria-controls="fs-einzel" aria-selected="false"><b>Einzelkarten</b><span>80 % vom Cardmarket-Preis</span></button>
          <button type="button" class="tab" role="tab" id="tab-beide" aria-controls="fs-bulk fs-einzel" aria-selected="false"><b>Bulk + Einzelkarten</b><span>beides in einer Anfrage</span></button>
        </div>
        <input type="hidden" name="art" id="art" value="Bulk">
        <input type="hidden" name="anfragenummer" id="h-id">
        <input type="hidden" name="anzahl_karten" id="h-anzahl">
        <input type="hidden" name="schaetzung" id="h-schaetzung">
        <input type="hidden" name="_redirect" id="h-redirect">

        <fieldset id="fs-bulk" role="tabpanel" aria-labelledby="tab-bulk">
          <legend>Deine Bulk-Karten</legend>
          <div class="f"><span>Wie gibst du die Menge an?</span>
            <div class="opts seg">
              <label class="opt"><input type="radio" name="mengenart" value="Anzahl" checked><span><svg class="ic" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M9 4 7 20M17 4l-2 16M4 9h16M3.5 15h16" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>Ich zähle</span></label>
              <label class="opt"><input type="radio" name="mengenart" value="Gewicht"><span><svg class="ic" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M12 4v16M7 20h10M5 7h14M12 4.5a1.5 1.5 0 1 0 0 .01M5 7l-3 7a3 3 0 0 0 6 0L5 7Zm14 0-3 7a3 3 0 0 0 6 0l-3-7Z" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>Ich wiege (kg)</span></label>
            </div>
            <small id="ma-hint"></small>
          </div>
          <div class="row4" id="grp-anzahl">
            <label class="f"><span>Common &amp; Uncommon</span><span class="n-field"><input id="n-cu" name="anzahl_common_uncommon" type="text" inputmode="numeric" placeholder="z. B. 1.000" autocomplete="off"><span id="n-cu-e">Karten</span></span><small>15 € je 1.000 <b class="conv" id="n-cu-c"></b></small></label>
            <label class="f"><span>Holo &amp; Reverse Holo</span><span class="n-field"><input id="n-holo" name="anzahl_holo_reverse" type="text" inputmode="numeric" placeholder="z. B. 200" autocomplete="off"><span id="n-holo-e">Karten</span></span><small>40 € je 1.000 <b class="conv" id="n-holo-c"></b></small></label>
            <label class="f"><span>EX, V, GX, VMAX, ex</span><span class="n-field"><input id="n-ex" name="anzahl_ex_v" type="text" inputmode="numeric" placeholder="z. B. 10" autocomplete="off"><span>Karten</span></span><small>0,40 € je Karte</small></label>
            <label class="f"><span>Full Art</span><span class="n-field"><input id="n-fa" name="anzahl_full_art" type="text" inputmode="numeric" placeholder="z. B. 2" autocomplete="off"><span>Karten</span></span><small>0,50 € je Karte</small></label>
          </div>
          <div class="f" id="f-menge"><span class="err" id="err-menge" hidden>Ich kaufe Bulk ab 500 Karten an, alle Kategorien zusammen.</span></div>
          <div class="row2">
            <label class="f"><span>Zustand</span>
              <select id="zustand" name="zustand"><option>Gut, wenig bespielt</option><option>Gemischt</option><option>Stark bespielt</option></select>
            </label>
          </div>
          <div class="f"><span>Versand oder Abholung?</span>
            <div class="opts">
              <label class="opt"><input type="radio" name="uebergabe" value="Versand per Post" checked><span>Ich schicke per Post</span></label>
              <label class="opt"><input type="radio" name="uebergabe" value="Abholung gewünscht"><span>Bitte abholen</span></label>
            </div>
            <small id="ue-hint">Nach meiner Zusage schicke ich dir das fertige Versandetikett per E-Mail. Versandkosten bis 10 € übernehme ich. <a href="versand.html" style="color:var(--gold-soft)">So verpackst du richtig</a></small>
          </div>
          <label class="f" id="f-ort" hidden><span>Wo soll ich abholen? <em class="opt-tag">(PLZ und Ort)</em></span>
            <input id="ort" name="abholort" type="text" autocomplete="postal-code" placeholder="z. B. 66793 Saarwellingen">
            <span class="err" id="err-ort" hidden>Bitte gib PLZ und Ort an, damit ich die Abholung planen kann.</span>
          </label>
        </fieldset>

        <fieldset id="fs-einzel" role="tabpanel" aria-labelledby="tab-einzel" hidden>
          <legend>Deine Einzelkarten</legend>
          <label class="f" id="f-liste"><span>Kartenliste</span>
            <textarea id="liste" name="liste" placeholder="Glurak ex · Obsidianflammen 125 · NM · 1×&#10;Pikachu · Karmesin &amp; Purpur 151 · EX · 2×"></textarea>
            <small>Eine Karte pro Zeile: Name, Set, Nummer, Zustand, Anzahl. Fotos schickst du mir später per WhatsApp oder E-Mail.</small>
            <span class="err" id="err-liste" hidden>Bitte trag mindestens eine Karte ein.</span>
          </label>
          <label class="f"><span>Cardmarket-Wert aller Karten (optional)</span>
            <input id="wert" name="wert" type="text" inputmode="decimal" placeholder="z. B. 45,00" autocomplete="off">
            <small>Wenn du ihn kennst. Ich prüfe jede Karte trotzdem selbst nach.</small>
          </label>
        </fieldset>

        <div class="submit-row">
          <button class="btn btn-gold" type="button" id="next">Weiter zu Teil 2</button>
          <span class="demo-note">Noch unverbindlich.</span>
        </div>
      </div>

      <div class="part" id="part2" hidden>
        <div class="part-head"><span class="eyebrow">Teil 2 von 2</span><b>Kontakt und Auszahlung</b><span class="part-bar"><i style="width:100%"></i></span></div>
        <fieldset>
          <legend>Auszahlung</legend>
          <div class="f"><span id="az-frage">Wie willst du dein Geld?</span>
            <div class="opts">
              <label class="opt" id="opt-bar" hidden><input type="radio" name="auszahlung" value="Bar bei Abholung"><span>Bargeld vor Ort</span></label>
              <label class="opt"><input type="radio" name="auszahlung" value="PayPal" checked><span>PayPal</span></label>
              <label class="opt"><input type="radio" name="auszahlung" value="Überweisung"><span>Überweisung</span></label>
            </div>
            <small id="az-hint">Ich zahle innerhalb von 2 Werktagen nach Eingang deiner Karten aus.</small>
          </div>
        </fieldset>

        <fieldset>
          <legend>Kontakt</legend>
          <label class="f" id="f-name"><span>Vorname</span><input id="name" name="name" type="text" autocomplete="given-name"><span class="err" id="err-name" hidden>Bitte gib deinen Vornamen an.</span></label>
          <div class="f"><span>Wie soll ich mich bei dir melden?</span>
            <div class="opts">
              <label class="opt"><input type="radio" name="kontaktweg" value="WhatsApp" checked><span>WhatsApp</span></label>
              <label class="opt"><input type="radio" name="kontaktweg" value="E-Mail"><span>E-Mail</span></label>
            </div>
            <small id="kw-hint">Ich schreibe dir von meiner Geschäftsnummer. Fotos von Karten kannst du mir dort direkt schicken.</small>
          </div>
          <div class="row2">
            <label class="f" id="f-tel"><span>WhatsApp-Nummer <em class="opt-tag">(optional)</em></span><input id="tel" name="whatsapp" type="tel" autocomplete="tel" placeholder="z. B. 0151 23456789"><span class="err" id="err-tel" hidden>Bitte prüf deine WhatsApp-Nummer.</span></label>
            <label class="f" id="f-mail"><span>E-Mail <em class="opt-tag" id="mail-tag">(optional)</em></span><input id="mail" name="email" type="email" autocomplete="email"><span class="err" id="err-mail" hidden>Bitte gib eine gültige E-Mail an.</span></label>
          </div>
          <div class="f" id="f-kontakt"><small id="kontakt-hint">Eins von beiden reicht. Mit E-Mail bekommst du den Ankaufbeleg auch per E-Mail.</small><span class="err" id="err-kontakt" hidden>Bitte gib eine WhatsApp-Nummer oder eine E-Mail an.</span></div>
          <label class="f"><span>Wie hast du von mir gehört? <em class="opt-tag">(optional)</em></span>
            <select id="quelle" name="quelle">
              <option value="">Bitte wählen</option>
              <option>Google oder andere Suche</option>
              <option>Instagram</option>
              <option>Kleinanzeigen</option>
              <option>Zettel in einer Bestellung (eBay oder Cardmarket)</option>
              <option>Turnier oder Laden</option>
              <option>YouTube</option>
              <option>WhatsApp-Gruppe</option>
              <option>Freunde oder Familie</option>
              <option>Anderes</option>
            </select>
          </label>
          <label class="f"><span>Nachricht (optional)</span><textarea id="nachricht" name="nachricht" style="min-height:90px;font-family:var(--font-body)"></textarea></label>
          <label class="check"><input type="checkbox" id="ok-18" name="volljaehrig"><span>Ich bin mindestens 18 Jahre alt oder meine Eltern sind einverstanden.</span></label>
          <label class="check"><input type="checkbox" id="ok-agb" name="bedingungen"><span>Ich habe die <a href="ablauf.html#bedingungen" style="color:var(--gold-soft)">Ankaufbedingungen</a> und die <a href="datenschutz.html" style="color:var(--gold-soft)">Datenschutzerklärung</a> gelesen.</span></label>
          <span class="err" id="err-ok" hidden>Bitte bestätige beide Punkte.</span>
        </fieldset>

        <div class="submit-row">
          <button class="btn btn-gold" type="submit" id="send">Anfrage senden</button>
          <button class="text-link" type="button" id="back">← Zurück zu Teil 1</button>
        </div>
        <span class="demo-note" id="demo-note">Unverbindlich. Du verkaufst erst, wenn du mein Angebot annimmst.</span>
      </div>
    </form>

    <aside class="side" aria-label="Deine Schätzung">
      <div class="receipt" aria-live="polite">
        <div class="receipt-head"><span class="eyebrow">Deine Schätzung</span><span class="seal">{SEAL}</span></div>
        <div id="s-rows"></div>
        <div class="receipt-total"><span>ca.</span><b id="s-total">–</b></div>
        <p class="receipt-foot" id="s-foot">Schätzung. Deinen festen Betrag bekommst du im Angebot.</p>
        <p class="receipt-foot bonus" id="s-tipp"></p>
      </div>
      <div class="side-note"><b>Fester Betrag</b><span>Sobald du mein Angebot annimmst, steht dein Betrag fest. Weicht deine Sendung stark ab, entscheidest du: angepasster Betrag oder Karten zurück. Details in den <a href="ablauf.html#bedingungen" style="color:var(--gold-soft)">Ankaufbedingungen</a>.</span></div>
      <div class="side-note"><b>Was danach passiert</b><span>Du bekommst ein Angebot per WhatsApp oder E-Mail. Erst wenn du zusagst, schickst du die Karten per Post. Das fertige Versandetikett bekommst du von mir per E-Mail, Versandkosten bis 10 € übernehme ich. Oder wir machen einen Termin zur Abholung aus, und du bekommst dein Geld bar vor Ort oder per PayPal oder Überweisung.</span></div>
    </aside>
  </div>
</main>'''

ankauf_js = read("prices.js") + r"""
(function(){
  // Formspree-Formular-ID hier eintragen, z. B. "xabcdwxyz". Leer = Vorschau-Modus ohne Versand.
  var FORM_ID = "mzeenvdz";
  var P = NGC_PREISE;

  var int = new Intl.NumberFormat('de-DE');
  function $(id){ return document.getElementById(id); }

  var form=$('ankauf-form'), art=$('art');
  // Normaler Formular-Versand statt JavaScript-Fetch: Formspree leitet nach dem Senden
  // selbst auf danke.html weiter. Das braucht keine CORS- oder Domain-Freigabe bei Formspree.
  if (FORM_ID){ form.action='https://formspree.io/f/'+FORM_ID; form.method='POST'; }
  var tabs={bulk:$('tab-bulk'), einzel:$('tab-einzel'), beide:$('tab-beide')};
  var ARTEN={bulk:'Bulk', einzel:'Einzelkarten', beide:'Bulk + Einzelkarten'};
  var mode='bulk', last=null;
  function hatBulk(){ return mode!=='einzel'; }
  function hatEinzel(){ return mode!=='bulk'; }
  function modeAusHash(){ var h=location.hash.slice(1); return ARTEN[h] ? h : 'bulk'; }

  function setMode(m){
    mode=m; art.value = ARTEN[m];
    for (var k in tabs) tabs[k].setAttribute('aria-selected', k===m);
    $('fs-bulk').hidden=!hatBulk(); $('fs-einzel').hidden=!hatEinzel();
    $('fs-bulk').disabled=!hatBulk(); $('fs-einzel').disabled=!hatEinzel();
    if (location.hash !== '#'+m) { try { history.replaceState(null,'','#'+m); } catch(e){} }
    calc(); if (typeof setBar==='function') setBar();
  }
  for (var k in tabs) (function(k){ tabs[k].addEventListener('click', function(){ setMode(k); }); })(k);

  var NAMEN={cu:'Common & Uncommon', holo:'Holo & Reverse', ex:'EX, V, GX, ex', fa:'Full Art'};
  function kgModus(){ var r=form.querySelector('input[name="mengenart"]:checked'); return r && r.value==='Gewicht'; }
  function wiegbar(k){ return kgModus() && NGC_WIEGBAR.indexOf(k)>=0; }
  function roh(k){ var v=$('n-'+k).value; return wiegbar(k) ? ngcKg(v) : Math.floor(ngcNum(v)); }
  function n(k){ return wiegbar(k) ? ngcKgZuKarten(roh(k)) : roh(k); }
  function mengeTxt(k){ return wiegbar(k) ? ngcKgFmt.format(roh(k))+' kg (ca. '+int.format(n(k))+')' : int.format(n(k)); }
  var kgAlt=false;
  function setMengenart(){
    var kg=kgModus(), alt={};
    if (kg!==kgAlt){
      NGC_WIEGBAR.forEach(function(k){ var el=$('n-'+k), v=kgAlt?ngcKgZuKarten(ngcKg(el.value)):Math.floor(ngcNum(el.value));
        if (el.value.trim()) el.value = kg ? ngcKgFmt.format(ngcKartenZuKg(v)) : int.format(v); });
      kgAlt=kg;
    }
    NGC_WIEGBAR.forEach(function(k){
      var el=$('n-'+k), slug=k==='cu'?'common_uncommon':'holo_reverse';
      el.name=(kg?'kg_':'anzahl_')+slug; el.inputMode=kg?'decimal':'numeric';
      el.placeholder = kg ? (k==='cu'?'z. B. 1,8':'z. B. 0,4') : (k==='cu'?'z. B. 1.000':'z. B. 200');
      $('n-'+k+'-e').textContent = kg ? 'kg' : 'Karten';
    });
    $('ma-hint').textContent = kg ? 'Wieg die Stapel ohne Hüllen und Alben, 100 Karten wiegen etwa 180 g. EX- und Full-Art-Karten zählst du einzeln.'
                                  : 'Leg deine Karten grob auf vier Stapel und schätz, wie viele es je Stapel sind.';
    calc();
  }
  form.querySelectorAll('input[name="mengenart"]').forEach(function(r){ r.addEventListener('change', setMengenart); });
  function menge(){ var m={}; NGC_SORTEN.forEach(function(k){ m[k]=n(k); }); return m; }
  function row(l,v){ return '<div class="receipt-row"><span>'+l+'</span><span class="mono">'+v+'</span></div>'; }
  function stk(x){ return int.format(x)+' Karten'; }
  function minTxt(){ return 'Bulk kaufe ich ab '+int.format(P.MIN)+' Karten an, alle Kategorien zusammen.'; }

  function calc(){
    var rows='';
    if (hatBulk()) last=ngcBulk(menge());
    if (mode==='beide'){
      var b=last, w=ngcNum($('wert').value), e=Math.round(w*100*P.quote);
      rows+=row('Bulk · '+stk(b.anzahl), b.ok?ngcFmt(b.cent):'–');
      rows+=row('Einzelkarten · 80 % von '+(w?ngcFmt(Math.round(w*100)):'–'), w?ngcFmt(e):'–');
      var sum=(b.ok?b.cent:0)+(w?e:0);
      $('s-total').textContent = sum ? ngcFmt(sum) : '–';
      $('s-foot').textContent = b.anzahl>0 && !b.ok ? minTxt()
        : 'Schätzung. Einzelkarten prüfe ich selbst nach, deinen festen Betrag bekommst du im Angebot.';
    } else if (mode==='bulk'){
      var r=last;
      NGC_SORTEN.forEach(function(k){ rows+=row(NAMEN[k]+' · '+(wiegbar(k)?ngcKgFmt.format(roh(k))+' kg':int.format(n(k))), ngcFmt(r[k])); });
      rows+=row('Karten gesamt', (kgModus()?'ca. ':'')+int.format(r.anzahl));
      $('s-total').textContent = r.ok ? ngcFmt(r.cent) : '–';
      $('s-foot').textContent = r.anzahl>0 && !r.ok ? minTxt() : 'Schätzung. Deinen festen Betrag bekommst du im Angebot.';
    } else {
      var v=ngcNum($('wert').value);
      rows+=row('Cardmarket-Wert', v?ngcFmt(Math.round(v*100)):'–');
      rows+=row('Ankaufsquote', '80 %');
      $('s-total').textContent = v ? ngcFmt(Math.round(v*100*P.quote)) : '–';
      $('s-foot').textContent='Ich prüfe jede Karte und ihren aktuellen Cardmarket-Preis selbst.';
    }
    $('s-rows').innerHTML=rows; $('s-tipp').textContent='';
    NGC_WIEGBAR.forEach(function(k){ $('n-'+k+'-c').textContent = wiegbar(k) && roh(k) ? '· ca. '+int.format(n(k))+' Karten' : ''; });
  }
  NGC_SORTEN.forEach(function(k){
    var el=$('n-'+k);
    el.addEventListener('input', calc);
    el.addEventListener('blur', function(){ var x=roh(k); this.value = x ? (wiegbar(k)?ngcKgFmt.format(x):int.format(x)) : ''; calc(); });
  });
  $('wert').addEventListener('input', calc);

  function uebergabe(){ var r=form.querySelector('input[name="uebergabe"]:checked'); return r?r.value:'Versand per Post'; }
  function abholung(){ return hatBulk() && uebergabe()==='Abholung gewünscht'; }
  function setUebergabe(){
    var ab=uebergabe()==='Abholung gewünscht';
    $('f-ort').hidden=!ab; if(!ab) flag('f-ort','err-ort',false);
    $('ue-hint').innerHTML = ab ? 'Wohnst du im Umkreis, hole ich deinen Bulk nach Absprache gern bei dir ab. Im nächsten Schritt wählst du: Bargeld vor Ort oder trotzdem PayPal oder Überweisung. Den Termin klären wir mit dem Angebot.'
                                : 'Nach meiner Zusage schicke ich dir das fertige Versandetikett in einer eigenen E-Mail. Du klebst es aufs Paket und bringst es zur Post. Versandkosten bis 10 € übernehme ich. <a href="versand.html" style="color:var(--gold-soft)">So verpackst du richtig</a>';
    setBar();
  }
  // Bargeld gibt es nur bei Abholung
  function setBar(){
    var ab=abholung(), bar=form.querySelector('input[name="auszahlung"][value="Bar bei Abholung"]');
    $('opt-bar').hidden=!ab;
    if(!ab && bar.checked) form.querySelector('input[name="auszahlung"][value="PayPal"]').checked=true;
    $('az-frage').textContent = ab ? 'Wie willst du dein Geld bei der Abholung?' : 'Wie willst du dein Geld?';
    $('az-hint').textContent = ab ? 'Bargeld bekommst du direkt bei der Übergabe, nachdem ich die Karten vor Ort geprüft habe. Mit PayPal oder Überweisung zahle ich innerhalb von 2 Werktagen.'
                                  : 'Ich zahle innerhalb von 2 Werktagen nach Eingang deiner Karten aus.';
  }
  form.querySelectorAll('input[name="uebergabe"]').forEach(function(r){ r.addEventListener('change', setUebergabe); });
  setUebergabe();

  if (!FORM_ID) $('demo-note').textContent = 'Vorschau: Die Anfrage wird noch nicht verschickt, solange keine Formspree-ID eingetragen ist.';

  function flag(fid, eid, bad){ var f=$(fid); if(f) f.classList.toggle('bad', bad); $(eid).hidden=!bad; return bad; }

  // Teil 1 prüfen, dann Teil 2 zeigen
  function part(p){
    $('part1').hidden = p!==1; $('part2').hidden = p!==2;
    var h=$(p===1?'part1':'part2'); window.scrollTo({top: h.getBoundingClientRect().top + window.scrollY - 110, behavior:'smooth'});
  }
  $('next').addEventListener('click', function(){
    calc();
    if (hatBulk() && flag('f-menge','err-menge', !last.ok)){ $('err-menge').textContent=minTxt()+(last.anzahl?' Du bist bei '+stk(last.anzahl)+'.':''); $('n-cu').focus(); return; }
    if (abholung() && flag('f-ort','err-ort', $('ort').value.trim().length<3)){ $('ort').focus(); return; }
    if (hatEinzel() && flag('f-liste','err-liste', !$('liste').value.trim())){ $('liste').focus(); return; }
    setMailPflicht(); part(2); $('name').focus({preventScroll:true});
  });
  $('back').addEventListener('click', function(){ part(1); });

  // Wer per Post schickt, bekommt das Versandetikett per E-Mail
  function mailPflicht(){ return !abholung(); }
  function setMailPflicht(){
    var m=mailPflicht();
    $('mail-tag').textContent = m ? '(für dein Versandetikett)' : '(optional)';
    $('kontakt-hint').textContent = m ? 'Deine E-Mail brauche ich, weil ich dir dorthin das fertige Versandetikett schicke. Die WhatsApp-Nummer ist freiwillig.'
                                      : 'Eins von beiden reicht. Mit E-Mail bekommst du den Ankaufbeleg auch per E-Mail.';
    $('err-mail').textContent = m ? 'Bitte gib deine E-Mail an, dorthin schicke ich dein Versandetikett.' : 'Bitte gib eine gültige E-Mail an.';
  }
  function kontaktweg(){ var r=form.querySelector('input[name="kontaktweg"]:checked'); return r?r.value:'WhatsApp'; }
  function setKontakt(){
    var wa=kontaktweg()==='WhatsApp';
    $('kw-hint').textContent = wa ? 'Ich schreibe dir von meiner Geschäftsnummer. Fotos von Karten kannst du mir dort direkt schicken.'
                                  : 'Du bekommst Angebot, Versandetikett und Ankaufbeleg per E-Mail.';
    flag('f-tel','err-tel',false); flag('f-mail','err-mail',false); $('err-kontakt').hidden=true;
  }
  form.querySelectorAll('input[name="kontaktweg"]').forEach(function(r){ r.addEventListener('change', setKontakt); });
  setKontakt();

  form.addEventListener('submit', function(ev){
    ev.preventDefault();
    if (!$('part1').hidden){ $('next').click(); return; }   // Enter in Teil 1 = Weiter
    var bad=false, first=null;
    function chk(fid,eid,cond,focusId){ if(flag(fid,eid,cond)){ bad=true; if(!first) first=$(focusId); } }
    chk('f-name','err-name',!$('name').value.trim(),'name');
    var kw=kontaktweg(), mailV=$('mail').value.trim(), telV=$('tel').value.replace(/[^0-9]/g,'');
    var mailOk=/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(mailV);
    // Beide Felder optional, aber mindestens eins muss ausgefüllt sein
    setMailPflicht();
    var keins = !telV.length && !mailV.length && !mailPflicht();
    $('err-kontakt').hidden = !keins;
    if (mailPflicht()){ chk('f-tel','err-tel', telV.length>0 && telV.length<8,'tel');
           chk('f-mail','err-mail', !mailOk,'mail'); }
    else if (keins){ bad=true; $('f-tel').classList.add('bad'); $('f-mail').classList.add('bad'); if(!first) first=$(kw==='E-Mail'?'mail':'tel'); }
    else { chk('f-tel','err-tel', telV.length>0 && telV.length<8,'tel');
           chk('f-mail','err-mail', mailV.length>0 && !mailOk,'mail'); }
    $('err-ok').hidden = $('ok-18').checked && $('ok-agb').checked;
    if (!$('err-ok').hidden){ bad=true; if(!first) first=$('ok-18'); }
    if (bad){ first.focus(); return; }
    // Gewählter Weg ohne Angabe: auf den ausgefüllten Weg umstellen
    if (kw==='WhatsApp' && !telV.length) form.querySelector('input[name="kontaktweg"][value="E-Mail"]').checked=true;
    if (kw==='E-Mail' && !mailV.length) form.querySelector('input[name="kontaktweg"][value="WhatsApp"]').checked=true;

    var d=new Date(), pad=function(x){return String(x).padStart(2,'0');};
    var id='NGC-'+String(d.getFullYear()).slice(2)+pad(d.getMonth()+1)+pad(d.getDate())+'-'+Math.random().toString(36).slice(2,6).toUpperCase();
    $('h-id').value=id;
    if (hatBulk()){ $('h-anzahl').value=last.anzahl; $('h-schaetzung').value=$('s-total').textContent; }
    var data=new FormData(form);
    var summary={ id:id, art:art.value, name:$('name').value.trim(), mail:$('mail').value.trim(), tel:$('tel').value.trim(), kontaktweg:kontaktweg(),
      auszahlung:data.get('auszahlung'), schaetzung:$('s-total').textContent,
      uebergabe: hatBulk() ? (abholung() ? 'Abholung in '+$('ort').value.trim() : 'Versand per Post') : null,
      menge: hatBulk() ? (kgModus()?'ca. ':'')+stk(last.anzahl)+' ('+NGC_SORTEN.map(function(k){ return NAMEN[k]+' '+mengeTxt(k); }).join(', ')+')' : null,
      karten: hatEinzel() ? $('liste').value.trim().split('\n').filter(Boolean).length : null };
    try { sessionStorage.setItem('ngc-anfrage', JSON.stringify(summary)); } catch(e){}

    var btn=$('send'); btn.disabled=true; btn.textContent='Wird gesendet …';
    if (!FORM_ID){ location.href='danke.html'; return; }
    // Formspree leitet nach erfolgreichem Versand selbst hierhin weiter.
    $('h-redirect').value=new URL('danke.html', location.href).href;
    form.submit();
  });

  // Menge aus dem Rechner der Startseite übernehmen (ankauf.html?modus=kg&cu=1,8&holo=…)
  var q=new URLSearchParams(location.search);
  if (q.get('modus')==='kg') form.querySelector('input[name="mengenart"][value="Gewicht"]').checked=true;
  setMengenart();
  NGC_SORTEN.forEach(function(k){ var v=q.get(k); if (v!==null && v!=='0') $('n-'+k).value=v; });
  document.querySelectorAll('.wa-link[data-text]').forEach(function(a){ a.href=ngcWaLink(a.getAttribute('data-text')); });

  setMode(modeAusHash());
  window.addEventListener('hashchange', function(){ setMode(modeAusHash()); });
})();
"""
page("ankauf.html", "Pokémon-Karten anbieten: Angebot anfragen · NoGreedCards", "Biete deinen Pokémon-Bulk oder deine Einzelkarten an: Schätzung sofort, Anfrage in 2 Minuten, Ankauf per Post oder Abholung im Umkreis.", "", ankauf, ankauf_js)

# ---------------- Danke ----------------
danke = f'''<main>
  <div class="wrap page-hero">
    <div class="crumbs"><a href="index.html">Start</a> / Anfrage gesendet</div>
    <h1>Danke, deine Anfrage ist <em>da</em>.</h1>
    <p class="lead" id="hello">Du bekommst dein Angebot auf dem Weg, den du gewählt hast. Bis dahin musst du nichts weiter tun.</p>
    <div style="margin-top:12px">{stepper(2)}</div>
  </div>
  <div class="wrap grid2" style="padding-bottom:80px;align-items:start">
    <div style="display:grid;gap:20px">
      <div class="ticket">
        <span class="eyebrow">Deine Anfragenummer</span>
        <span class="id" id="anfrage-id">NGC-······</span>
        <span style="color:var(--muted);font-size:14px">Notier sie dir und leg sie später deinem Paket bei.</span>
      </div>
      <div class="callout" id="callout"><b>Bitte noch nichts verschicken.</b> Warte auf mein Angebot. Erst wenn du zusagst, bekommst du von mir das fertige Versandetikett per E-Mail.</div>
      <dl class="summary" id="summary" hidden></dl>
    </div>
    <div class="card">
      <h3>So geht es weiter</h3>
      <ol class="timeline" style="margin-top:8px">
        <li><span class="t-num">02</span><div class="t-body"><b>Angebot per WhatsApp oder E-Mail</b><p>Mit Preis und den nächsten Schritten. Bei Einzelkarten frage ich eventuell nach Fotos.</p></div></li>
        <li id="tl-3"><span class="t-num">03</span><div class="t-body"><b>Du sagst zu</b><p>Dann schicke ich dir das fertige Versandetikett in einer eigenen E-Mail. Du klebst es aufs Paket, legst deine Anfragenummer bei und bringst es zur Post.</p><a href="versand.html" style="color:var(--gold-soft)">So verpackst du richtig →</a></div></li>
        <li><span class="t-num">04</span><div class="t-body"><b>Prüfung und Auszahlung</b><p>Ich zähle nach, prüfe den Zustand und zahle dir den Betrag aus.</p></div></li>
      </ol>
    </div>
  </div>
</main>'''
danke_js = r"""
(function(){
  var s=null; try { s=JSON.parse(sessionStorage.getItem('ngc-anfrage')||'null'); } catch(e){}
  if(!s) return;
  document.getElementById('anfrage-id').textContent=s.id;
  var wo = s.kontaktweg==='WhatsApp' ? 'per WhatsApp unter '+s.tel : 'per E-Mail an '+s.mail;
  if(s.name) document.getElementById('hello').textContent='Danke, '+s.name+'. Ich schaue mir deine Anfrage an und melde mich mit einem Angebot '+wo+'.';
  var rows=[['Art',s.art]];
  if(s.menge) rows.push(['Bulk',s.menge]);
  if(s.karten) rows.push(['Einzelkarten',s.karten+' Zeilen']);
  if(s.uebergabe) rows.push(['Übergabe',s.uebergabe]);
  if(s.uebergabe && s.uebergabe.indexOf('Abholung')===0){
    document.getElementById('callout').innerHTML='<b>Abholung angefragt.</b> Mit dem Angebot sage ich dir, wann ich deinen Bulk abholen kann.';
    var t=document.querySelector('#tl-3 .t-body'); t.innerHTML='<b>Du sagst zu</b><p>Dann machen wir einen Termin aus und ich hole die Karten bei dir ab. Hast du Bargeld gewählt, bekommst du dein Geld direkt bei der Übergabe.</p>';
  }
  rows.push(['Kontakt über',s.kontaktweg],['Auszahlung',s.auszahlung],['Schätzung',s.schaetzung]);
  var dl=document.getElementById('summary');
  rows.forEach(function(r){ var d=document.createElement('div'), t=document.createElement('dt'), v=document.createElement('dd'); t.textContent=r[0]; v.textContent=r[1]||'–'; d.append(t,v); dl.append(d); });
  dl.hidden=false;
})();
"""
page("danke.html", "Anfrage gesendet · NoGreedCards", "Deine Ankauf-Anfrage bei NoGreedCards ist eingegangen.", "", danke, danke_js, noindex=True)

# ---------------- Versand ----------------
versand = f'''<main>
  <div class="wrap page-hero">
    <div class="crumbs"><a href="index.html">Start</a> / <a href="ablauf.html">Ankauf</a> / Versand</div>
    <h1>Pokémon-Karten <em>sicher</em> verschicken</h1>
    <p class="lead">Diese Seite brauchst du erst, wenn du mein Angebot angenommen hast. Um das Porto kümmere ich mich: Nach deiner Zusage bekommst du das fertige Versandetikett in einer eigenen E-Mail.</p>
    <div style="margin-top:12px">{stepper(3)}</div>
  </div>
  <div class="wrap" style="display:grid;gap:56px;padding-bottom:80px">
    <div class="grid2">
      <div class="card">
        <span class="chip" style="justify-self:start">Per Post</span>
        <h3>Bulk verpacken</h3>
        <ul>
          <li>Karten stapelweise in einen stabilen Karton, nicht lose in einen Umschlag. Lass die vier Stapel getrennt, zum Beispiel mit einem Gummiband oder einem Zettel dazwischen.</li>
          <li>Hohlräume mit Zeitungspapier füllen, damit nichts rutscht.</li>
          <li>Karton mit einer Plastiktüte innen gegen Nässe schützen.</li>
          <li>Zettel mit deiner <b style="color:var(--fg)">Anfragenummer</b> obenauf legen.</li>
          <li>Foto vom Inhalt machen, Versandetikett aufkleben und das Paket zur Post bringen.</li>
        </ul>
      </div>
      <div class="card">
        <span class="chip" style="justify-self:start">Per Post</span>
        <h3>Einzelkarten verpacken</h3>
        <ul>
          <li>Jede Karte in eine Hülle (Sleeve), wertvolle zusätzlich in einen Toploader.</li>
          <li>Zwischen zwei Pappen legen und mit Klebeband fixieren, nicht direkt auf die Karte.</li>
          <li>Frankieren musst du nichts, das Versandetikett bekommst du von mir.</li>
          <li>Zettel mit Anfragenummer und deiner Kartenliste beilegen.</li>
        </ul>
      </div>
    </div>
    <div class="grid2">
      <div class="card">
        <h3>Nach dem Versand</h3>
        <p>Die Sendungsnummer habe ich über dein Versandetikett schon. Gib mir einfach kurz Bescheid, wenn das Paket bei der Post ist. Sobald das Paket da ist, bekommst du eine kurze Eingangsbestätigung.</p>
        <p>Danach prüfe ich die Sendung. Passt sie zu deiner Anfrage, zahle ich dir den zugesagten Betrag innerhalb von 2 Werktagen aus.</p>
      </div>
      <div class="card">
        <h3>Wer zahlt das Porto?</h3>
        <p>Um das Porto kümmere ich mich. Nach deiner Zusage schicke ich dir das fertige Versandetikett in einer eigenen E-Mail. Du druckst es aus, klebst es aufs Paket und bringst es zur Post. Versandkosten bis 10 € übernehme ich.</p>
        <p>Geht ein Paket verloren, gilt die Sendungsverfolgung über dein Versandetikett.</p>
      </div>
    </div>
    <div class="card" id="abholung">
      <span class="chip" style="justify-self:start">Abholung</span>
      <h3>Lieber abholen lassen?</h3>
      <p>Wohnst du im Umkreis, hole ich deinen Bulk nach Absprache gern bei dir ab. Dann sparst du dir das Verpacken und den Weg zur Post. Dein Geld bekommst du, wie du willst: bar vor Ort oder per PayPal oder Überweisung. Wähl dafür im Ankauf-Formular „Bitte abholen“ und gib PLZ und Ort an. Den Termin klären wir mit dem Angebot.</p>
    </div>
  </div>
</main>'''
page("versand.html", "Pokémon-Karten sicher verpacken und verschicken · NoGreedCards", "So verpackst und verschickst du deine Pokémon-Karten für den Ankauf bei NoGreedCards.", "", versand)

# ---------------- Ablauf + Bedingungen + FAQ ----------------
ablauf = f'''<main>
  <div class="wrap page-hero">
    <div class="crumbs"><a href="index.html">Start</a> / So läuft der Ankauf</div>
    <h1>So läuft der Pokémon-Karten-<em>Ankauf</em></h1>
    <p class="lead">Vom Karton zum Geld in fünf Schritten. Kein Feilschen und keine Überraschungen. Du weißt bei jedem Schritt, was passiert und was du bekommst.</p>
    <div class="hero-actions" style="margin-top:8px"><a class="btn btn-gold" href="ankauf.html">Anfrage starten</a></div>
  </div>

  <section style="padding-top:24px">
    <div class="wrap">
      <ol class="timeline">
        <li><span class="t-num">01</span><div class="t-body"><h3>Anfrage</h3><p>Du füllst das Ankauf-Formular aus: Bulk ab 500 Karten, grob nach vier Kategorien gezählt, eine Liste deiner Einzelkarten oder beides zusammen. Das dauert etwa 2 Minuten.</p><div class="t-meta"><span class="chip">Du</span><span class="chip">2 Min.</span></div></div></li>
        <li><span class="t-num">02</span><div class="t-body"><h3>Angebot</h3><p>Ich schicke dir ein Angebot mit festem Betrag per WhatsApp oder E-Mail, je nachdem, was du im Formular gewählt hast. Bulk nach festen Preisen je Karte, Einzelkarten zu 80 % des aktuellen Cardmarket-Preises. Bei Einzelkarten frage ich eventuell nach Fotos.</p><div class="t-meta"><span class="chip">Ich</span><span class="chip">meist in 2 Tagen</span></div></div></li>
        <li><span class="t-num">03</span><div class="t-body"><h3>Versand oder Abholung</h3><p>Du sagst zu, und ich kümmere mich um das Porto: Das fertige Versandetikett schicke ich dir in einer eigenen E-Mail. Du klebst es aufs Paket, legst deine Anfragenummer bei, so wie in der <a href="versand.html" style="color:var(--gold-soft)">Versandanleitung</a> beschrieben, und bringst es zur Post. Versandkosten bis 10 € übernehme ich. Wohnst du im Umkreis, hole ich deinen Bulk nach Absprache auch bei dir ab, das wählst du im Formular.</p><div class="t-meta"><span class="chip">Du</span></div></div></li>
        <li><span class="t-num">04</span><div class="t-body"><h3>Prüfung</h3><p>Ich zähle Bulk nach, prüfe die Kategorien per Stichprobe und prüfe Einzelkarten auf Zustand und Echtheit. Passt die Sendung, bleibt es beim zugesagten Betrag. Weicht sie stark ab, entscheidest du: angepasster Betrag oder Karten zurück.</p><div class="t-meta"><span class="chip">Ich</span><span class="chip">bis 2 Werktage nach Eingang</span></div></div></li>
        <li><span class="t-num">05</span><div class="t-body"><h3>Auszahlung</h3><p>Du bekommst dein Geld per PayPal oder Überweisung. Hole ich ab, wählst du: bar vor Ort oder trotzdem PayPal oder Überweisung. Dazu bekommst du einen Ankaufbeleg.</p><div class="t-meta"><span class="chip chip-gold">Fertig</span></div></div></li>
      </ol>
    </div>
  </section>

  <hr class="tear">

  <section id="bedingungen">
    <div class="wrap">
      <div class="sec-head">
        <div class="eyebrow">Ankaufbedingungen</div>
        <h2>Die Regeln, kurz und klar.</h2>
      </div>
      <ol class="terms">
        <li><span><b>Nur Originale:</b> Ich kaufe nur echte Pokémon-Karten. Fälschungen, Proxies, andere Kartenspiele und stark beschädigte Karten zählen nicht und werden nicht bezahlt. Geht der Rest ohnehin zurück, lege ich sie bei, sonst entsorge ich sie.</span></li>
        <li><span><b>Fester Betrag:</b> Ich schicke dir ein Angebot mit festem Betrag, berechnet aus deinen Angaben. Sagst du zu, gilt dieser Betrag, solange deine Sendung zu deinen Angaben passt. Bis zur Auszahlung bleiben die Karten dein Eigentum.</span></li>
        <li><span><b>Versand auf dein Risiko:</b> Du verschickst die Karten auf eigene Gefahr, mit dem Versandetikett, das ich dir schicke. Geht ein Paket verloren, hilft die Sendungsnummer, den Schaden beim Versanddienst geltend zu machen.</span></li>
        <li><span><b>Mindestmenge Bulk:</b> 500 Karten, alle Kategorien zusammen. Hüllen, Toploader und Sammelalben kaufe ich nicht mit an.</span></li>
        <li><span><b>Preise je Karte:</b> Common und Uncommon 15 € je 1.000 Karten (1,5 ct je Karte), Holo und Reverse Holo 40 € je 1.000 Karten (4 ct je Karte), EX, V, GX, VMAX, VSTAR und ex 0,40 € je Karte, Full Art 0,50 € je Karte. Deutsche und englische Karten zahle ich gleich. Du gibst an, wie viele Karten du je Kategorie hast.</span></li>
        <li><span><b>Toleranz:</b> Ich zähle Bulk nach und prüfe die Kategorien per Stichprobe. Weicht die Anzahl um bis zu 10 % ab oder ist die Aufteilung nach Kategorie leicht anders als angegeben, zahle ich gegebenenfalls nach Absprache trotzdem den vollen entsprechenden Betrag.</span></li>
        <li><span><b>Mehr Karten:</b> Schickst du mehr als 10 % mehr Karten als angegeben, zahle ich die Mehrmenge nach der Preisliste dazu.</span></li>
        <li><span><b>Zustand:</b> Stark beschädigt heißt: Knicke, Risse oder Wasserschäden. Einzelkarten bewerte ich nach der Cardmarket-Zustandsskala.</span></li>
        <li><span><b>Preis:</b> Bei Einzelkarten gilt der Cardmarket-Preis am Tag der Prüfung, für den passenden Zustand und die passende Sprache.</span></li>
        <li><span><b>Größere Abweichungen:</b> Fehlen mehr als 10 % der Karten oder stimmt die Aufteilung nach Kategorie in großen Teilen nicht, zum Beispiel viele Commons im Holo-Stapel, berechne ich den Betrag nach der Preisliste neu und schicke dir Fotos und meine Zählung als Beleg. Du hast 7 Tage Zeit und wählst: angepasster Betrag oder Rücksendung deiner Karten, das Rückporto zahlst du. Antwortest du nicht, erinnere ich dich nach 7 Tagen und zahle dir nach 14 Tagen den angepassten Betrag aus.</span></li>
        <li><span><b>Auszahlung:</b> Passt die Sendung, zahle ich innerhalb von 2 Werktagen nach Eingang per PayPal oder Überweisung aus. Bei Abholung zahle ich auf Wunsch bar bei der Übergabe, nachdem ich die Karten vor Ort gezählt und geprüft habe.</span></li>
        <li><span><b>Porto:</b> Nach deiner Zusage schicke ich dir das fertige Versandetikett in einer eigenen E-Mail. Versandkosten bis 10 € übernehme ich.</span></li>
        <li><span><b>Minderjährige:</b> Verkauf nur mit Einverständnis der Eltern.</span></li>
        <li><span><b>Beleg:</b> Für jeden Ankauf stelle ich einen Ankaufbeleg mit Name, Datum, Karten und Preis aus.</span></li>
      </ol>
    </div>
  </section>

  <div class="band">
    <section id="fragen">
      <div class="wrap">
        <div class="sec-head"><div class="eyebrow">Häufige Fragen</div><h2>Noch Fragen?</h2></div>
        <div style="max-width:780px">
          <details><summary>Muss ich meine Karten vorher sortieren?</summary><p>Ja, grob in vier Stapel: Common und Uncommon, Holo und Reverse Holo, EX/V-Karten und Full Arts. Dafür brauchst du kein Fachwissen. <a href="index.html#sortieren" style="color:var(--gold-soft)">So sortierst du in 10 Minuten</a></p></details>
          <details><summary>Muss ich jede Karte einzeln zählen?</summary><p>Nein, eine grobe Schätzung reicht. 100 Karten wiegen etwa 180 g, mit einer Küchenwaage kommst du also schnell auf die Anzahl: 1,8 kg sind etwa 1.000 Karten. Ich zähle nach, wenn die Karten bei mir sind. Beispiele, was ein Karton bringt, findest du unter <a href="bulk-wert.html" style="color:var(--gold-soft)">Was ist mein Bulk wert?</a></p></details>
          <details><summary>Kaufst du auch englische oder japanische Karten?</summary><p>Englische Karten ja, zu denselben Preisen wie deutsche. Bei anderen Sprachen schreib es bitte in die Nachricht, dann mache ich ein eigenes Angebot.</p></details>
          <details><summary>Holst du die Karten auch ab?</summary><p>Ja, im Umkreis und nach Absprache. Wähl im Ankauf-Formular „Bitte abholen“ und gib PLZ und Ort an. Dein Geld bekommst du dann bar vor Ort oder trotzdem per PayPal oder Überweisung, das wählst du im Formular.</p></details>
          <details><summary>Wer zahlt das Porto?</summary><p>Ich kümmere mich darum. Nach deiner Zusage bekommst du das fertige Versandetikett in einer eigenen E-Mail, du klebst es nur noch aufs Paket und bringst es zur Post. Versandkosten bis 10 € übernehme ich.</p></details>
          <details><summary>Was ist mit Karten in Sammelalben?</summary><p>Bitte nimm sie vorher heraus. Alben und Hüllen kann ich nicht mit ankaufen.</p></details>
          <details><summary>Warum WhatsApp?</summary><p>Weil es schneller geht. Du kannst mir Fotos deiner Karten direkt schicken, und Rückfragen sind in einer Minute geklärt. Wer lieber nicht chattet, wählt im Formular E-Mail.</p></details>
          <details><summary>Bin ich nach der Anfrage zum Verkauf verpflichtet?</summary><p>Nein. Die Anfrage ist unverbindlich. Verkauft ist erst, wenn du mein Angebot annimmst.</p></details>
        </div>
      </div>
    </section>
  </div>
</main>'''
page("ablauf.html", "Pokémon-Karten-Ankauf: Ablauf und Bedingungen · NoGreedCards", "So verkaufst du Pokémon-Karten an NoGreedCards: Ablauf in 5 Schritten, Ankaufbedingungen und häufige Fragen.", "ablauf", ablauf)

# ---------------- Was ist mein Bulk wert? ----------------
_pj = read("prices.js")
def _pv(k): return float(re.search(r'\b' + k + r':\s*([\d.]+)', _pj).group(1))
PR = {k: _pv(k) for k in ("MIN", "cu", "holo", "ex", "fa", "quote")}
def eur(cent):
    return f"{cent/100:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".") + " €"
def num(n): return f"{int(n):,}".replace(",", ".")
SORTEN = [("cu", "Common & Uncommon"), ("holo", "Holo & Reverse Holo"), ("ex", "EX, V, GX, ex"), ("fa", "Full Art")]
def beispiel(titel, text, **mengen):
    zeilen, total = "", 0
    for k, name in SORTEN:
        x = mengen.get(k, 0)
        if not x: continue
        c = round(x * PR[k]); total += c
        zeilen += f'<div><dt>{num(x)} × {name}</dt><dd>{eur(c)}</dd></div>\n            '
    return f"""<div class="card">
          <h3>{titel}</h3>
          <p>{text}</p>
          <dl class="summary nums">
            {zeilen}<div><dt><b>Du bekommst</b></dt><dd><b>{eur(total)}</b></dd></div>
          </dl>
        </div>"""
FRAGEN = [
    ("Ab welcher Menge kaufst du Bulk an?", f"Ab {num(PR['MIN'])} Karten, alle Kategorien zusammen. Hüllen, Toploader und Alben kaufe ich nicht mit an."),
    ("Muss ich sortieren?", f"Ja, grob in vier Stapel. Ich zahle {eur(PR['cu']*1000)} je 1.000 Common und Uncommon, {eur(PR['holo']*1000)} je 1.000 Holo und Reverse Holo, {eur(PR['ex'])} je EX-, V-, GX- oder ex-Karte und {eur(PR['fa'])} je Full Art. Deutsche und englische Karten zahle ich gleich."),
    ("Wie zähle ich meine Karten?", "Eine grobe Schätzung reicht. 100 Karten wiegen etwa 180 g, mit einer Küchenwaage kommst du also schnell auf die Anzahl: 1,8 kg sind etwa 1.000 Karten. Ich zähle nach, wenn die Karten bei mir sind."),
    ("Was ist mit wertvollen Karten?", f"Einzelne wertvolle Karten kannst du zusätzlich als Einzelkarten anbieten. Dafür zahle ich {int(PR['quote']*100)} % des aktuellen Cardmarket-Preises."),
    ("Wie und wann bekomme ich mein Geld?", "Per PayPal oder Überweisung, innerhalb von 2 Werktagen, nachdem deine Karten bei mir angekommen sind und zu deinen Angaben passen. Hole ich deine Karten ab, bekommst du dein Geld auf Wunsch direkt bar."),
    ("Wer zahlt das Porto?", "Ich kümmere mich darum. Nach deiner Zusage bekommst du das fertige Versandetikett in einer eigenen E-Mail, du klebst es nur noch aufs Paket und bringst es zur Post. Versandkosten bis 10 € übernehme ich."),
]
FAQ_LD = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FRAGEN]}, ensure_ascii=False)
wert = f"""<main>
  <div class="wrap page-hero">
    <div class="crumbs"><a href="index.html">Start</a> / Bulk verkaufen</div>
    <h1>Pokémon-<em>Bulk</em> verkaufen</h1>
    <p class="lead">Was ist mein Bulk wert? Bulk sind die vielen Karten, die beim Sammeln übrig bleiben. Statt dass sie im Schrank liegen, bekommst du dafür Geld, zu festen Preisen je Karte. Hier siehst du die Preise und drei Beispiele.</p>
    <div class="hero-actions"><a class="btn btn-gold" href="ankauf.html#bulk">Bulk anbieten</a><a class="text-link" href="index.html#bulk-calc">Zum Bulk-Rechner →</a></div>
  </div>

  <section style="padding-top:24px">
    <div class="wrap">
      <div class="sec-head"><div class="eyebrow">Preise</div><h2>Was ich für Bulk zahle.</h2></div>
      <div class="card" style="max-width:780px">
        <dl class="summary nums">
          <div><dt>Common &amp; Uncommon</dt><dd>{eur(PR["cu"]*1000)}<small class="dd-sub">je 1.000 Karten</small></dd></div>
          <div><dt>Holo &amp; Reverse Holo</dt><dd>{eur(PR["holo"]*1000)}<small class="dd-sub">je 1.000 Karten</small></dd></div>
          <div><dt>EX, V, GX, VMAX, ex</dt><dd>{eur(PR["ex"])}<small class="dd-sub">je Karte</small></dd></div>
          <div><dt>Full Art</dt><dd>{eur(PR["fa"])}<small class="dd-sub">je Karte</small></dd></div>
          <div><dt>Einzelkarten</dt><dd>{int(PR["quote"]*100)} %<small class="dd-sub">vom Cardmarket-Preis</small></dd></div>
        </dl>
        <p style="font-size:14px">Deutsche und englische Karten zum selben Preis. Mindestmenge {num(PR["MIN"])} Karten, alle Kategorien zusammen.</p>
      </div>
    </div>
  </section>

  <hr class="tear">

  <section>
    <div class="wrap">
      <div class="sec-head"><div class="eyebrow">Beispiele</div><h2>So viel bringt ein Karton.</h2>
        <p class="lead">Die Mengen sind ausgedachte Beispiele. Deine eigene Schätzung bekommst du im Rechner.</p></div>
      <div class="grid3">
        {beispiel("Ein Schuhkarton", "Etwa 1.000 Karten, vor allem Commons und Uncommons.", cu=850, holo=130, ex=15, fa=5)}
        {beispiel("Zwei Schuhkartons", "Etwa 2.000 Karten aus ein paar Jahren Sammeln.", cu=1700, holo=250, ex=40, fa=10)}
        {beispiel("Eine große Kiste", "Etwa 5.000 Karten. Das Versandetikett bekommst du von mir.", cu=4200, holo=650, ex=110, fa=40)}
      </div>
    </div>
  </section>

  <hr class="tear">

  <section>
    <div class="wrap">
      <div class="grid2" style="align-items:center">
        <div>
          <div class="sec-head" style="margin-bottom:24px"><div class="eyebrow">Wiegen statt zählen</div><h2>Eine Küchenwaage reicht.</h2>
            <p class="lead">100 Karten wiegen etwa 180 g. Auf dem Foto zeigt die Waage 1.953&nbsp;g, das sind rund 1.100 Karten.</p></div>
          <a class="btn btn-line" href="index.html#bulk-calc">Zum Bulk-Rechner</a>
        </div>
        {foto("bulk-auf-der-waage.jpg", "Pokémon-Bulk auf einer Küchenwaage, Anzeige 1953 Gramm")}
      </div>
    </div>
  </section>

  <hr class="tear">

  <section>
    <div class="wrap">
      <div class="sec-head"><div class="eyebrow">Was zählt als Bulk?</div><h2>Bulk ist fast alles, was doppelt ist.</h2>
        <p class="lead">Gemeint sind die Karten, die einzeln kaum jemand sucht. Zusammen sind sie trotzdem etwas wert.</p></div>
      <div class="grid2">
        <div class="card">
          <h3>Das kaufe ich als Bulk</h3>
          <ul>
            <li>Common und Uncommon, erkennbar an Kreis ● und Raute ◆</li>
            <li>Holos und Reverse Holos</li>
            <li>EX-, V-, GX-, VMAX- und ex-Karten</li>
            <li>Full Arts, bei denen das Bild über die ganze Karte geht</li>
            <li>Basis-Energien nehme ich kostenlos mit, sie zählen nicht zur Menge</li>
          </ul>
        </div>
        <div class="card">
          <h3>Das gehört nicht dazu</h3>
          <ul>
            <li>Karten mit Knicken, Rissen oder Wasserschäden</li>
            <li>Fälschungen, selbst gedruckte Karten und andere Kartenspiele</li>
            <li>Hüllen, Toploader und Sammelalben</li>
            <li>Wertvolle Karten: Biete sie besser <a href="einzelkarten-verkaufen.html" style="color:var(--gold-soft)">einzeln an</a>, dafür bekommst du mehr</li>
          </ul>
        </div>
      </div>
      <p class="sort-foot">Unsicher, was in deinem Karton steckt? Hier steht, <a href="ratgeber-bulk-oder-wertvoll.html" style="color:var(--gold-soft)">woran du wertvolle Karten erkennst</a>. Im Saarland <a href="pokemon-karten-verkaufen-saarland.html" style="color:var(--gold-soft)">hole ich deinen Bulk auch ab</a>.</p>
    </div>
  </section>

  <div class="band">
    <section id="fragen">
      <div class="wrap">
        <div class="sec-head"><div class="eyebrow">Häufige Fragen</div><h2>Rund um den Wert von Bulk.</h2></div>
        <div style="max-width:780px">
          {"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FRAGEN)}
        </div>
        <div class="hero-actions" style="margin-top:32px"><a class="btn btn-gold" href="ankauf.html#bulk">Bulk anbieten</a><a class="text-link" href="index.html#sortieren">Zur Sortierhilfe →</a></div>
      </div>
    </section>
  </div>
</main>"""
page("bulk-wert.html", "Pokémon-Bulk verkaufen: Was ist mein Bulk wert? · NoGreedCards",
     f"Pokémon-Bulk verkaufen: {eur(PR['cu']*1000)} je 1.000 Common und Uncommon, {eur(PR['holo']*1000)} je 1.000 Holos, {eur(PR['ex'])} je EX/V. Mit Beispielen für Schuhkarton und Kiste.",
     "", wert, jsonld=FAQ_LD)

exec(read("seiten.py"))

# ---------------- Impressum ----------------
ADRESSE = """Steven Lars Schmitt<br>NoGreedCards<br>Mühlenbergring 2<br>66793 Saarwellingen<br>Deutschland"""
impressum = f'''<main>
  <div class="wrap page-hero">
    <div class="crumbs"><a href="index.html">Start</a> / Impressum</div>
    <h1>Impressum</h1>
  </div>
  <div class="wrap legal">
    <h2>Angaben gemäß § 5 DDG</h2>
    <address>{ADRESSE}</address>
    <h2>Kontakt</h2>
    <p>E-Mail: <a href="mailto:nogreedtcg@gmail.com">nogreedtcg@gmail.com</a><br>Ankauf-Anfragen auch über das <a href="ankauf.html">Ankauf-Formular</a>.</p>
    <h2>Verantwortlich für den Inhalt</h2>
    <p>Steven Lars Schmitt, Anschrift wie oben.</p>
    <h2>Verbraucherstreitbeilegung</h2>
    <p>Ich bin nicht bereit und nicht verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>
    <h2>Hinweis</h2>
    <p>NoGreedCards ist ein unabhängiger Händler und steht in keiner Verbindung zu The Pokémon Company, Nintendo, Creatures oder GAME FREAK. Pokémon ist eine Marke der jeweiligen Rechteinhaber.</p>
  </div>
</main>'''
page("impressum.html", "Impressum · NoGreedCards", "Impressum von NoGreedCards.", "", impressum)

# ---------------- Datenschutz ----------------
datenschutz = open(os.path.join(HERE, "datenschutz.html"), encoding="utf-8").read()
# Abschnitt zur Besucherzählung nur, wenn GC_CODE gesetzt ist
_on, _off = ("GC", "NOGC") if GC_CODE else ("NOGC", "GC")
datenschutz = re.sub(rf"<!--{_off}-->.*?<!--/{_off}-->", "", datenschutz, flags=re.S)
datenschutz = re.sub(rf"<!--/?{_on}-->", "", datenschutz)
_n = iter(range(1, 100))
datenschutz = re.sub(r"<h2>\d+\. ", lambda m: f"<h2>{next(_n)}. ", datenschutz)
page("datenschutz.html", "Datenschutz · NoGreedCards", "Datenschutzerklärung von NoGreedCards.", "", datenschutz)

# ---------------- Sitemap ----------------
for out in (REPO_OUT, ART_OUT):
    open(os.path.join(out, "sitemap.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{u}</loc></url>\n" for u in sorted(SITEMAP)) + "</urlset>\n")
    open(os.path.join(out, "robots.txt"), "w", encoding="utf-8").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n")

print("ok")
