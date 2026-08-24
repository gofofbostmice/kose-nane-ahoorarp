# LEAKED BY SIKIMZO (a64p) kos nanat ahoora arpanahi
# discord.gg/celt
# discord.gg/yvUjVsq9TH

LOGIN_HTML = r"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{SITE} — Sign in</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=Vazirmatn:wght@300;400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box;-webkit-tap-highlight-color:transparent}
:root{
  --bg:#0a0d13;--panel:#111823;--panel2:#0b1119;--line:rgba(148,163,184,.11);
  --txt:#eef2f7;--t2:#93a0b0;--t3:#57616f;
  --gold:#e8b64c;--gold2:#c98f16;--ink:#241804;
  --red:#f87171;
}
html,body{height:100%}
body{font-family:'Inter','Vazirmatn',system-ui,sans-serif;background:var(--bg);color:var(--txt);
  display:flex;align-items:center;justify-content:center;overflow:hidden;position:relative}
.bg{position:fixed;inset:0;z-index:0;background:
  radial-gradient(760px 460px at 88% -8%,rgba(232,182,76,.14),transparent 60%),
  radial-gradient(620px 400px at 6% 108%,rgba(201,143,22,.11),transparent 58%),
  var(--bg)}
.bg::after{content:'';position:absolute;inset:0;opacity:.045;background-image:
  url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='64' height='64'%3E%3Cg fill='none' stroke='%23e8b64c' stroke-width='.7'%3E%3Crect x='6' y='6' width='52' height='52'/%3E%3Crect x='6' y='6' width='52' height='52' transform='rotate(45 32 32)'/%3E%3C/g%3E%3C/svg%3E");
  background-size:64px 64px}
.wrap{position:relative;z-index:1;width:min(410px,92vw);animation:rise .5s cubic-bezier(.2,.8,.2,1)}
@keyframes rise{from{opacity:0;transform:translateY(14px) scale(.985)}to{opacity:1;transform:none}}
.card{position:relative;background:rgba(16,23,33,.78);border:1px solid var(--line);border-radius:22px;
  padding:38px 32px 30px;backdrop-filter:blur(18px) saturate(140%);box-shadow:0 30px 80px -20px rgba(0,0,0,.65)}
.card::before{content:'';position:absolute;inset:0 0 auto 0;height:3px;border-radius:22px 22px 0 0;
  background:linear-gradient(90deg,transparent,var(--gold),transparent)}
.logo{display:flex;align-items:center;gap:13px;margin-bottom:28px}
.logo-badge{width:50px;height:50px;border-radius:15px;background:linear-gradient(150deg,var(--gold),var(--gold2));
  display:flex;align-items:center;justify-content:center;color:var(--ink);box-shadow:0 10px 28px -6px rgba(232,182,76,.45);
  overflow:hidden;flex-shrink:0}
.logo-badge svg{width:26px;height:26px}
.logo-badge img{width:100%;height:100%;object-fit:cover}
.logo h1{font-size:20px;font-weight:800;letter-spacing:.1px}
.logo p{font-size:12px;color:var(--t3);margin-top:3px}
label{display:block;font-size:12.5px;color:var(--t2);margin-bottom:8px;font-weight:500}
.in{width:100%;padding:13px 15px;border-radius:11px;border:1px solid rgba(148,163,184,.16);background:var(--panel2);
  color:var(--txt);font-family:inherit;font-size:14px;direction:ltr;text-align:left;transition:.15s}
.in:focus{outline:none;border-color:var(--gold);box-shadow:0 0 0 3.5px rgba(232,182,76,.14)}
.btn{width:100%;margin-top:18px;padding:14px;border:none;border-radius:11px;cursor:pointer;font-family:inherit;
  font-size:15px;font-weight:700;color:var(--ink);background:linear-gradient(135deg,var(--gold),var(--gold2));
  transition:.18s;box-shadow:0 12px 26px -10px rgba(232,182,76,.5)}
.btn:hover{filter:brightness(1.07);transform:translateY(-1px)}
.btn:active{transform:translateY(0);filter:brightness(.97)}
.err{display:none;margin-top:14px;padding:11px 13px;border-radius:10px;font-size:12.5px;color:#fca5a5;
  background:rgba(239,68,68,.09);border:1px solid rgba(239,68,68,.22);align-items:center;gap:8px}
.err.show{display:flex}
.hint{margin-top:18px;font-size:12px;color:var(--t3);text-align:center;line-height:1.8}
.hint b{color:var(--t2);font-family:ui-monospace,Consolas,monospace;background:rgba(148,163,184,.09);
  padding:1px 7px;border-radius:6px;font-weight:600}
</style>
</head>
<body>
<div class="bg"></div>
<div class="wrap">
<div class="card">
  <div class="logo">
    <div class="logo-badge"><img src="/logo.webp" alt="logo"></div>
    <div><h1>{SITE}</h1><p>VLESS & WireGuard config management</p></div>
  </div>
  <label>Password</label>
  <input class="in" type="password" id="pw" placeholder="••••••••" onkeydown="if(event.key==='Enter')doLogin()" autofocus>
  <button class="btn" onclick="doLogin()">Sign in</button>
  <div class="err" id="err"></div>
  <div class="hint">Default password: <b>admin</b> — change it in Settings after signing in</div>
</div>
</div>
<script>
async function doLogin(){
  const err=document.getElementById('err');
  err.classList.remove('show');
  const pw=document.getElementById('pw').value;
  if(!pw){err.textContent='Enter the password';err.classList.add('show');return}
  try{
    const r=await fetch('/api/login',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({password:pw})});
    const d=await r.json();
    if(!r.ok||!d.ok){err.textContent=d.error||'Error';err.classList.add('show');return}
    location.href='/dashboard';
  }catch(e){err.textContent='Connection failed';err.classList.add('show')}
}
</script>
</body>
</html>"""


DASHBOARD_HTML = r"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{SITE} — Panel</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=Vazirmatn:wght@300;400;500;600;700;800;900&display=swap" rel="stylesheet">
<script src="https://unpkg.com/lucide@latest/dist/umd/lucide.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js"></script>
<style>
*{margin:0;padding:0;box-sizing:border-box;-webkit-tap-highlight-color:transparent}
:root{
  --bg:#0a0d13;--panel:#111823;--panel2:#0b1119;--line:rgba(148,163,184,.10);--line2:rgba(148,163,184,.18);
  --txt:#eef2f7;--t2:#93a0b0;--t3:#57616f;
  --gold:#e8b64c;--gold2:#c98f16;--ink:#241804;
  --red:#f87171;--orange:#fb923c;--green:#34d399;--gray:#94a3b8;
  --radius:16px;--radius-sm:10px;
  --shadow:0 18px 46px -18px rgba(0,0,0,.55);
}
html{scroll-behavior:smooth}
body{font-family:'Inter','Vazirmatn',system-ui,sans-serif;background:var(--bg);color:var(--txt);min-height:100vh;display:flex}
body::before{content:'';position:fixed;inset:0;pointer-events:none;z-index:0;background:
  radial-gradient(980px 460px at 92% -10%,rgba(232,182,76,.075),transparent 55%),
  radial-gradient(760px 420px at 3% 112%,rgba(201,143,22,.06),transparent 55%)}
::-webkit-scrollbar{width:9px;height:9px}
::-webkit-scrollbar-track{background:transparent}
::-webkit-scrollbar-thumb{background:rgba(148,163,184,.18);border-radius:99px}
::-webkit-scrollbar-thumb:hover{background:rgba(148,163,184,.3)}
:focus-visible{outline:2px solid var(--gold);outline-offset:2px}

/* ── sidebar (left) ── */
.sb{position:fixed;inset:0 auto 0 0;width:242px;background:var(--panel2);border-right:1px solid var(--line);
  display:flex;flex-direction:column;padding:20px 14px;z-index:50}
.brand{position:relative;display:flex;align-items:center;gap:11px;padding:8px 8px 22px;border-bottom:1px solid var(--line);
  margin-bottom:16px;overflow:hidden}
.brand::before{content:'';position:absolute;inset:-10px auto auto -14px;width:110px;height:78px;opacity:.09;
  background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='48' height='48'%3E%3Cg fill='none' stroke='%23e8b64c' stroke-width='.8'%3E%3Crect x='4' y='4' width='40' height='40'/%3E%3Crect x='4' y='4' width='40' height='40' transform='rotate(45 24 24)'/%3E%3C/g%3E%3C/svg%3E");
  background-size:48px 48px;pointer-events:none}
.brand-badge{position:relative;width:40px;height:40px;border-radius:12px;background:linear-gradient(150deg,var(--gold),var(--gold2));
  display:flex;align-items:center;justify-content:center;color:var(--ink);flex-shrink:0;overflow:hidden;
  box-shadow:0 8px 20px -6px rgba(232,182,76,.4)}
.brand-badge svg{width:21px;height:21px}
.brand-badge img{width:100%;height:100%;object-fit:cover}
.brand b{position:relative;font-size:15.5px;font-weight:800}
.brand span{position:relative;display:block;font-size:10.5px;color:var(--t3);margin-top:2px}
.nav{margin-top:8px;flex:1;display:flex;flex-direction:column;gap:2px}
.nav-it{position:relative;display:flex;align-items:center;gap:11px;padding:11px 13px;border-radius:11px;color:var(--t2);
  font-size:13px;font-weight:600;cursor:pointer;transition:.15s}
.nav-it svg{width:17px;height:17px;flex-shrink:0}
.nav-it:hover{background:rgba(255,255,255,.035);color:var(--txt)}
.nav-it.on{background:linear-gradient(135deg,rgba(232,182,76,.15),rgba(201,143,22,.1));
  color:#fff;box-shadow:inset 0 0 0 1px rgba(232,182,76,.22)}
.nav-it.on::before{content:'';position:absolute;left:auto;right:0;top:9px;bottom:9px;width:3px;border-radius:99px;
  background:linear-gradient(180deg,var(--gold),var(--gold2))}
.sb-foot{padding-top:12px;border-top:1px solid var(--line)}
.sb-foot .nav-it{color:#fca5a5}
.sb-foot .nav-it:hover{background:rgba(239,68,68,.1);color:#f87171}
.nav-it.locked{color:var(--t3);cursor:not-allowed}
.nav-it.locked svg{color:#f87171}
.nav-it.locked.on{background:rgba(239,68,68,.1);color:#f87171;box-shadow:inset 0 0 0 1px rgba(239,68,68,.25)}
.nav-badge{margin-left:auto;background:rgba(232,182,76,.15);color:#f3d38a;padding:1px 8px;border-radius:99px;font-size:10px;font-weight:700}

/* ── content ── */
.main{position:relative;z-index:1;flex:1;margin-left:242px;padding:26px 30px 40px;min-width:0}
.topbar{display:flex;align-items:center;justify-content:space-between;margin-bottom:22px;gap:14px;flex-wrap:wrap}
.tb-title{display:flex;align-items:center;gap:11px;font-size:19px;font-weight:800}
.tb-ic{width:34px;height:34px;border-radius:10px;background:rgba(232,182,76,.12);color:var(--gold);
  display:flex;align-items:center;justify-content:center;flex-shrink:0}
.tb-ic svg{width:18px;height:18px}
.tb-sub{font-size:12px;color:var(--t3);margin-top:4px}
.tb-date{font-size:12px;color:var(--t2);background:rgba(148,163,184,.07);border:1px solid var(--line);
  padding:8px 14px;border-radius:10px;font-weight:600;white-space:nowrap}
.btn{border:none;border-radius:10px;padding:10px 16px;cursor:pointer;font-family:inherit;font-size:13px;font-weight:700;
  display:inline-flex;align-items:center;gap:7px;transition:.15s}
.btn svg{width:15px;height:15px}
.btn-p{background:linear-gradient(135deg,var(--gold),var(--gold2));color:var(--ink);box-shadow:0 10px 22px -9px rgba(232,182,76,.5)}
.btn-p:hover{filter:brightness(1.08);transform:translateY(-1px)}
.btn-g{background:rgba(148,163,184,.09);color:var(--txt);border:1px solid var(--line)}
.btn-g:hover{background:rgba(148,163,184,.15)}
.btn-r{background:rgba(239,68,68,.1);color:#f87171}
.btn-r:hover{background:rgba(239,68,68,.18)}
.btn:disabled{opacity:.55;cursor:default;transform:none!important;filter:none!important}

.pg{display:none;animation:fadein .28s ease}
.pg.on{display:block}
@keyframes fadein{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.grid{display:grid;gap:14px}
.g4{grid-template-columns:repeat(auto-fit,minmax(168px,1fr))}
.g2{grid-template-columns:repeat(auto-fit,minmax(320px,1fr))}
.panel{background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);padding:18px;box-shadow:var(--shadow)}
.panel h3{font-size:13.5px;font-weight:800;display:flex;align-items:center;gap:8px;margin-bottom:4px}
.panel h3 svg{width:16px;height:16px;color:var(--gold)}
.panel .sub{font-size:11.5px;color:var(--t3);margin-bottom:14px}
.chart-box{position:relative;height:258px}
.chart-box.sm{height:220px}

.stat{position:relative;display:flex;align-items:center;gap:13px;padding:17px;border-radius:var(--radius);background:var(--panel);
  border:1px solid var(--line);overflow:hidden;transition:.15s;box-shadow:var(--shadow)}
.stat:hover{transform:translateY(-2px);border-color:var(--line2)}
.stat-ic{width:42px;height:42px;border-radius:12px;display:flex;align-items:center;justify-content:center;flex-shrink:0}
.stat-ic svg{width:20px;height:20px}
.stat b{font-size:21px;font-weight:900;display:block;letter-spacing:-.2px;line-height:1.15}
.stat span{font-size:11.5px;color:var(--t3)}
.stat small{display:block;font-size:10.5px;color:var(--t3);margin-top:2px;font-weight:600}
.s-em{background:rgba(232,182,76,.13);color:var(--gold)}
.s-bl{background:rgba(232,182,76,.13);color:#f3d38a}
.s-am{background:rgba(251,146,60,.13);color:var(--orange)}
.s-rd{background:rgba(239,68,68,.13);color:var(--red)}
.s-gr{background:rgba(52,211,153,.13);color:var(--green)}
.live-dot{width:8px;height:8px;border-radius:99px;background:var(--green);display:inline-block;
  animation:pulse 1.5s ease-in-out infinite;margin-right:6px}
@keyframes pulse{0%,100%{opacity:1;box-shadow:0 0 0 0 rgba(52,211,153,.5)}50%{opacity:.55;box-shadow:0 0 0 6px rgba(52,211,153,0)}}

/* ── table ── */
.tbl-wrap{overflow-x:auto;border-radius:12px}
table{width:100%;border-collapse:collapse;font-size:12.5px}
th{text-align:left;color:var(--t3);font-weight:700;font-size:11px;letter-spacing:.2px;padding:11px 12px;
  border-bottom:1px solid var(--line);white-space:nowrap}
th.sort{cursor:pointer;user-select:none;transition:.15s}
th.sort:hover{color:var(--gold)}
th.sort::after{content:'↕';opacity:.35;margin-left:5px;font-size:9px}
th.sort.asc::after{content:'↑';opacity:.9}
th.sort.desc::after{content:'↓';opacity:.9}
td{padding:12px;border-bottom:1px solid var(--line);vertical-align:middle}
tr:last-child td{border-bottom:none}
tr:hover td{background:rgba(255,255,255,.018)}
tr.sel td{background:rgba(232,182,76,.06)}
.chk{width:16px;height:16px;accent-color:var(--gold);cursor:pointer;vertical-align:middle}
.ctype{display:inline-flex;align-items:center;gap:5px;padding:4px 10px;border-radius:20px;font-size:11px;font-weight:700;white-space:nowrap}
.ctype svg{width:12px;height:12px}
.ct-wg{background:rgba(232,182,76,.11);color:#f3d38a}
.ct-v2{background:rgba(232,182,76,.11);color:var(--gold)}
.ct-st{background:rgba(56,189,248,.12);color:#7dd3fc}
.chip{display:inline-flex;align-items:center;gap:6px;padding:4px 11px;border-radius:20px;font-size:11px;font-weight:700;white-space:nowrap}
.chip::before{content:'';width:6px;height:6px;border-radius:99px;background:currentColor}
.cp-ok{background:rgba(52,211,153,.12);color:var(--green)}
.cp-off{background:rgba(148,163,184,.12);color:var(--gray)}
.cp-exp{background:rgba(239,68,68,.12);color:var(--red)}
.cp-full{background:rgba(251,146,60,.12);color:var(--orange)}
.onl-chip{display:inline-flex;align-items:center;gap:6px;padding:4px 11px;border-radius:20px;font-size:11px;font-weight:700;white-space:nowrap}
.onl-chip.on{background:rgba(52,211,153,.13);color:var(--green)}
.onl-chip.zero{background:rgba(148,163,184,.1);color:var(--t3)}
.onl-chip .pd{width:6px;height:6px;border-radius:99px;background:currentColor;animation:pulse 1.6s ease-in-out infinite}
.note-chip{display:inline-flex;margin-left:5px;color:var(--gold);opacity:.75;vertical-align:middle}
.bar-wrap{width:110px;height:6px;background:rgba(148,163,184,.12);border-radius:99px;overflow:hidden;display:inline-block;vertical-align:middle}
.bar-fill{height:100%;border-radius:99px;background:linear-gradient(90deg,var(--gold),var(--gold2))}
.bar-full{background:var(--orange)}
.bar-exp{background:var(--red)}
.row-actions{display:flex;gap:6px;flex-wrap:wrap}
.mini{border:1px solid transparent;background:rgba(148,163,184,.09);color:var(--t2);width:31px;height:31px;border-radius:9px;
  cursor:pointer;display:inline-flex;align-items:center;justify-content:center;transition:.15s}
.mini:hover{background:rgba(232,182,76,.13);color:var(--gold)}
.mini svg{width:14px;height:14px}
.mini.danger:hover{background:rgba(239,68,68,.15);color:#f87171}
.empty{padding:44px 20px;text-align:center;color:var(--t3);font-size:13px}
.empty svg{width:38px;height:38px;opacity:.35;margin-bottom:10px;color:var(--gold)}
.empty p{line-height:1.9}

/* ── filters / toolbar ── */
.toolbar{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.f-input{width:100%;padding:11px 13px;border-radius:10px;border:1px solid rgba(148,163,184,.16);background:var(--panel2);
  color:var(--txt);font-family:inherit;font-size:13px;transition:.15s}
.f-input:focus{outline:none;border-color:var(--gold);box-shadow:0 0 0 3.5px rgba(232,182,76,.13)}
.f-wrap{position:relative}
.f-wrap .f-ic{position:absolute;left:12px;top:50%;transform:translateY(-50%);width:14px;height:14px;color:var(--t3);pointer-events:none}
.f-wrap .f-input{padding-left:34px}
.range{display:flex;gap:6px}
.range-btn{border:1px solid var(--line);background:var(--panel2);color:var(--t2);padding:7px 14px;border-radius:9px;cursor:pointer;
  font-family:inherit;font-size:12px;font-weight:700;transition:.15s}
.range-btn.on{background:rgba(232,182,76,.14);color:var(--gold);border-color:rgba(232,182,76,.3)}

/* ── modal ── */
.f-row{display:flex;gap:10px;flex-wrap:wrap}
.f-row>*{flex:1;min-width:130px}
label{display:block;font-size:12px;color:var(--t2);margin-bottom:7px;font-weight:500}
.in,.sel{width:100%;padding:11px 13px;border-radius:10px;border:1px solid rgba(148,163,184,.16);background:var(--panel2);
  color:var(--txt);font-family:inherit;font-size:13px;transition:.15s}
.in:focus,.sel:focus{outline:none;border-color:var(--gold);box-shadow:0 0 0 3.5px rgba(232,182,76,.13)}
.mask{position:fixed;inset:0;background:rgba(4,7,12,.68);backdrop-filter:blur(4px);z-index:100;display:none;
  align-items:center;justify-content:center;padding:18px}
.mask.open{display:flex}
.modal{position:relative;width:min(560px,100%);max-height:92vh;overflow:auto;background:var(--panel);border:1px solid var(--line);
  border-radius:20px;padding:24px;box-shadow:0 30px 80px -16px rgba(0,0,0,.6);animation:pop .22s cubic-bezier(.2,.9,.25,1)}
@keyframes pop{from{opacity:0;transform:translateY(10px) scale(.97)}to{opacity:1;transform:none}}
.modal::before{content:'';position:absolute;inset:0 0 auto 0;height:3px;border-radius:20px 20px 0 0;
  background:linear-gradient(90deg,transparent,var(--gold),transparent)}
.modal-head{display:flex;align-items:center;justify-content:space-between;margin-bottom:18px}
.modal-head h3{font-size:15px;font-weight:800;display:flex;align-items:center;gap:8px}
.modal-head h3 svg{width:18px;height:18px;color:var(--gold)}
.modal .sub{font-size:11.5px;color:var(--t3);margin-top:3px}
.mclose{background:rgba(148,163,184,.09);border:none;width:32px;height:32px;border-radius:99px;color:var(--txt);
  cursor:pointer;display:flex;align-items:center;justify-content:center;transition:.15s}
.mclose:hover{background:rgba(239,68,68,.14);color:#f87171}
.mclose svg{width:16px;height:16px}

/* ── tabs ── */
.tabs{display:flex;gap:6px;background:var(--panel2);border:1px solid var(--line);border-radius:11px;padding:4px;margin-bottom:14px;width:max-content}
.tab-btn{border:none;background:transparent;color:var(--t2);padding:8px 16px;border-radius:8px;cursor:pointer;font-family:inherit;
  font-size:12.5px;font-weight:700;display:inline-flex;align-items:center;gap:6px;transition:.15s}
.tab-btn svg{width:14px;height:14px}
.tab-btn.on{background:rgba(232,182,76,.14);color:var(--gold)}
.tab-pane{display:none}
.tab-pane.on{display:block}

/* ── detail ── */
.dl-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:10px;margin-bottom:14px}
.dl-box{background:var(--panel2);border:1px solid var(--line);border-radius:12px;padding:13px}
.dl-box span{display:block;font-size:11px;color:var(--t3);margin-bottom:5px}
.dl-box b{font-size:13.5px;font-weight:800;word-break:break-all}
.mono{font-family:ui-monospace,Consolas,monospace;font-size:11.5px;direction:ltr;text-align:left;white-space:pre-wrap;
  word-break:break-all;background:var(--panel2);border:1px solid var(--line);border-radius:10px;padding:12px;margin:8px 0;
  max-height:180px;overflow:auto;line-height:1.7}
.qr-box{display:flex;justify-content:center;padding:12px}
.qr-box img{width:190px;height:190px;border-radius:14px;background:#fff;padding:8px;box-shadow:0 12px 30px -10px rgba(0,0,0,.4)}
.copy-row{display:flex;gap:8px;align-items:center}
.copy-row .in{flex:1;min-width:0;font-family:ui-monospace,monospace;font-size:11.5px;text-align:left}

/* ── bulk selection bar ── */
.bulk-bar{position:fixed;bottom:20px;left:50%;transform:translateX(-50%);z-index:120;background:linear-gradient(135deg,var(--gold),var(--gold2));
  color:var(--ink);padding:11px 16px;border-radius:14px;display:none;align-items:center;gap:12px;box-shadow:0 18px 44px -12px rgba(0,0,0,.6);
  font-weight:700;font-size:13px;animation:pop .2s ease}
.bulk-bar.on{display:flex}
.bulk-bar button{background:#7f1d1d;color:#fff;border:none;padding:8px 14px;border-radius:9px;cursor:pointer;font-family:inherit;
  font-weight:700;font-size:12px;display:inline-flex;align-items:center;gap:6px}
.bulk-bar button svg{width:13px;height:13px}

/* ── toast ── */
.toast{position:fixed;bottom:24px;left:50%;transform:translateX(-50%) translateY(90px);background:linear-gradient(135deg,var(--gold),var(--gold2));
  color:var(--ink);padding:12px 22px;border-radius:11px;font-size:13px;font-weight:700;z-index:200;opacity:0;
  transition:.3s cubic-bezier(.2,.9,.25,1);box-shadow:0 16px 40px -10px rgba(0,0,0,.5)}
.toast.show{opacity:1;transform:translateX(-50%) translateY(0)}
.toast.err{background:#ef4444;color:#fff}

.danger-panel{border:1px solid rgba(239,68,68,.22)}
.danger-panel h3{color:#f87171}
.danger-panel h3 svg{color:#f87171}
.token-box{direction:ltr;text-align:left;font-family:ui-monospace,Consolas,monospace;font-size:12px;background:var(--panel2);
  border:1px solid var(--line);border-radius:10px;padding:12px;word-break:break-all;line-height:1.7}

/* ── protocol cards ── */
.proto-cards{display:grid;gap:8px;margin-bottom:12px}
.proto-card{position:relative;display:flex;align-items:center;gap:12px;padding:14px 16px;border-radius:12px;
  background:var(--panel2);border:1.5px solid var(--line);cursor:pointer;transition:.15s}
.proto-card:hover{border-color:rgba(232,182,76,.3)}
.proto-card.active{border-color:var(--gold);background:rgba(232,182,76,.06);box-shadow:inset 0 0 0 1px rgba(232,182,76,.2)}
.proto-card-check{width:22px;height:22px;border-radius:99px;border:1.5px solid var(--line);display:flex;align-items:center;
  justify-content:center;flex-shrink:0;transition:.15s;font-size:12px;color:transparent}
.proto-card.active .proto-card-check{border-color:var(--gold);background:var(--gold);color:var(--ink)}
.proto-card-icon{width:36px;height:36px;border-radius:10px;background:rgba(232,182,76,.1);color:var(--gold);
  display:flex;align-items:center;justify-content:center;flex-shrink:0}
.proto-card-icon svg{width:18px;height:18px}
.proto-card-title{font-size:13px;font-weight:700}
.proto-card-desc{font-size:11px;color:var(--t3);margin-top:2px}

/* ── chip row ── */
.chip-row{display:flex;gap:6px;flex-wrap:wrap;margin-top:8px}
.chip-btn{border:1px solid var(--line);background:var(--panel2);color:var(--t2);padding:5px 12px;border-radius:8px;
  cursor:pointer;font-family:inherit;font-size:11px;font-weight:600;transition:.15s}
.chip-btn:hover{border-color:rgba(232,182,76,.3);color:var(--txt)}
.chip-btn.on{background:rgba(232,182,76,.14);color:var(--gold);border-color:rgba(232,182,76,.35)}

@media(max-width:820px){
  .sb{width:100%;height:auto;position:sticky;top:0;flex-direction:row;align-items:center;overflow-x:auto;padding:12px;border-right:none;border-bottom:1px solid var(--line)}
  .brand{padding:4px 8px;border:none;margin:0}
  .brand span{display:none}
  .nav{display:flex;flex-direction:row;flex:1;margin:0;overflow-x:auto;gap:2px}
  .nav-it{white-space:nowrap;padding:9px 12px}
  .nav-it.on::before{left:9px;right:9px;top:auto;bottom:0;height:3px;width:auto}
  .nav-badge{display:none}
  .sb-foot{border:none;padding:0}
  .main{margin-left:0;padding:16px}
  .tb-date{display:none}
}
@keyframes spin{to{transform:rotate(360deg)}}
@media(prefers-reduced-motion:reduce){*{animation-duration:.001ms!important;transition-duration:.001ms!important}}
</style>
</head>
<body>

<aside class="sb" id="sb">
  <div class="brand">
    <div class="brand-badge"><img src="/logo.webp" alt="logo"></div>
    <div><b id="sb-site">{SITE}</b><span>پهلوی VPN service</span></div>
  </div>
  <nav class="nav">
    <div class="nav-it on" data-pg="overview"><svg data-lucide="layout-dashboard"></svg> Dashboard</div>
    <div class="nav-it" data-pg="configs"><svg data-lucide="list-checks"></svg> Configs <span class="nav-badge" id="cfg-badge">0</span></div>
    <div class="nav-it" data-pg="servers"><svg data-lucide="server"></svg> Servers <span class="nav-badge" id="srv-badge" style="display:none">0</span></div>
    <div class="nav-it" data-pg="analytics"><svg data-lucide="bar-chart-3"></svg> Analytics</div>
    <div class="nav-it locked" data-pg="netmeli"><svg data-lucide="lock"></svg> نت ملی</div>
    <div class="nav-it" data-pg="settings"><svg data-lucide="settings"></svg> Settings</div>
  </nav>
  <div class="sb-foot"><div class="nav-it" onclick="doLogout()"><svg data-lucide="log-out"></svg> Sign out</div></div>
</aside>

<main class="main">

  <!-- ═══ dashboard ═══ -->
  <section class="pg on" id="pg-overview">
    <div class="topbar">
      <div><div class="tb-title"><div class="tb-ic"><svg data-lucide="layout-dashboard"></svg></div> Dashboard</div>
        <div class="tb-sub">Live overview — online clients, usage and config status</div></div>
      <div style="display:flex;gap:8px;align-items:center">
        <div class="tb-date" id="clock">—</div>
        <button class="btn btn-g" onclick="refreshAll()"><svg data-lucide="refresh-cw"></svg> Refresh</button>
      </div>
    </div>
    <div class="grid g4">
      <div class="stat"><div class="stat-ic s-em"><svg data-lucide="list-checks"></svg></div><div><b id="st-total">0</b><span>Total configs</span></div></div>
      <div class="stat"><div class="stat-ic s-gr"><svg data-lucide="radio"></svg></div><div><b><span class="live-dot" id="st-online-dot"></span><span id="st-online">0</span></b><span>Online now</span></div></div>
      <div class="stat"><div class="stat-ic s-bl"><svg data-lucide="zap"></svg></div><div><b id="st-v2">0</b><span>VLESS configs</span></div></div>
      <div class="stat"><div class="stat-ic s-em"><svg data-lucide="check-circle-2"></svg></div><div><b id="st-active">0</b><span>Active</span></div></div>
      <div class="stat"><div class="stat-ic s-am"><svg data-lucide="database"></svg></div><div><b id="st-usage" style="font-size:17px">0</b><span>Usage / limit</span></div></div>
      <div class="stat"><div class="stat-ic s-am"><svg data-lucide="calendar-clock"></svg></div><div><b id="st-expiring">0</b><span>Expiring soon</span></div></div>
      <div class="stat"><div class="stat-ic s-rd"><svg data-lucide="calendar-x"></svg></div><div><b id="st-expired">0</b><span>Expired</span></div></div>
      <div class="stat"><div class="stat-ic s-am"><svg data-lucide="battery-warning"></svg></div><div><b id="st-full">0</b><span>Quota full</span></div></div>
    </div>
    <div style="height:16px"></div>
    <div class="grid g2">
      <div class="panel">
        <h3><svg data-lucide="activity"></svg> Traffic trend</h3>
        <div class="sub">Download / Upload — last 7 days</div>
        <div class="chart-box"><canvas id="traffic-chart"></canvas></div>
      </div>
      <div class="panel">
        <h3><svg data-lucide="pie-chart"></svg> Config status</h3>
        <div class="sub">Active / Expired / Quota full / Disabled</div>
        <div class="chart-box sm"><canvas id="donut-chart"></canvas></div>
      </div>
    </div>
    <div style="height:16px"></div>
    <div class="grid g2">
      <div class="panel" style="grid-column:1/-1">
        <h3><svg data-lucide="clock"></svg> Recent configs</h3>
        <div class="sub">Last 8 created configs</div>
        <div class="tbl-wrap"><table id="recent-tbl"><thead><tr><th>Name</th><th>Type</th><th>Status</th><th>Usage</th></tr></thead><tbody></tbody></table></div>
      </div>
    </div>
  </section>

  <!-- ═══ configs ═══ -->
  <section class="pg" id="pg-configs">
    <div class="topbar">
      <div><div class="tb-title"><div class="tb-ic"><svg data-lucide="list-checks"></svg></div> Configs</div>
        <div class="tb-sub">Create, manage, download and monitor VLESS & WireGuard configs</div></div>
      <div class="toolbar">
        <div class="f-wrap" style="width:190px"><svg class="f-ic" data-lucide="search"></svg>
          <input class="f-input" id="f-q" placeholder="Search…" oninput="loadConfigs()"></div>
        <select class="sel" id="f-st" style="width:140px" onchange="loadConfigs()">
          <option value="">All statuses</option>
          <option value="active">Active</option>
          <option value="expired">Expired</option>
          <option value="full">Quota full</option>
          <option value="off">Disabled</option>
        </select>
        <select class="sel" id="f-ty" style="width:140px" onchange="loadConfigs()">
          <option value="">All types</option>
          <option value="v2ray">VLESS</option>
          <option value="wg">WireGuard</option>
        </select>
        <button class="btn btn-p" onclick="openCreate()"><svg data-lucide="plus"></svg> New config</button>
      </div>
    </div>
    <div class="panel">
      <div class="tbl-wrap"><table id="cfg-tbl"><thead><tr>
        <th style="width:34px"><input type="checkbox" class="chk" id="sel-all" onchange="toggleAll(this)"></th>
        <th class="sort" data-k="name">Name</th>
        <th>Type</th>
        <th>Online</th>
        <th>Endpoint</th>
        <th class="sort" data-k="volume_gb">Volume</th>
        <th class="sort" data-k="used_bytes">Usage</th>
        <th class="sort" data-k="expires_at">Expires</th>
        <th class="sort" data-k="status">Status</th>
        <th>Actions</th>
      </tr></thead><tbody></tbody></table></div>
      <div class="empty" id="cfg-empty" style="display:none"><svg data-lucide="inbox"></svg><p>No configs yet — configs are created by you, from scratch</p>
        <button class="btn btn-p" style="margin-top:14px" onclick="openCreate()"><svg data-lucide="plus"></svg> Create your first config</button></div>
    </div>
  </section>

  <!-- ═══ servers ═══ -->
  <section class="pg" id="pg-servers">
    <div class="topbar">
      <div><div class="tb-title"><div class="tb-ic"><svg data-lucide="server"></svg></div> WireGuard servers</div>
        <div class="tb-sub">Define WireGuard servers to build WG configs — PublicKey and subnet per server</div></div>
      <button class="btn btn-p" onclick="openAddServer()"><svg data-lucide="plus"></svg> New server</button>
    </div>
    <div class="panel">
      <div class="tbl-wrap"><table id="srv-tbl"><thead><tr>
        <th>Name</th><th>Address / port</th><th>Subnet</th><th>PublicKey</th><th>Created</th><th>Actions</th>
      </tr></thead><tbody></tbody></table></div>
      <div class="empty" id="srv-empty" style="display:none"><svg data-lucide="server"></svg><p>No servers defined — add your WireGuard server's PublicKey and address first</p></div>
    </div>
  </section>

  <!-- ═══ net meli (locked) ═══ -->
  <section class="pg" id="pg-netmeli">
    <div class="topbar">
      <div><div class="tb-title"><div class="tb-ic"><svg data-lucide="lock"></svg></div> نت ملی</div>
        <div class="tb-sub">NET MELI — this section is locked</div></div>
    </div>
    <div class="panel" style="text-align:center;padding:60px 20px">
      <div style="width:64px;height:64px;margin:0 auto 16px;border-radius:18px;background:rgba(248,113,113,.12);display:flex;align-items:center;justify-content:center">
        <svg data-lucide="lock" style="width:30px;height:30px;color:#f87171"></svg>
      </div>
      <h3 style="margin:0 0 6px">Locked</h3>
      <div class="sub">This section is not available yet.</div>
    </div>
  </section>

  <!-- ═══ analytics ═══ -->
  <section class="pg" id="pg-analytics">
    <div class="topbar">
      <div><div class="tb-title"><div class="tb-ic"><svg data-lucide="bar-chart-3"></svg></div> Analytics</div>
        <div class="tb-sub">Traffic trend, status distribution, top consumers and the WireGuard agent</div></div>
      <div class="range">
        <button class="range-btn" data-r="24" onclick="setRange(24)">24h</button>
        <button class="range-btn on" data-r="7" onclick="setRange(7)">7d</button>
        <button class="range-btn" data-r="30" onclick="setRange(30)">30d</button>
      </div>
    </div>
    <div class="grid g2">
      <div class="panel" style="grid-column:1/-1">
        <h3><svg data-lucide="trending-up"></svg> Total usage trend</h3>
        <div class="sub" id="an-sub">Download / Upload — last 7 days</div>
        <div class="chart-box"><canvas id="traffic-big"></canvas></div>
      </div>
      <div class="panel">
        <h3><svg data-lucide="pie-chart"></svg> Status distribution</h3>
        <div class="sub">All configs</div>
        <div class="chart-box sm"><canvas id="donut-big"></canvas></div>
      </div>
      <div class="panel">
        <h3><svg data-lucide="trophy"></svg> Top consumers</h3>
        <div class="sub">Top 10 configs by usage</div>
        <div class="tbl-wrap"><table id="top-tbl"><thead><tr><th>#</th><th>Name</th><th>Type</th><th>Usage</th><th>Volume</th><th>Percent</th></tr></thead><tbody></tbody></table></div>
      </div>
    </div>
    <div style="height:16px"></div>
    <div class="panel">
      <h3><svg data-lucide="shield"></svg> WireGuard agent (automatic usage reporting)</h3>
      <div class="sub">Put the token in <span dir="ltr">wg-agent.sh</span> so WG peer usage is reported to the panel every minute. URL: <span dir="ltr">/api/agent/usage</span></div>
      <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">
        <div class="token-box" id="ag-token" style="flex:1;min-width:220px">—</div>
        <button class="btn btn-g" onclick="cpMono('ag-token',this)"><svg data-lucide="copy"></svg> Copy</button>
        <button class="btn btn-g" onclick="regenAgent()"><svg data-lucide="refresh-cw"></svg> Generate new token</button>
      </div>
    </div>
  </section>

  <!-- ═══ settings ═══ -->
  <section class="pg" id="pg-settings">
    <div class="topbar">
      <div><div class="tb-title"><div class="tb-ic"><svg data-lucide="settings"></svg></div> Settings</div>
        <div class="tb-sub">Security, backup, system info and danger zone</div></div>
    </div>
    <div class="grid g2">
      <div class="panel">
        <h3><svg data-lucide="key-round"></svg> Change password</h3>
        <div class="sub">Enter a new password (at least 4 characters)</div>
        <div style="margin-bottom:12px"><label>New password</label><input class="in" id="st-pw" type="password" placeholder="••••••••"></div>
        <button class="btn btn-p" onclick="saveSettings()"><svg data-lucide="save"></svg> Save</button>
      </div>
      <div class="panel">
        <h3><svg data-lucide="download"></svg> Backup</h3>
        <div class="sub">Download the full database (configs, servers and settings)</div>
        <div style="display:flex;gap:8px;flex-wrap:wrap">
          <button class="btn btn-p" onclick="location.href='/api/backup'"><svg data-lucide="folder-download"></svg> Download database backup</button>
        </div>
      </div>
      <div class="panel">
        <h3><svg data-lucide="info"></svg> System info</h3>
        <div class="sub">Version and runtime status</div>
        <div class="dl-grid" style="grid-template-columns:repeat(auto-fit,minmax(110px,1fr));margin:0">
          <div class="dl-box"><span>Panel version</span><b>2.0</b></div>
          <div class="dl-box"><span>Total configs</span><b id="sys-total">—</b></div>
          <div class="dl-box"><span>Servers</span><b id="sys-servers">—</b></div>
          <div class="dl-box"><span>DB size</span><b id="sys-db">—</b></div>
          <div class="dl-box"><span>Server time</span><b id="sys-time" style="font-size:11px">—</b></div>
        </div>
      </div>
      <div class="panel danger-panel">
        <h3><svg data-lucide="alert-triangle"></svg> Danger zone</h3>
        <div class="sub">These actions cannot be undone</div>
        <div style="display:flex;gap:8px;flex-wrap:wrap">
          <button class="btn btn-r" onclick="resetAllUsage()"><svg data-lucide="rotate-ccw"></svg> Reset all usage</button>
          <button class="btn btn-r" onclick="deleteExpired()"><svg data-lucide="trash-2"></svg> Delete disabled configs</button>
        </div>
      </div>
      <div class="panel" style="grid-column:1/-1">
        <h3><svg data-lucide="info"></svg> Quick guide</h3>
        <div class="sub" style="line-height:2">1) Build a VLESS or WireGuard config from "New config" — the VLESS endpoint auto-fills with this panel's domain. 2) For WireGuard, first define the WG server (PublicKey + subnet) under "Servers". 3) Import the link into v2rayNG / WireGuard or use the per-config subscription link. 4) Usage is recorded automatically — see charts and top consumers under "Analytics". 5) Online clients are shown live.</div>
      </div>
    </div>
  </section>
</main>

<!-- bulk selection bar -->
<div class="bulk-bar" id="bulk-bar">
  <span id="bulk-count">0</span> configs selected
  <button onclick="bulkDelete()"><svg data-lucide="trash-2"></svg> Delete</button>
  <button style="background:rgba(36,24,4,.25)" onclick="clearSel()">Cancel</button>
</div>

<!-- create config modal -->
<div class="mask" id="mk-mask">
  <div class="modal" style="width:min(560px,100%)">
    <div class="modal-head"><div><h3><svg data-lucide="plus-circle"></svg> New config</h3><div class="sub">Name, type, volume, duration and user limit</div></div>
      <button class="mclose" onclick="closeModal('mk-mask')"><svg data-lucide="x"></svg></button></div>
    <div style="margin-bottom:12px"><label>Config name</label><input class="in" id="mk-name" placeholder="e.g. Ali — user 1"></div>
    <div class="f-row">
      <div><label>Type</label>
        <select class="sel" id="mk-type" onchange="onTypeChange()">
          <option value="v2ray">VLESS (v2ray)</option>
          <option value="wg">WireGuard (WG)</option>
        </select></div>
    </div>
    <div id="mk-server-wrap" style="display:none;margin-bottom:12px"><label>WireGuard server</label>
      <select class="sel" id="mk-server" onchange="onServerChange()"><option value="">— select server —</option></select>
      <div class="sub" id="mk-free" style="margin-top:6px"></div></div>
    <div class="f-row">
      <div><label>Volume (GB)</label><input class="in" id="mk-vol" type="number" min="0" step="1" value="100"></div>
      <div><label>Duration (days)</label><input class="in" id="mk-days" type="number" min="1" step="1" value="30"></div>
    </div>
    <!-- ── Protocol ── -->
    <div id="mk-proto-wrap" style="margin-bottom:12px">
      <label>Transport protocol</label>
      <div class="proto-cards" style="grid-template-columns:repeat(2,1fr)">
        <div class="proto-card active" data-val="vless-ws" onclick="selectProto('vless-ws',this)">
          <div class="proto-card-check"><svg data-lucide="check" style="width:12px;height:12px"></svg></div>
          <div class="proto-card-icon"><svg data-lucide="link"></svg></div>
          <div><div class="proto-card-title">VLESS / WS</div><div class="proto-card-desc">Stable and universal</div></div>
        </div>
        <div class="proto-card" data-val="xhttp" onclick="selectProto('xhttp',this)">
          <div class="proto-card-check"><svg data-lucide="check" style="width:12px;height:12px"></svg></div>
          <div class="proto-card-icon"><svg data-lucide="zap"></svg></div>
          <div><div class="proto-card-title">XHTTP</div><div class="proto-card-desc">Packet-up / stream-up</div></div>
        </div>
      </div>
      <input type="hidden" id="mk-proto" value="vless-ws">
    </div>
    <!-- ── Fingerprint + ALPN ── -->
    <div id="mk-extra-wrap">
      <div class="f-row" style="margin-bottom:12px">
        <div><label>Fingerprint (uTLS)</label>
          <select class="sel" id="mk-fp">
            <option value="chrome" selected>chrome</option>
            <option value="firefox">firefox</option>
            <option value="safari">safari</option>
            <option value="ios">ios</option>
            <option value="android">android</option>
            <option value="edge">edge</option>
            <option value="360">360</option>
            <option value="qq">qq</option>
            <option value="random">random</option>
            <option value="randomized">randomized</option>
          </select></div>
        <div><label>ALPN</label>
          <select class="sel" id="mk-alpn-preset" onchange="onAlpnPresetChange()">
            <option value="">Protocol default</option>
            <option value="h2,http/1.1">h2,http/1.1</option>
            <option value="http/1.1">http/1.1</option>
            <option value="h2">h2</option>
            <option value="__custom__">Custom…</option>
          </select>
          <input class="in" id="mk-alpn" placeholder="Custom ALPN value" style="display:none;margin-top:8px">
        </div>
      </div>
    </div>
    <!-- ── User limit + Speed limit ── -->
    <div class="f-row" style="margin-bottom:12px">
      <div><label>User limit (concurrent)</label><input class="in" id="mk-maxc" type="number" min="0" step="1" value="0"></div>
      <div><label>Speed limit</label>
        <div style="display:flex;gap:6px;align-items:center">
          <input class="in" id="mk-speed" type="number" min="0" step="0.5" value="0" style="flex:1">
          <select class="sel" id="mk-speed-unit" style="width:90px;flex:none">
            <option value="MBIT" selected>Mbps</option>
            <option value="KB">KB/s</option>
            <option value="MB">MB/s</option>
          </select>
        </div>
        <div class="chip-row" id="speed-chips">
          <span class="chip-btn on" onclick="setSpeedLimit(0,this)">Unlimited</span>
          <span class="chip-btn" onclick="setSpeedLimit(1,this)">1 Mbps</span>
          <span class="chip-btn" onclick="setSpeedLimit(5,this)">5 Mbps</span>
          <span class="chip-btn" onclick="setSpeedLimit(10,this)">10 Mbps</span>
          <span class="chip-btn" onclick="setSpeedLimit(25,this)">25 Mbps</span>
        </div>
      </div>
    </div>
    <div class="f-row" style="margin-top:12px">
      <div id="mk-uuid-wrap"><label>Custom UUID (single VLESS)</label><input class="in" id="mk-uuid" dir="ltr" placeholder="auto-generated"></div>
    </div>
    <div style="margin-top:12px"><label>Notes (optional)</label><input class="in" id="mk-notes" placeholder="Short description, user number..."></div>
    <div class="sub" style="margin:8px 0 2px">Volume 0 = unlimited — user limit 0 = unlimited</div>
    <div class="sub" id="mk-v2-note" style="margin:10px 0 2px;color:var(--t2)">
      VLESS endpoint = this panel's address/domain — filled automatically.
    </div>
    <button class="btn btn-p" style="width:100%;margin-top:14px" onclick="createConfig()"><svg data-lucide="save"></svg> Create</button>
  </div>
</div>

<!-- new server modal -->
<div class="mask" id="sv-mask">
  <div class="modal" style="width:min(500px,100%)">
    <div class="modal-head"><div><h3><svg data-lucide="server"></svg> New WireGuard server</h3><div class="sub">Your WG server details (runs on the WG server itself)</div></div>
      <button class="mclose" onclick="closeModal('sv-mask')"><svg data-lucide="x"></svg></button></div>
    <div style="margin-bottom:12px"><label>Server name</label><input class="in" id="sv-name" placeholder="e.g. Germany server"></div>
    <div class="f-row">
      <div><label>Address (IP/domain)</label><input class="in" id="sv-host" dir="ltr" placeholder="vpn.example.com"></div>
      <div><label>Port</label><input class="in" id="sv-port" type="number" value="51820"></div>
    </div>
    <div style="margin-top:12px"><label>Subnet</label><input class="in" id="sv-subnet" dir="ltr" value="10.0.0.0/24"></div>
    <div style="margin-top:12px"><label>Server PublicKey (from wg show / wg genkey)</label>
      <input class="in" id="sv-pubkey" dir="ltr" placeholder="Base64, e.g. AbCdEf..."></div>
    <button class="btn btn-p" style="width:100%;margin-top:14px" onclick="addServer()"><svg data-lucide="save"></svg> Save</button>
  </div>
</div>

<!-- config detail modal -->
<div class="mask" id="dl-mask">
  <div class="modal" style="width:min(620px,100%)">
    <div class="modal-head"><div><h3><svg data-lucide="file-json"></svg> Config details <span id="dl-name" style="color:var(--gold)"></span></h3><div class="sub" id="dl-sub"></div></div>
      <button class="mclose" onclick="closeModal('dl-mask')"><svg data-lucide="x"></svg></button></div>
    <div class="dl-grid">
      <div class="dl-box"><span>Endpoint</span><b id="dl-addr" dir="ltr" style="display:block;text-align:left;font-size:11px">—</b></div>
      <div class="dl-box"><span>Volume</span><b id="dl-vol">—</b></div>
      <div class="dl-box"><span>Usage</span><b id="dl-used">—</b></div>
      <div class="dl-box"><span>Expires</span><b id="dl-exp" style="font-size:12px">—</b></div>
      <div class="dl-box"><span>User limit</span><b id="dl-users">—</b></div>
      <div class="dl-box"><span>Status</span><b id="dl-status">—</b></div>
      <div class="dl-box"><span>Protocol</span><b id="dl-proto">—</b></div>
      <div class="dl-box"><span>Fingerprint</span><b id="dl-fp" style="font-size:12px">—</b></div>
      <div class="dl-box"><span>ALPN</span><b id="dl-alpn" style="font-size:12px">—</b></div>
      <div class="dl-box"><span>Speed limit</span><b id="dl-speed">—</b></div>
    </div>
    <div style="margin-bottom:14px"><label>Notes</label><div class="dl-box" style="margin:0;padding:11px"><span style="display:block;font-size:12px;color:var(--t2)">—</span><b id="dl-notes" style="font-size:12.5px;font-weight:600">—</b></div></div>
    <div class="tabs">
      <button class="tab-btn on" id="dl-tab-get" onclick="switchTab('get')"><svg data-lucide="download"></svg> Get</button>
      <button class="tab-btn" id="dl-tab-json" onclick="switchTab('json')"><svg data-lucide="file-code-2"></svg> Text / JSON</button>
    </div>
    <div class="tab-pane on" id="dl-pane-get">
      <div id="dl-linkarea"></div>
      <div class="qr-box" id="dl-qr"></div>
      <div class="sub" style="text-align:center">Scan the QR in your client — or copy the link and add it directly</div>
    </div>
    <div class="tab-pane" id="dl-pane-json">
      <div id="dl-jsonarea"></div>
    </div>
    <div style="display:flex;gap:8px;margin-top:16px;flex-wrap:wrap">
      <button class="btn btn-g" onclick="pingCfg(_cur&&_cur.config.id,this)"><svg data-lucide="activity"></svg> Ping</button>
      <span style="flex:1"></span>
      <button class="btn btn-g" onclick="cfgAction('extend')"><svg data-lucide="calendar-plus"></svg> Extend</button>
      <button class="btn btn-g" onclick="cfgAction('set_clients')"><svg data-lucide="users"></svg> User limit</button>
      <button class="btn btn-g" onclick="cfgAction('set_volume')"><svg data-lucide="database"></svg> Volume</button>
      <button class="btn btn-g" onclick="cfgAction('set_notes')"><svg data-lucide="sticky-note"></svg> Notes</button>
      <button class="btn btn-g" onclick="cfgAction('set_fingerprint')"><svg data-lucide="fingerprint"></svg> FP</button>
      <button class="btn btn-g" onclick="cfgAction('set_alpn')"><svg data-lucide="radio"></svg> ALPN</button>
      <button class="btn btn-g" onclick="cfgAction('set_speed_limit')"><svg data-lucide="gauge"></svg> Speed</button>
      <button class="btn btn-g" onclick="cfgAction('reset_usage')"><svg data-lucide="rotate-ccw"></svg> Reset usage</button>
      <button class="btn btn-g" onclick="cfgAction('toggle')"><svg data-lucide="power"></svg> Enable/Disable</button>
      <button class="btn btn-r" onclick="cfgAction('delete')"><svg data-lucide="trash-2"></svg> Delete</button>
    </div>
  </div>
</div>

<div class="toast" id="toast"></div>

<script>
function toast(msg,type){
  const t=document.getElementById('toast');
  t.textContent=msg;t.className='toast show'+(type?' '+type:'');
  clearTimeout(toast._t);toast._t=setTimeout(()=>t.classList.remove('show'),2600);
}
function fmtB(b){
  b=b||0;
  if(b<1024)return b+' B';
  if(b<1024**2)return (b/1024).toFixed(1)+' KB';
  if(b<1024**3)return (b/1024**2).toFixed(2)+' MB';
  if(b<1024**4)return (b/1024**3).toFixed(2)+' GB';
  return (b/1024**4).toFixed(2)+' TB';
}
function fmtShort(b){
  b=b||0;
  if(b<1024)return b+'B';
  if(b<1024**2)return (b/1024).toFixed(0)+'K';
  if(b<1024**3)return (b/1024**2).toFixed(0)+'M';
  if(b<1024**4)return (b/1024**3).toFixed(1)+'G';
  return (b/1024**4).toFixed(1)+'T';
}
function toFa(n){return n}
function esc(s){return String(s||'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}
function daysLeft(exp){if(!exp)return null;return Math.ceil((new Date(exp)-Date.now())/864e5)}
function faDate(s){try{return new Date(s).toLocaleDateString('en-GB')}catch(e){return s||'—'}}
function fmtDate(s){try{return new Date(s).toLocaleString('en-GB')}catch(e){return s||'—'}}
function setText(id,v){document.getElementById(id).textContent=v}
function statusChip(st){
  const m={active:['Active','cp-ok'],expired:['Expired','cp-exp'],full:['Quota full','cp-full'],off:['Disabled','cp-off']};
  const v=m[st]||['—','cp-off'];
  return '<span class="chip '+v[1]+'">'+v[0]+'</span>';
}
function typeChip(t,proto){
  if(t==='wg')return '<span class="ctype ct-wg"><svg data-lucide="server"></svg> WG</span>';
  if(t==='stealth')return '<span class="ctype ct-st"><svg data-lucide="shield"></svg> STEALTH</span>';
  const p=proto||'vless-ws';
  const plabel=p==='xhttp'?'XHTTP':'VLESS·WS';
  return '<span class="ctype ct-v2"><svg data-lucide="zap"></svg> '+plabel+'</span>';
}
function protoBadge(p){
  const m={'vless-ws':'VLESS·WS','xhttp':'XHTTP'};
  return '<span class="ctype ct-v2" style="font-size:10px">'+(m[p]||'VLESS·WS')+'</span>';
}
function bar(st,used,limit){
  if(!limit)return '<div class="bar-wrap" style="width:90px"><div class="bar-fill" style="width:0%"></div></div> —';
  const pct=Math.min(100,Math.round(used/limit*100));
  const cls=st==='full'?'bar-full':st==='expired'?'bar-exp':'bar-fill';
  return '<div class="bar-wrap"><div class="'+cls+'" style="width:'+pct+'%"></div></div> '+pct+'%';
}

/* ── charts ── */
let _charts={};
function storeChart(key,ch){if(_charts[key]){try{_charts[key].destroy()}catch(e){}}_charts[key]=ch}
function trafficChart(canvasId,labels,rx,tx){
  const cv=document.getElementById(canvasId);
  if(!cv)return null;
  if(!window.Chart){cv.parentElement.innerHTML='<div class="sub" style="text-align:center;padding:40px">Chart unavailable (CDN blocked)</div>';return null}
  const ctx=cv.getContext('2d');
  return new Chart(ctx,{type:'line',data:{labels:labels,datasets:[
    {label:'Download',data:rx,borderColor:'#e8b64c',backgroundColor:'rgba(232,182,76,.14)',fill:true,tension:.35,pointRadius:0,borderWidth:2},
    {label:'Upload',data:tx,borderColor:'#60a5fa',backgroundColor:'rgba(96,165,250,.08)',fill:true,tension:.35,pointRadius:0,borderWidth:2}
  ]},options:{responsive:true,maintainAspectRatio:false,
    plugins:{legend:{labels:{color:'#93a0b0',usePointStyle:true,font:{family:'Inter',size:11}}},
      tooltip:{callbacks:{label:c=>c.dataset.label+': '+fmtB(c.parsed.y)}}},
    scales:{x:{ticks:{color:'#57616f',maxTicksLimit:8,font:{family:'Inter'}},grid:{color:'rgba(148,163,184,.07)'}},
      y:{ticks:{color:'#57616f',callback:v=>fmtShort(v),font:{family:'Inter'}},grid:{color:'rgba(148,163,184,.07)'}}}}});
}
function donutChart(canvasId,stats){
  const cv=document.getElementById(canvasId);
  if(!cv)return null;
  if(!window.Chart){cv.parentElement.innerHTML='<div class="sub" style="text-align:center;padding:40px">Chart unavailable (CDN blocked)</div>';return null}
  const ctx=cv.getContext('2d');
  return new Chart(ctx,{type:'doughnut',data:{labels:['Active','Expired','Quota full','Disabled'],datasets:[{data:[stats.active||0,stats.expired||0,stats.full||0,stats.off||0],backgroundColor:['#34d399','#f87171','#fb923c','#64748b'],borderColor:'#0b1119',borderWidth:3}]},
    options:{responsive:true,maintainAspectRatio:false,cutout:'62%',
      plugins:{legend:{position:'bottom',labels:{color:'#93a0b0',padding:14,usePointStyle:true,font:{family:'Inter',size:11}}}}}});
}
function fmtLabel(ts,gran){const d=new Date(ts);return gran==='hour'?d.toLocaleTimeString('en-GB',{hour:'2-digit',minute:'2-digit'}):d.toLocaleDateString('en-GB',{month:'short',day:'numeric'})}
async function loadHistory(canvasId,key,days,gran){
  try{
    const r=await fetch('/api/stats/history?days='+days+'&gran='+gran),d=await r.json();
    if(!r.ok)return;
    const labels=(d.labels||[]).map(ts=>fmtLabel(ts,gran));
    storeChart(key,trafficChart(canvasId,labels,d.rx,d.tx));
  }catch(e){}
}

/* ── navigation ── */
const loaders={overview:loadOverview,configs:loadConfigs,servers:loadServers,analytics:loadAnalytics,settings:loadSettings};
function navTo(name){
  if(document.querySelector('.nav-it[data-pg="'+name+'"]')?.classList.contains('locked')){
    toast('This section is locked','err');return;
  }
  document.querySelectorAll('.nav-it').forEach(n=>n.classList.toggle('on',n.dataset.pg===name));
  document.querySelectorAll('.pg').forEach(p=>p.classList.toggle('on',p.id==='pg-'+name));
  if(loaders[name])loaders[name]();
  window.scrollTo({top:0});
}
document.querySelectorAll('.nav-it[data-pg]').forEach(el=>el.addEventListener('click',()=>navTo(el.dataset.pg)));
function openModal(id){document.getElementById(id).classList.add('open')}
function closeModal(id){document.getElementById(id).classList.remove('open')}
function refreshAll(){loadOverview();loadConfigs();toast('Refreshed')}

/* ── sign out ── */
async function doLogout(){
  await fetch('/api/logout',{method:'POST'});
  location.href='/login';
}

/* ── dashboard ── */
let _cfgCache=[];
async function loadOverview(){
  try{
    const r=await fetch('/api/stats'),d=await r.json();
    if(!r.ok)return;
    setText('st-total',d.total);
    setText('st-v2',d.v2ray);
    setText('st-active',d.active);
    setText('st-expired',d.expired);
    setText('st-full',d.full);
    setText('st-expiring',d.expiring);
    setText('st-online',d.online||0);
    document.getElementById('st-usage').textContent=fmtB(d.used_bytes)+' / '+fmtB(d.limit_bytes||0);
    storeChart('ov-donut',donutChart('donut-chart',d));
  }catch(e){}
  try{
    const r=await fetch('/api/configs'),d=await r.json();
    if(!r.ok)return;
    _cfgCache=d.configs||[];
    document.getElementById('cfg-badge').textContent=toFa(_cfgCache.length);
    const recent=_cfgCache.slice().sort((a,b)=>a.created_at<b.created_at?1:-1).slice(0,8);
    renderRecent(recent);
  }catch(e){}
  loadHistory('traffic-chart','ov-traffic',7,'day');
}
function renderRecent(list){
  const tb=document.querySelector('#recent-tbl tbody');
  if(!list.length){tb.innerHTML='<tr><td colspan="4"><div class="empty">No configs yet — create your first one<br><button class="btn btn-p" style="margin-top:14px" onclick="openCreate()"><svg data-lucide="plus"></svg> Create</button></div></td></tr>';return}
  tb.innerHTML=list.map(c=>'<tr><td style="font-weight:700">'+esc(c.name)+'</td><td>'+typeChip(c.type,c.protocol)+'</td><td>'+statusChip(c.status)+'</td><td>'+fmtB(c.used_bytes)+'</td></tr>').join('');
  if(window.lucide)lucide.createIcons();
}

/* ── configs ── */
let _sort={k:'created_at',d:-1};
let _shown=[];
let _sel=new Set();
async function loadConfigs(){
  const q=(document.getElementById('f-q').value||'').trim().toLowerCase();
  const st=document.getElementById('f-st').value;
  const ty=document.getElementById('f-ty').value;
  try{
    const r=await fetch('/api/configs'),d=await r.json();
    if(!r.ok)return;
    let list=d.configs||[];
    _cfgCache=list;
    document.getElementById('cfg-badge').textContent=toFa(list.length);
    if(q)list=list.filter(c=>(c.name||'').toLowerCase().includes(q)||(c.id||'').includes(q));
    if(st)list=list.filter(c=>c.status===st);
    if(ty)list=list.filter(c=>c.type===ty);
    const k=_sort.k,dd=_sort.d;
    list=list.slice().sort((a,b)=>{
      let x=a[k],y=b[k];
      if(k==='used_bytes'){x=x||0;y=y||0}
      else if(k==='expires_at'){x=x?new Date(x).getTime():0;y=y?new Date(y).getTime():0}
      else if(k==='volume_gb'){x=x||0;y=y||0}
      else if(k==='name'){x=(x||'');y=(y||'')}
      if(typeof x==='string')return dd*x.localeCompare(y,'en');
      return dd*((x>y)?1:(x<y?-1:0));
    });
    _shown=list;
    renderCfgTable(list);
  }catch(e){}
}
function renderCfgTable(list){
  const tb=document.querySelector('#cfg-tbl tbody');
  const empty=document.getElementById('cfg-empty');
  if(!list.length){tb.innerHTML='';empty.style.display='block';updateBulk();return}
  empty.style.display='none';
  tb.innerHTML=list.map(c=>{
    const ep=(c.front_host||c.host)?((c.front_host||c.host)+':'+(c.port||'')):c.id;
    const onl=c.online>0?'<span class="onl-chip on"><span class="pd"></span>Online</span>':'<span class="onl-chip zero">—</span>';
    const sel=_sel.has(c.id);
    return '<tr'+(sel?' class="sel"':'')+'>'
      +'<td><input type="checkbox" class="chk" '+(sel?'checked':'')+' onchange="toggleSel(\''+c.id+'\',this.checked)"></td>'
      +'<td style="font-weight:700">'+esc(c.name)
      +(c.notes?'<span class="note-chip" title="'+esc(c.notes)+'"><svg data-lucide="sticky-note"></svg></span>':'')
      +' <span style="color:var(--t3);font-size:10px;font-family:monospace;direction:ltr">'+esc(c.id)+'</span></td>'
      +'<td>'+typeChip(c.type,c.protocol)+'</td>'
      +'<td>'+onl+'</td>'
      +'<td style="color:var(--t2);font-family:monospace;font-size:11px;direction:ltr;text-align:left">'+esc(ep)+'</td>'
      +'<td>'+(c.volume_gb?toFa(Math.round(c.volume_gb))+' GB':'∞')+'</td>'
      +'<td>'+bar(c.status,c.used_bytes,c.limit_bytes)+'</td>'
      +'<td style="white-space:nowrap">'+faDate(c.expires_at)
      +(c.expires_at&&c.status!=='expired'&&daysLeft(c.expires_at)!==null&&daysLeft(c.expires_at)>0?'<div style="color:var(--t3);font-size:10px">'+toFa(daysLeft(c.expires_at))+'d left</div>':'')+'</td>'
      +'<td>'+statusChip(c.status)+'</td>'
      +'<td><div class="row-actions">'
      +'<button class="mini" title="Ping" onclick="pingCfg(\''+c.id+'\',this)"><svg data-lucide="activity"></svg></button>'
      +'<button class="mini" title="Details" onclick="openDetail(\''+c.id+'\')"><svg data-lucide="eye"></svg></button>'
      +'<button class="mini" title="Enable/Disable" onclick="cfgAction(\'toggle\',\''+c.id+'\')"><svg data-lucide="power"></svg></button>'
      +'<button class="mini danger" title="Delete" onclick="cfgAction(\'delete\',\''+c.id+'\')"><svg data-lucide="trash-2"></svg></button>'
      +'</div></td></tr>';
  }).join('');
  updateBulk();
  if(window.lucide)lucide.createIcons();
}
function sortBy(k){
  if(_sort.k===k)_sort.d=-_sort.d;else{_sort.k=k;_sort.d=-1}
  document.querySelectorAll('#cfg-tbl th.sort').forEach(h=>{
    h.classList.toggle('asc',h.dataset.k===_sort.k&&_sort.d===1);
    h.classList.toggle('desc',h.dataset.k===_sort.k&&_sort.d===-1);
  });
  renderCfgTable(_shown.slice().sort(_cmpCfg));
}
function _cmpCfg(a,b){
  const k=_sort.k,dd=_sort.d;let x=a[k],y=b[k];
  if(k==='used_bytes'){x=x||0;y=y||0}
  else if(k==='expires_at'){x=x?new Date(x).getTime():0;y=y?new Date(y).getTime():0}
  else if(k==='volume_gb'){x=x||0;y=y||0}
  else if(k==='name'){x=(x||'');y=(y||'')}
  if(typeof x==='string')return dd*x.localeCompare(y,'en');
  return dd*((x>y)?1:(x<y?-1:0));
}
function toggleSel(id,on){if(on)_sel.add(id);else _sel.delete(id);renderCfgTable(_shown)}
function toggleAll(box){
  if(box.checked)_shown.forEach(c=>_sel.add(c.id));else _sel.clear();
  renderCfgTable(_shown);
}
function clearSel(){_sel.clear();renderCfgTable(_shown)}
function updateBulk(){
  const b=document.getElementById('bulk-bar');
  if(b){
    b.classList.toggle('on',_sel.size>0);
    document.getElementById('bulk-count').textContent=toFa(_sel.size);
  }
  const sa=document.getElementById('sel-all');
  if(sa&&_shown.length)sa.checked=_shown.every(c=>_sel.has(c.id));
}
async function bulkDelete(){
  if(!_sel.size)return;
  if(!confirm(toFa(_sel.size)+' config(s) — delete?'))return;
  try{
    const r=await fetch('/api/configs/bulk',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({ids:[..._sel]})});
    const d=await r.json();
    if(!r.ok){toast(d.error||'Error','err');return}
    toast('Deleted: '+toFa(d.deleted||0));
    _sel.clear();
    loadConfigs();loadOverview();
  }catch(e){toast('Error','err')}
}

/* ── create ── */
async function openCreate(ty){
  document.getElementById('mk-name').value='';
  document.getElementById('mk-vol').value='100';
  document.getElementById('mk-days').value='30';
  document.getElementById('mk-maxc').value='0';
  document.getElementById('mk-uuid').value='';
  document.getElementById('mk-notes').value='';
  document.getElementById('mk-type').value=ty||'v2ray';
  document.getElementById('mk-proto').value='vless-ws';
  document.getElementById('mk-fp').value='chrome';
  document.getElementById('mk-alpn-preset').value='';
  document.getElementById('mk-alpn').value='';
  document.getElementById('mk-alpn').style.display='none';
  document.getElementById('mk-speed').value='0';
  document.getElementById('mk-speed-unit').value='MBIT';
  document.querySelectorAll('.proto-card').forEach(c=>c.classList.toggle('active',c.dataset.val==='vless-ws'));
  document.querySelectorAll('#speed-chips .chip-btn').forEach((c,i)=>c.classList.toggle('on',i===0));
  try{
    const r=await fetch('/api/servers'),d=await r.json();
    const srvs=d.servers||[];
    document.getElementById('mk-server').innerHTML='<option value="">— select server —</option>'
      +srvs.map(s=>'<option value="'+s.id+'">'+esc(s.name)+' ('+esc(s.host)+')</option>').join('');
  }catch(e){}
  onTypeChange();
  openModal('mk-mask');
}
function onTypeChange(){
  const ty=document.getElementById('mk-type').value;
  document.getElementById('mk-server-wrap').style.display=ty==='wg'?'block':'none';
  document.getElementById('mk-v2-note').style.display=ty==='v2ray'?'block':'none';
  document.getElementById('mk-uuid-wrap').style.display=ty==='v2ray'?'block':'none';
  document.getElementById('mk-proto-wrap').style.display=ty==='v2ray'?'block':'none';
  document.getElementById('mk-extra-wrap').style.display=ty==='v2ray'?'block':'none';
  if(ty!=='wg')document.getElementById('mk-free').textContent='';
}
function selectProto(val,el){
  document.getElementById('mk-proto').value=val;
  document.querySelectorAll('.proto-card').forEach(c=>c.classList.remove('active'));
  el.classList.add('active');
}
function onAlpnPresetChange(){
  const p=document.getElementById('mk-alpn-preset').value;
  const inp=document.getElementById('mk-alpn');
  if(p==='__custom__'){inp.style.display='block';inp.value='';inp.focus();}
  else{inp.style.display='none';inp.value=p;}
}
function setSpeedLimit(n,el){
  document.getElementById('mk-speed').value=n;
  document.getElementById('mk-speed-unit').value='MBIT';
  document.querySelectorAll('#speed-chips .chip-btn').forEach(c=>c.classList.remove('on'));
  el.classList.add('on');
}
async function onServerChange(){
  const el=document.getElementById('mk-free');
  const sid=document.getElementById('mk-server').value;
  if(!sid){el.textContent='';return}
  try{
    const r=await fetch('/api/servers/'+sid+'/free');
    const d=await r.json();
    el.textContent=r.ok?('Free addresses: '+toFa(d.free)+' ('+esc(d.subnet)+')'):(d.error||'');
  }catch(e){}
}
async function createConfig(){
  const ty=document.getElementById('mk-type').value;
  const sv=Number(document.getElementById('mk-speed').value)||0;
  const su=document.getElementById('mk-speed-unit').value;
  let speedLimitBytes=0;
  if(sv>0){
    if(su==='MBIT')speedLimitBytes=Math.round(sv*1024*1024/8);
    else if(su==='KB')speedLimitBytes=Math.round(sv*1024);
    else if(su==='MB')speedLimitBytes=Math.round(sv*1024*1024);
  }
  const body={type:ty,
    name:document.getElementById('mk-name').value.trim(),
    volume_gb:Number(document.getElementById('mk-vol').value)||0,
    duration_days:Number(document.getElementById('mk-days').value)||30,
    max_clients:Number(document.getElementById('mk-maxc').value)||0,
    notes:document.getElementById('mk-notes').value.trim(),
    server_id:document.getElementById('mk-server').value,
    protocol:document.getElementById('mk-proto').value||'vless-ws',
    fingerprint:document.getElementById('mk-fp').value||'chrome',
    alpn:document.getElementById('mk-alpn').value.trim(),
    speed_limit_bytes:speedLimitBytes};
  if(ty==='v2ray'){
    const u=document.getElementById('mk-uuid').value.trim();
    if(u){
      if(!/^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$/.test(u)){toast('Invalid UUID format','err');return}
      body.uuid=u;
    }
  }
  if(!body.name){toast('Enter a config name','err');return}
  if(ty==='wg'&&!body.server_id){toast('Select a WireGuard server','err');return}
  try{
    const r=await fetch('/api/configs',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
    const d=await r.json();
    if(!r.ok){toast(d.error||'Error','err');return}
    toast('Config created');
    closeModal('mk-mask');
    loadConfigs();loadOverview();
    openDetail(d.id);
  }catch(e){toast('Error','err')}
}

/* ── ping ── */
async function pingCfg(id,btn){
  if(!id)return;
  const old=btn.innerHTML;
  btn.disabled=true;
  btn.innerHTML='<svg data-lucide="loader" style="animation:spin 1s linear infinite"></svg>';
  if(window.lucide)lucide.createIcons();
  try{
    const r=await fetch('/api/configs/'+id+'/ping');
    const d=await r.json();
    if(r.ok&&d.ok){
      const lbl='Ping: '+toFa(d.ms)+'ms'+(d.proto?' ('+d.proto+')':'');
      btn.title=lbl;btn.style.color='#4ade80';toast(lbl);
    }else{
      btn.title='Error: '+(d.error||'—');btn.style.color='#f87171';
      toast('Error: '+(d.error||'—'),'err');
    }
  }catch(e){btn.title='Error';btn.style.color='#f87171';toast('Error','err')}
  btn.disabled=false;
  btn.innerHTML=old;
  if(window.lucide)lucide.createIcons();
}

/* ── detail ── */
let _cur=null;
let _dlLinks={};
function maskSecret(val){
  val=String(val||'');
  if(!val)return '';
  if(val.length<=12)return '••••••••••••';
  const head=Math.max(6,Math.round(val.length*0.2));
  return val.slice(0,head)+'••••••••••'+val.slice(-6);
}
async function openDetail(id){
  try{
    const r=await fetch('/api/configs/'+id),d=await r.json();
    if(!r.ok){toast(d.error||'Error','err');return}
    _cur=d;const c=d.config;
    document.getElementById('dl-name').textContent=c.name;
    document.getElementById('dl-sub').textContent='ID: '+c.id+' — created: '+fmtDate(c.created_at);
    document.getElementById('dl-addr').textContent=c.host?(c.host+':'+(c.port||'')):(c.address||c.uuid);
    document.getElementById('dl-vol').textContent=c.volume_gb?toFa(Math.round(c.volume_gb))+' GB':'Unlimited';
    document.getElementById('dl-used').textContent=fmtB(c.used_bytes);
    const dl=daysLeft(c.expires_at);
    document.getElementById('dl-exp').textContent=faDate(c.expires_at)+(dl!==null?(dl>=0?' — '+toFa(dl)+' days left':' — expired'):'');
    document.getElementById('dl-users').textContent=c.max_clients?toFa(c.max_clients)+' concurrent users':'Unlimited';
    document.getElementById('dl-status').innerHTML=statusChip(c.status);
    document.getElementById('dl-notes').textContent=c.notes||'—';
    document.getElementById('dl-proto').innerHTML=protoBadge(c.protocol||'vless-ws');
    document.getElementById('dl-fp').textContent=c.fingerprint||'chrome';
    document.getElementById('dl-alpn').textContent=c.alpn||'(protocol default)';
    const slb=Number(c.speed_limit_bytes)||0;
    if(slb<=0){document.getElementById('dl-speed').textContent='Unlimited'}
    else{const mbps=(slb*8/1024/1024).toFixed(1);document.getElementById('dl-speed').textContent=mbps+' Mbps'}
    const la=document.getElementById('dl-linkarea');
    if(c.type==='wg'){
      _dlLinks['dl-wg']=d.link;
      la.innerHTML='<label>WireGuard config (for WireGuard / wg-quick)</label>'
        +'<div class="mono" id="dl-wg" style="max-height:230px">'+esc(maskSecret(d.link))+'</div>'
        +'<div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">'
        +'<button class="btn btn-g" onclick="cpMono(\'dl-wg\',this)"><svg data-lucide="copy"></svg> Copy file</button></div>'
        +'<div style="margin-top:12px"><label>Client public key (add as a Peer on the WG server)</label>'
        +'<div class="copy-row"><input class="in" id="dl-wgpub" readonly dir="ltr" value="'+esc(c.public_key)+'"><button class="btn btn-g" onclick="cpField(\'dl-wgpub\',this)"><svg data-lucide="copy"></svg> Copy</button></div></div>';
    }else{
      _dlLinks['dl-subval']=location.origin+'/sub/'+c.uuid;
      _dlLinks['dl-vlessval']=d.link;
      la.innerHTML='<div class="sub" style="margin-bottom:8px">Links are hidden for security — copy them with the buttons.</div>'
        +'<div style="margin-bottom:10px"><label>Subscription link (v2rayN → Subscriptions)</label>'
        +'<div class="copy-row"><input class="in" id="dl-subval" readonly dir="ltr" value="'+esc(maskSecret(_dlLinks['dl-subval']))+'"><button class="btn btn-g" onclick="cpField(\'dl-subval\',this)"><svg data-lucide="copy"></svg> Copy</button></div></div>'
        +'<div style="margin-bottom:4px"><label>VLESS link (add directly)</label>'
        +'<div class="copy-row"><input class="in" id="dl-vlessval" readonly dir="ltr" value="'+esc(maskSecret(_dlLinks['dl-vlessval']))+'"><button class="btn btn-g" onclick="cpField(\'dl-vlessval\',this)"><svg data-lucide="copy"></svg> Copy</button></div></div>';
    }
    document.getElementById('dl-qr').innerHTML='<img src="/api/configs/'+c.id+'/qr" alt="QR">';
    const ja=document.getElementById('dl-jsonarea');
    if(c.type==='wg'){
      _dlLinks['dl-b64']=d.sub_b64;
      ja.innerHTML='<label>Full config content (masked)</label><div class="mono" id="dl-json">'+esc(maskSecret(d.link))+'</div>'
        +'<label style="margin-top:10px">Base64 sub (masked)</label>'
        +'<div class="copy-row"><input class="in" id="dl-b64" readonly dir="ltr" value="'+esc(maskSecret(d.sub_b64))+'"><button class="btn btn-g" onclick="cpField(\'dl-b64\',this)"><svg data-lucide="copy"></svg> Copy</button></div>';
    }else{
      _dlLinks['dl-json']=d.server_json;
      _dlLinks['dl-b64']=d.sub_b64;
      ja.innerHTML='<label>Server JSON (v2ray inbound, masked)</label>'
        +'<div class="mono" id="dl-json">'+esc(maskSecret(d.server_json))+'</div>'
        +'<div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-top:6px">'
        +'<button class="btn btn-g" onclick="cpMono(\'dl-json\',this)"><svg data-lucide="copy"></svg> Copy server JSON</button></div>'
        +'<label style="margin-top:10px">Base64 sub (masked)</label>'
        +'<div class="copy-row"><input class="in" id="dl-b64" readonly dir="ltr" value="'+esc(maskSecret(d.sub_b64))+'"><button class="btn btn-g" onclick="cpField(\'dl-b64\',this)"><svg data-lucide="copy"></svg> Copy</button></div>';
    }
    switchTab('get');
    openModal('dl-mask');
    if(window.lucide)lucide.createIcons();
  }catch(e){toast('Error','err')}
}
function switchTab(t){
  ['get','json'].forEach(k=>{
    document.getElementById('dl-tab-'+k).classList.toggle('on',k===t);
    document.getElementById('dl-pane-'+k).classList.toggle('on',k===t);
  });
}
function cpField(id,btn){
  const i=document.getElementById(id);
  i.select();i.setSelectionRange(0,99999);
  try{navigator.clipboard.writeText(_dlLinks[id]||i.value)}catch(e){}
  const o=btn.innerHTML;btn.innerHTML='Copied!';
  setTimeout(()=>{btn.innerHTML=o},1200);
}
function cpMono(id,btn){
  const el=document.getElementById(id);
  try{navigator.clipboard.writeText(_dlLinks[id]||el.textContent||el.value)}catch(e){}
  const o=btn.innerHTML;btn.innerHTML='Copied!';
  setTimeout(()=>{btn.innerHTML=o},1200);
}
async function cfgAction(act,id){
  const cid=id||(_cur&&_cur.config.id);
  if(!cid)return;
  if(act==='delete'&&!confirm('Delete this config?'))return;
  if(act==='delete'){
    try{
      const r=await fetch('/api/configs/'+cid,{method:'DELETE'});
      const d=await r.json();
      if(!r.ok){toast(d.error||'Error','err');return}
      closeModal('dl-mask');toast('Deleted');
      loadConfigs();loadOverview();
    }catch(e){toast('Error','err')}
    return;
  }
  const body={action:act};
  if(act==='extend'){
    const days=prompt('Extend by how many days?','30');
    if(!days)return;
    body.days=Number(days)||30;
  }
  if(act==='set_clients'){
    const n=prompt('Max concurrent users/devices? (0 = unlimited)',String((_cur&&_cur.config.max_clients)||0));
    if(n===null)return;
    body.max_clients=Number(n)||0;
  }
  if(act==='set_volume'){
    const v=prompt('New volume (GB)? (0 = unlimited)',String((_cur&&_cur.config.volume_gb)||0));
    if(v===null)return;
    body.volume_gb=Number(v)||0;
  }
  if(act==='set_notes'){
    const n=prompt('Config note:',(_cur&&_cur.config.notes)||'');
    if(n===null)return;
    body.notes=n;
  }
  if(act==='set_fingerprint'){
    const opts=['chrome','firefox','safari','ios','android','edge','360','qq','random','randomized'];
    const cur=(_cur&&_cur.config.fingerprint)||'chrome';
    const n=prompt('Fingerprint ('+opts.join('/')+'):  ',cur);
    if(n===null)return;
    body.fingerprint=n.trim()||'chrome';
  }
  if(act==='set_alpn'){
    const cur=(_cur&&_cur.config.alpn)||'';
    const n=prompt('ALPN (leave empty for protocol default):  ',cur);
    if(n===null)return;
    body.alpn=n.trim();
  }
  if(act==='set_speed_limit'){
    const cur=(_cur&&_cur.config.speed_limit_bytes)||0;
    const curMbps=cur>0?(cur*8/1024/1024).toFixed(1):'0';
    const n=prompt('Speed limit in Mbps (0 = unlimited):  ',curMbps);
    if(n===null)return;
    const mbps=Number(n)||0;
    body.speed_limit_bytes=Math.round(mbps*1024*1024/8);
  }
  try{
    const r=await fetch('/api/configs/'+cid+'/action',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
    const d=await r.json();
    if(!r.ok){toast(d.error||'Error','err');return}
    if(act==='delete'){closeModal('dl-mask');toast('Deleted')}
    else toast('Done');
    loadConfigs();loadOverview();
    if(_cur&&_cur.config.id===cid&&act!=='delete')openDetail(cid);
  }catch(e){toast('Error','err')}
}

/* ── servers ── */
async function loadServers(){
  try{
    const r=await fetch('/api/servers'),d=await r.json();
    if(!r.ok)return;
    const srvs=d.servers||[];
    document.getElementById('srv-badge').style.display=srvs.length?'inline-block':'none';
    document.getElementById('srv-badge').textContent=toFa(srvs.length);
    const tb=document.querySelector('#srv-tbl tbody');
    const empty=document.getElementById('srv-empty');
    if(!srvs.length){tb.innerHTML='';empty.style.display='block';return}
    empty.style.display='none';
    tb.innerHTML=srvs.map(s=>'<tr>'
      +'<td style="font-weight:700">'+esc(s.name)+'</td>'
      +'<td dir="ltr" style="text-align:left;font-family:monospace">'+esc(s.host)+':'+toFa(s.port)+'</td>'
      +'<td dir="ltr" style="text-align:left;font-family:monospace">'+esc(s.subnet||'—')+'</td>'
      +'<td dir="ltr" style="text-align:left;font-family:monospace;font-size:11px;color:var(--t2)" title="'+esc(s.public_key||'')+'">'+(s.public_key?esc(s.public_key.slice(0,18))+'…':'—')+'</td>'
      +'<td>'+faDate(s.created_at)+'</td>'
      +'<td><div class="row-actions"><button class="mini danger" title="Delete" onclick="delServer(\''+s.id+'\')"><svg data-lucide="trash-2"></svg></button></div></td>'
      +'</tr>').join('');
    if(window.lucide)lucide.createIcons();
  }catch(e){}
}
function openAddServer(){
  document.getElementById('sv-name').value='';
  document.getElementById('sv-host').value='';
  document.getElementById('sv-port').value='51820';
  document.getElementById('sv-subnet').value='10.0.0.0/24';
  document.getElementById('sv-pubkey').value='';
  openModal('sv-mask');
}
async function addServer(){
  const body={name:document.getElementById('sv-name').value.trim(),
    host:document.getElementById('sv-host').value.trim(),
    port:Number(document.getElementById('sv-port').value)||51820,
    subnet:document.getElementById('sv-subnet').value.trim(),
    public_key:document.getElementById('sv-pubkey').value.trim()};
  if(!body.name||!body.host){toast('Server name and address are required','err');return}
  try{
    const r=await fetch('/api/servers',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
    const d=await r.json();
    if(!r.ok){toast(d.error||'Error','err');return}
    toast('Server added');
    closeModal('sv-mask');
    loadServers();
  }catch(e){toast('Error','err')}
}
async function delServer(id){
  if(!confirm('Delete this server? Its WG configs will need a new server'))return;
  try{
    const r=await fetch('/api/servers/'+id,{method:'DELETE'});
    const d=await r.json();
    if(!r.ok){toast(d.error||'Error','err');return}
    toast('Deleted');
    loadServers();
  }catch(e){toast('Error','err')}
}

/* ── analytics ── */
let _range=7;
function setRange(n){
  _range=n;
  document.querySelectorAll('.range-btn').forEach(b=>b.classList.toggle('on',Number(b.dataset.r)===n));
  loadAnalytics();
}
async function loadAnalytics(){
  const gran=_range<=2?'hour':'day';
  const days=_range===24?1:_range;
  document.getElementById('an-sub').textContent='Download / Upload — '+(days===1?'24 hours':toFa(days)+' days');
  loadHistory('traffic-big','an-traffic',days,gran);
  try{
    const r=await fetch('/api/stats'),d=await r.json();
    if(r.ok)storeChart('an-donut',donutChart('donut-big',d));
  }catch(e){}
  try{
    const r=await fetch('/api/configs'),d=await r.json();
    if(!r.ok)return;
    const top=(d.configs||[]).slice().sort((a,b)=>(b.used_bytes||0)-(a.used_bytes||0)).slice(0,10);
    renderTop(top);
  }catch(e){}
  loadAgent();
}
function renderTop(list){
  const tb=document.querySelector('#top-tbl tbody');
  if(!list.length){tb.innerHTML='<tr><td colspan="6"><div class="empty">No data</div></td></tr>';return}
  tb.innerHTML=list.map((c,i)=>'<tr>'
    +'<td style="color:var(--gold);font-weight:800">'+toFa(i+1)+'</td>'
    +'<td style="font-weight:700">'+esc(c.name)+'</td>'
    +'<td>'+typeChip(c.type,c.protocol)+'</td>'
    +'<td>'+fmtB(c.used_bytes)+'</td>'
    +'<td>'+(c.volume_gb?toFa(Math.round(c.volume_gb))+' GB':'∞')+'</td>'
    +'<td>'+bar(c.status,c.used_bytes,c.limit_bytes)+'</td>'
    +'</tr>').join('');
  if(window.lucide)lucide.createIcons();
}
async function loadAgent(){
  try{
    const r=await fetch('/api/agent/token'),d=await r.json();
    if(r.ok&&d.token)document.getElementById('ag-token').textContent=d.token;
  }catch(e){}
}
async function regenAgent(){
  if(!confirm('Regenerate the agent token? WG usage reporting stops until you update wg-agent.sh'))return;
  try{
    const r=await fetch('/api/agent/token',{method:'POST'});
    const d=await r.json();
    if(!r.ok){toast(d.error||'Error','err');return}
    document.getElementById('ag-token').textContent=d.token||'';
    toast('New token generated');
  }catch(e){toast('Error','err')}
}

/* ── settings ── */
async function loadSettings(){
  try{
    const r=await fetch('/api/settings'),d=await r.json();
    if(!r.ok)return;
    if(d.default_password)toast('Password is still the default — change it','err');
    if(d.db_size)document.getElementById('sys-db').textContent=fmtB(d.db_size);
  }catch(e){}
  try{
    const r=await fetch('/api/stats'),d=await r.json();
    if(r.ok){
      document.getElementById('sys-total').textContent=toFa(d.total);
      document.getElementById('sys-servers').textContent=toFa(d.servers||0);
    }
  }catch(e){}
  document.getElementById('sys-time').textContent=new Date().toLocaleString('en-GB');
}
async function saveSettings(){
  const body={new_password:document.getElementById('st-pw').value};
  try{
    const r=await fetch('/api/settings',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});
    const d=await r.json();
    if(!r.ok){toast(d.error||'Error','err');return}
    toast('Saved');
    document.getElementById('st-pw').value='';
  }catch(e){toast('Error','err')}
}
async function resetAllUsage(){
  if(!confirm('Reset usage of all configs?'))return;
  try{
    const r=await fetch('/api/configs/reset-all',{method:'POST'});
    const d=await r.json();
    if(!r.ok){toast(d.error||'Error','err');return}
    toast('All usage reset');
    loadConfigs();loadOverview();loadAnalytics();
  }catch(e){toast('Error','err')}
}
async function deleteExpired(){
  const ex=_cfgCache.filter(c=>c.status==='expired'||c.status==='full'||c.status==='off').map(c=>c.id);
  if(!ex.length){toast('Nothing to delete');return}
  if(!confirm(toFa(ex.length)+' disabled config(s) — delete?'))return;
  try{
    const r=await fetch('/api/configs/bulk',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({ids:ex})});
    const d=await r.json();
    if(!r.ok){toast(d.error||'Error','err');return}
    toast('Deleted: '+toFa(d.deleted||0));
    loadConfigs();loadOverview();
  }catch(e){toast('Error','err')}
}

/* ── init ── */
function setClock(){
  const el=document.getElementById('clock');
  if(el)el.textContent=new Date().toLocaleDateString('en-GB',{weekday:'long',day:'numeric',month:'long',year:'numeric'});
}
document.addEventListener('DOMContentLoaded',()=>{
  document.querySelectorAll('#cfg-tbl th.sort').forEach(h=>h.addEventListener('click',()=>sortBy(h.dataset.k)));
  setClock();
  if(window.lucide)lucide.createIcons();
  loadOverview();
  const on=document.querySelector('.pg.on');
  if(on&&loaders[on.id.replace('pg-','')])loaders[on.id.replace('pg-','')]();
  setInterval(()=>{
    setClock();
    const pg=document.querySelector('.pg.on').id.replace('pg-','');
    if(pg==='overview')loadOverview();
    else if(pg==='configs')loadConfigs();
    else if(pg==='servers')loadServers();
    else if(pg==='analytics')loadAnalytics();
    else if(pg==='settings')loadSettings();
  },8000);
});
</script>
</body>
</html>"""
