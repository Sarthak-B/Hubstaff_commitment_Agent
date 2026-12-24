/* Commitment Dashboard. GENERATED from dashboard/source.html by scripts/build_dashboard.py: do not edit. */
(function () {
  if (window.__cadDashboard) return;
  window.__cadDashboard = true;
  var host = document.getElementById("cad-app");
  if (!host) {
    host = document.createElement("div"); host.id = "cad-app";
    var s = document.currentScript;
    if (s && s.parentNode) s.parentNode.insertBefore(host, s); else document.body.appendChild(host);
  }
  if (!document.getElementById("cad-font")) {
    var l = document.createElement("link"); l.id = "cad-font"; l.rel = "stylesheet"; l.href = "https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap";
    document.head.appendChild(l);
  }
  host.innerHTML = "<style>\n#cad-app{--app:#ffffff;--soft:#f1f1ee;--soft-2:#e6e6e2;--ink:#0e0e0e;--muted:#7b7b76;--line:#e8e8e4;--black:#0e0e0e;\n  --green:#5be35a;--green-d:#1f8a1d;--green-bg:#dcf9db;--yellow:#8a6a00;--yellow-bg:#fff3c4;--red:#c7372f;--red-bg:#fde3e1;--cream:#fbf8ee;\n  --ease:cubic-bezier(.2,.8,.2,1);\n  font:14px/1.45 \"Outfit\",-apple-system,BlinkMacSystemFont,\"Segoe UI\",Roboto,Helvetica,Arial,sans-serif;color:var(--ink);\n  background:var(--app);width:100%;margin:0;box-sizing:border-box;text-align:left;min-height:100vh;min-height:100dvh;overflow-x:clip}\n#cad-app *{box-sizing:border-box}\n#cad-app h1{font-size:clamp(26px,2.6vw,42px);line-height:1.08;font-weight:500;margin:0;letter-spacing:-.02em}\n#cad-app h2{font-size:16px;font-weight:500;margin:0}\n#cad-app .sub{font-size:12px;color:var(--muted);margin-top:2px}\n#cad-app .muted{color:var(--muted)}#cad-app .small{font-size:12px}\n#cad-app .row{display:flex;gap:10px;align-items:center;flex-wrap:wrap}\n#cad-app .spacer{flex:1}\n#cad-app .hide{display:none!important}\n#cad-app a{color:var(--ink);text-decoration:underline;text-decoration-color:#c9c9c4;text-underline-offset:3px}\n/* layout */\n#cad-app .shell{display:grid;grid-template-columns:76px minmax(0,1fr);min-height:100vh;min-height:100dvh}\n#cad-app .side{border-right:1px solid var(--line);position:sticky;top:0;height:100vh;height:100dvh;align-self:start;background:var(--app);z-index:10;display:flex;flex-direction:column;align-items:center;gap:8px;padding:18px 0}\n#cad-app .logo{width:34px;height:34px;margin-bottom:18px;animation:cadSpinSlow 18s linear infinite}\n#cad-app .nav{width:42px;height:42px;border-radius:50%;border:0;background:none;display:grid;place-items:center;color:#8d8d88;cursor:pointer;\n  transition:background .2s,color .2s,transform .15s var(--ease);position:relative;padding:0}\n#cad-app .nav:hover{background:var(--soft);color:var(--ink)}\n#cad-app .nav.on{background:var(--black);color:#fff}\n#cad-app .nav:active{transform:scale(.92)}\n#cad-app .nav svg{width:19px;height:19px}\n#cad-app .nav[data-tip]:hover::after{content:attr(data-tip);position:absolute;left:52px;top:50%;transform:translateY(-50%);background:var(--black);color:#fff;\n  font-size:12px;padding:5px 10px;border-radius:999px;white-space:nowrap;z-index:5;animation:cadFade .15s both}\n#cad-app .main{width:100%;max-width:1560px;margin:0 auto;padding:clamp(14px,2vw,30px) clamp(14px,2.6vw,40px) clamp(20px,3vw,44px);min-width:0}\n#cad-app .top{display:flex;align-items:center;gap:10px}\n#cad-app .search{display:flex;align-items:center;gap:8px;background:none;border-radius:999px;padding:0 12px;width:300px;max-width:100%;transition:background .2s}\n#cad-app .search:focus-within{background:var(--soft)}\n#cad-app .search input{border:0;background:transparent;padding:10px 0;box-shadow:none!important}\n#cad-app .ico{width:34px;height:34px;border-radius:50%;display:grid;place-items:center;background:var(--soft);flex:none}\n#cad-app .ico svg{width:16px;height:16px}\n#cad-app .head{display:flex;align-items:flex-end;gap:12px;flex-wrap:wrap;margin:clamp(14px,2.4vh,28px) 0 clamp(14px,2vh,22px)}\n/* cards */\n#cad-app .card{background:var(--soft);border-radius:22px;padding:18px;transition:transform .25s var(--ease),box-shadow .25s var(--ease)}\n#cad-app .card.white{background:#fff;border:1px solid var(--line)}\n#cad-app .card.cream{background:var(--cream)}\n#cad-app .grid{display:grid;gap:12px}\n#cad-app .g-stats{grid-template-columns:1.15fr 1fr 1fr 1fr}\n#cad-app .g-2{grid-template-columns:1fr 1.25fr}\n#cad-app .stat{position:relative;min-height:clamp(120px,15vh,160px);animation:cadUp .5s var(--ease) both;cursor:default}\n#cad-app .stat:nth-child(2){animation-delay:.06s}#cad-app .stat:nth-child(3){animation-delay:.12s}#cad-app .stat:nth-child(4){animation-delay:.18s}\n#cad-app .stat:hover{transform:translateY(-3px);box-shadow:0 12px 28px rgba(0,0,0,.08)}\n#cad-app .stat .lab{font-size:13px}\n#cad-app .stat b{display:block;font-size:clamp(32px,3vw,46px);font-weight:500;letter-spacing:-.02em;margin-top:12px;font-variant-numeric:tabular-nums;line-height:1}\n#cad-app .stat .foot{font-size:11px;margin-top:12px;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}\n#cad-app .stat .foot strong{color:var(--ink);font-weight:600}\n#cad-app .stat.dark{background:var(--black);color:#fff}\n#cad-app .stat.dark .foot{color:#a7a7a2}#cad-app .stat.dark .foot strong{color:#fff}\n#cad-app .arrow{position:absolute;top:14px;right:14px;width:30px;height:30px;border-radius:50%;border:0;background:#fff;display:grid;place-items:center;cursor:pointer;\n  transition:transform .2s var(--ease);padding:0;color:var(--ink)}\n#cad-app .stat:not(.dark) .arrow{background:#e1e1dc}\n#cad-app .arrow:hover{transform:rotate(45deg) scale(1.08)}\n#cad-app .arrow svg{width:13px;height:13px}\n#cad-app .chip{display:inline-flex;align-items:center;gap:6px;background:#fff;border-radius:999px;padding:6px 12px;font-size:12px;border:0}\n#cad-app .card-h{display:flex;align-items:flex-start;gap:10px;margin-bottom:14px}\n/* bar chart */\n#cad-app .bars{display:flex;align-items:flex-end;gap:10px;height:clamp(170px,24vh,300px);padding-top:34px}\n#cad-app .bar{flex:1;display:flex;flex-direction:column;align-items:center;gap:8px;height:100%;justify-content:flex-end;min-width:0;cursor:default}\n#cad-app .bar i{display:block;width:100%;max-width:58px;border-radius:14px;background:#dededa;position:relative;height:0;\n  transition:height .8s var(--ease),background .25s}\n#cad-app .bar.top i,#cad-app .bar:hover i{background:var(--green)}\n#cad-app .bar i span{position:absolute;top:-30px;left:50%;transform:translateX(-50%) translateY(4px);background:var(--black);color:#fff;font-size:11px;font-style:normal;\n  padding:3px 9px;border-radius:999px;white-space:nowrap;opacity:0;transition:opacity .2s,transform .2s var(--ease)}\n#cad-app .bar.top i span,#cad-app .bar:hover i span{opacity:1;transform:translateX(-50%)}\n#cad-app .bar:hover ~ .bar.top i span,#cad-app .bars:hover .bar.top:not(:hover) i span{opacity:0}\n#cad-app .bars:hover .bar.top:not(:hover) i{background:#dededa}\n#cad-app .bar em{font-style:normal;font-size:11px;color:var(--muted);max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}\n#cad-app .bar.top em{color:var(--green-d)}\n/* heatmap */\n#cad-app .heat{display:grid;gap:7px;align-items:center}\n#cad-app .heat .rl{font-size:12px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;padding-right:6px}\n#cad-app .heat .cl{font-size:11px;color:var(--muted);text-align:center}\n#cad-app .heat .cell{height:clamp(28px,4.2vh,46px);border-radius:11px;background:#dededa;transition:transform .2s var(--ease);animation:cadPop .45s var(--ease) both}\n#cad-app .heat .cell:hover{transform:scale(1.08)}\n#cad-app .heat .c1{background:#a8a8a3}#cad-app .heat .c2{background:var(--black)}#cad-app .heat .cw{background:var(--green)}\n#cad-app .legend{display:flex;gap:12px;flex-wrap:wrap;font-size:11px;color:var(--muted);margin-top:12px}\n#cad-app .legend i{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:5px;vertical-align:-1px}\n/* lists / tables */\n#cad-app table{width:100%;border-collapse:collapse;font-size:13px}\n#cad-app th,#cad-app td{padding:11px 10px;text-align:left;vertical-align:middle}\n#cad-app th{color:var(--muted);font-weight:500;font-size:12px;border-bottom:1px solid var(--line)}\n#cad-app tbody tr{animation:cadUp .35s var(--ease) both;transition:background .15s}\n#cad-app tbody tr+tr td{border-top:1px solid var(--line)}\n#cad-app tbody tr:hover{background:rgba(0,0,0,.025)}\n#cad-app tbody tr.out{animation:cadOut .25s var(--ease) forwards}\n#cad-app .empty td{text-align:center;padding:32px 10px;color:var(--muted)}\n#cad-app .scroll{overflow:auto;max-height:560px}\n#cad-app .pill{display:inline-flex;align-items:center;padding:3px 11px;border-radius:999px;font-size:12px;font-weight:500;background:#e8e8e4;color:#555}\n#cad-app .pill.success,#cad-app .pill.WORKING,#cad-app .pill.ok{background:var(--green-bg);color:var(--green-d)}\n#cad-app .pill.in_progress,#cad-app .pill.queued,#cad-app .pill.HALF,#cad-app .pill.warn{background:var(--yellow-bg);color:var(--yellow)}\n#cad-app .pill.in_progress::before,#cad-app .pill.queued::before{content:\"\";width:7px;height:7px;border-radius:50%;background:currentColor;margin-right:6px;animation:cadPulse 1.2s infinite}\n#cad-app .pill.failure,#cad-app .pill.cancelled,#cad-app .pill.LEAVE{background:var(--red-bg);color:var(--red)}\n#cad-app .pill.dark{background:var(--black);color:#fff}\n#cad-app .pill.intern{background:#ece6fd;color:#5a3a9c}\n#cad-app .up-item{display:flex;align-items:center;gap:12px;padding:10px 0;animation:cadUp .35s var(--ease) both}\n#cad-app .up-item+.up-item{border-top:1px solid #efe9d6}\n#cad-app .date-badge{width:46px;height:46px;border-radius:14px;background:#fff;display:grid;place-items:center;text-align:center;line-height:1;flex:none}\n#cad-app .date-badge b{font-size:16px;font-weight:600;display:block}#cad-app .date-badge small{font-size:10px;color:var(--muted)}\n/* forms */\n#cad-app input,#cad-app select{font:inherit;border:1px solid transparent;border-radius:14px;padding:11px 14px;background:var(--soft);color:var(--ink);width:100%;\n  transition:border-color .2s,box-shadow .2s,background .2s;outline:none}\n#cad-app .card input,#cad-app .card select{background:#fff}\n#cad-app select{appearance:none;-webkit-appearance:none;padding-right:36px;cursor:pointer;\n  background-image:url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='8' viewBox='0 0 12 8'%3E%3Cpath d='M1 1l5 5 5-5' fill='none' stroke='%230e0e0e' stroke-width='1.6' stroke-linecap='round'/%3E%3C/svg%3E\");\n  background-repeat:no-repeat;background-position:right 14px center}\n#cad-app select:disabled{opacity:.55;cursor:not-allowed}\n#cad-app input:focus,#cad-app select:focus{border-color:var(--black);box-shadow:0 0 0 4px rgba(91,227,90,.35)}\n#cad-app .bad{border-color:var(--red)!important;box-shadow:0 0 0 4px rgba(199,55,47,.14)!important;animation:cadShake .35s}\n#cad-app label{display:block;font-size:12px;color:var(--muted);margin-bottom:6px}\n#cad-app label .req{color:var(--red)}\n#cad-app .form{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));align-items:end}\n#cad-app .reveal{animation:cadUp .3s var(--ease) both}\n#cad-app .check{display:flex;gap:8px;align-items:center;font-size:13px;color:var(--ink);margin:0;cursor:pointer}\n#cad-app .check input{width:16px;height:16px;accent-color:var(--black);padding:0}\n#cad-app .note{background:#fff;border-radius:14px;padding:11px 14px;font-size:12px;color:#4a4a46;margin-top:14px;display:flex;gap:8px;align-items:flex-start}\n#cad-app .note::before{content:\"i\";flex:none;width:17px;height:17px;border-radius:50%;background:var(--black);color:#fff;font-size:11px;display:grid;place-items:center;font-weight:600}\n/* buttons */\n#cad-app button{font:inherit;cursor:pointer;position:relative}\n#cad-app .btn{border:1px solid var(--line);background:#fff;color:var(--ink);border-radius:999px;padding:10px 18px;display:inline-flex;align-items:center;justify-content:center;gap:8px;\n  transition:background .2s,border-color .2s,color .2s,transform .12s var(--ease),box-shadow .2s}\n#cad-app .btn:hover{border-color:#cfcfca}\n#cad-app .btn:active{transform:scale(.97)}\n#cad-app .btn.primary{background:var(--black);border-color:var(--black);color:#fff}\n#cad-app .btn.primary:hover{box-shadow:0 8px 20px rgba(0,0,0,.22)}\n#cad-app .btn.green{background:var(--green);border-color:var(--green);color:#0e0e0e}\n#cad-app .btn svg{width:14px;height:14px}\n#cad-app .link{border:0;background:none;color:var(--ink);padding:5px 9px;border-radius:999px;transition:background .15s}\n#cad-app .link:hover{background:var(--soft-2)}\n#cad-app .link.danger{color:var(--red)}#cad-app .link.danger:hover{background:var(--red-bg)}\n#cad-app button:disabled{opacity:.6;cursor:wait;transform:none}\n#cad-app button.loading{color:transparent!important}\n#cad-app button.loading::after{content:\"\";position:absolute;left:50%;top:50%;width:16px;height:16px;margin:-8px 0 0 -8px;border-radius:50%;\n  border:2px solid rgba(255,255,255,.4);border-top-color:#fff;animation:cadSpin .7s linear infinite}\n#cad-app .link.loading::after,#cad-app .btn:not(.primary).loading::after{border-color:rgba(0,0,0,.15);border-top-color:var(--ink)}\n/* segmented control */\n#cad-app .seg{display:inline-flex;background:#fff;border-radius:999px;padding:4px;position:relative;gap:2px}\n#cad-app .seg button{border:0;background:none;border-radius:999px;padding:8px 16px;color:var(--muted);z-index:1;transition:color .25s;display:inline-flex;gap:7px;align-items:center}\n#cad-app .seg button svg{width:14px;height:14px}\n#cad-app .seg button.on{color:#fff}\n#cad-app .seg .knob{position:absolute;top:4px;bottom:4px;border-radius:999px;background:var(--black);transition:left .3s var(--ease),width .3s var(--ease)}\n/* import */\n#cad-app .drop{border:2px dashed #cfcfca;border-radius:18px;background:#fff;padding:26px;text-align:center;cursor:pointer;transition:border-color .2s,background .2s,transform .2s var(--ease)}\n#cad-app .drop:hover,#cad-app .drop.over{border-color:var(--black);background:#fafaf7}\n#cad-app .drop.over{transform:scale(1.01)}\n#cad-app .drop img{max-height:180px;max-width:100%;border-radius:12px;display:block;margin:0 auto 10px;animation:cadPop .35s var(--ease) both}\n#cad-app .progress{background:#fff;border-radius:16px;padding:16px;margin-top:14px;animation:cadUp .3s var(--ease) both}\n#cad-app .pbar{height:8px;border-radius:999px;background:var(--soft-2);overflow:hidden;margin-top:10px}\n#cad-app .pbar i{display:block;height:100%;width:0;background:linear-gradient(90deg,var(--green),#a5f5a4,var(--green));background-size:200% 100%;\n  border-radius:999px;transition:width .6s var(--ease);animation:cadShimmer 1.4s linear infinite}\n#cad-app .steps{display:flex;gap:18px;flex-wrap:wrap;font-size:12px;color:var(--muted);margin-top:10px}\n#cad-app .steps span.on{color:var(--ink);font-weight:500}#cad-app .steps span.done{color:var(--green-d)}\n#cad-app .review{margin-top:14px;animation:cadUp .35s var(--ease) both}\n#cad-app .msgs{display:grid;gap:6px;margin:10px 0}\n#cad-app .msgs div{background:var(--yellow-bg);color:#5c4700;border-radius:12px;padding:8px 12px;font-size:12px}\n#cad-app .msgs div.info{background:#fff;color:#4a4a46}\n/* misc */\n#cad-app .toast{position:fixed;right:22px;bottom:22px;max-width:380px;background:var(--black);color:#fff;padding:12px 18px;border-radius:16px;\n  box-shadow:0 12px 30px rgba(0,0,0,.25);z-index:99999;opacity:0;transform:translateY(16px) scale(.98);pointer-events:none;\n  transition:opacity .25s var(--ease),transform .3s var(--ease);font-size:13px}\n#cad-app .toast.show{opacity:1;transform:none}\n#cad-app .toast.err{background:var(--red)}\n#cad-app .lockwrap{display:grid;place-items:center;min-height:100vh;min-height:100dvh;padding:30px;background:radial-gradient(circle at 30% 20%,#ecfbe9,transparent 45%),#fff}\n#cad-app .lock{width:100%;max-width:440px;animation:cadUp .5s var(--ease) both}\n#cad-app .lock .card{background:var(--soft)}\n#cad-app section[data-page]{animation:cadUp .35s var(--ease) both}\n#cad-app section[data-page].in-r{animation:cadInR .38s var(--ease) both}\n#cad-app section[data-page].in-l{animation:cadInL .38s var(--ease) both}\n#cad-app .mini-nav{display:none}\n#cad-app .ptr{position:fixed;left:50%;top:10px;width:40px;height:40px;margin-left:-20px;border-radius:50%;background:#fff;box-shadow:0 6px 18px rgba(0,0,0,.15);\n  display:grid;place-items:center;z-index:9999;opacity:0;transform:translateY(-60px);pointer-events:none}\n#cad-app .ptr svg{width:18px;height:18px}\n#cad-app .ptr.spin svg{animation:cadSpin .7s linear infinite}\n#cad-app .swipe-hint{position:fixed;top:50%;width:44px;height:44px;margin-top:-22px;border-radius:50%;background:var(--black);color:#fff;display:grid;place-items:center;\n  z-index:9999;opacity:0;pointer-events:none;transition:opacity .15s}\n#cad-app .swipe-hint svg{width:18px;height:18px}\n#cad-app .modal{position:fixed;inset:0;background:rgba(14,14,14,.45);z-index:99998;display:grid;place-items:center;padding:20px;animation:cadFade .2s both;\n  -webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px)}\n#cad-app .modal .sheet{background:#fff;border-radius:24px;padding:22px;width:100%;max-width:560px;max-height:85vh;overflow:auto;animation:cadPop .3s var(--ease) both}\n#cad-app .keys{display:grid;grid-template-columns:auto 1fr;gap:9px 16px;align-items:center;font-size:13px;margin-top:12px}\n#cad-app kbd{font:500 12px/1 \"Outfit\",monospace;background:var(--soft);border:1px solid var(--line);border-bottom-width:2px;border-radius:7px;padding:4px 8px;margin-right:3px;display:inline-block;min-width:22px;text-align:center}\n#cad-app .ico.btnico{border:0;cursor:pointer;transition:background .2s,transform .15s var(--ease);padding:0;color:var(--ink)}\n#cad-app .ico.btnico:hover{background:var(--soft-2)}#cad-app .ico.btnico:active{transform:scale(.92)}\n#cad-app .ico.btnico.loading svg{animation:cadSpin .7s linear infinite}\n#cad-app .shell{animation:cadFade .4s var(--ease) both}\n#cad-app .lockerr{background:var(--red-bg);color:var(--red);border-radius:12px;padding:10px 12px;font-size:12.5px;margin-top:12px;animation:cadUp .25s var(--ease) both}\n#cad-app .banner{display:flex;align-items:center;gap:12px;background:var(--black);color:#fff;border-radius:18px;padding:14px 18px;margin-bottom:12px;animation:cadUp .4s var(--ease) both}\n#cad-app .banner .btn{background:var(--green);border-color:var(--green);color:#0e0e0e}\n#cad-app .diag{display:grid;gap:8px;margin-top:12px}\n#cad-app .diag div{display:flex;gap:10px;align-items:center;background:#fff;border-radius:12px;padding:10px 12px;font-size:13px;animation:cadUp .3s var(--ease) both}\n#cad-app .diag b{width:20px;height:20px;border-radius:50%;display:grid;place-items:center;font-size:12px;color:#fff;flex:none}\n#cad-app .diag .y b{background:var(--green-d)}#cad-app .diag .n b{background:var(--red)}#cad-app .diag .w b{background:#b08900}\n#cad-app .g-set{grid-template-columns:repeat(auto-fit,minmax(320px,1fr))}\n@keyframes cadUp{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}\n@keyframes cadFade{from{opacity:0}to{opacity:1}}\n@keyframes cadInR{from{opacity:0;transform:translateX(36px)}to{opacity:1;transform:none}}\n@keyframes cadInL{from{opacity:0;transform:translateX(-36px)}to{opacity:1;transform:none}}\n@keyframes cadPop{from{opacity:0;transform:scale(.85)}to{opacity:1;transform:none}}\n@keyframes cadOut{to{opacity:0;transform:translateX(16px)}}\n@keyframes cadSpin{to{transform:rotate(360deg)}}\n@keyframes cadSpinSlow{to{transform:rotate(360deg)}}\n@keyframes cadPulse{0%,100%{opacity:1}50%{opacity:.3}}\n@keyframes cadShimmer{to{background-position:-200% 0}}\n@keyframes cadShake{0%,100%{transform:none}20%,60%{transform:translateX(-4px)}40%,80%{transform:translateX(4px)}}\n@media (max-width:1180px){#cad-app .g-stats{grid-template-columns:1fr 1fr}}\n@media (max-width:980px){#cad-app .g-2{grid-template-columns:1fr}}\n@media (max-width:720px){#cad-app .shell{grid-template-columns:1fr}\n  #cad-app .side{position:fixed;top:auto;bottom:0;left:0;right:0;height:auto;flex-direction:row;border-right:0;border-top:1px solid var(--line);\n    padding:7px 8px calc(7px + env(safe-area-inset-bottom));justify-content:space-around;gap:2px;z-index:999;\n    background:rgba(255,255,255,.94);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px)}\n  #cad-app .side .logo,#cad-app .side .spacer,#cad-app #cad-help-btn{display:none}#cad-app .nav[data-tip]:hover::after{display:none}\n  #cad-app .nav{width:46px;height:46px}\n  #cad-app .main{padding-bottom:calc(86px + env(safe-area-inset-bottom))}\n  #cad-app .toast{left:16px;right:16px;bottom:calc(78px + env(safe-area-inset-bottom));max-width:none}\n  #cad-app .mini-nav{display:flex;align-items:center;gap:6px;justify-content:center;margin-top:-6px;margin-bottom:8px}\n  #cad-app .mini-nav i{width:6px;height:6px;border-radius:999px;background:#d3d3ce;transition:width .3s var(--ease),background .3s}\n  #cad-app .mini-nav i.on{width:20px;background:var(--black)}\n  #cad-app .search{width:auto;flex:1}#cad-app .head .btn{flex:1}#cad-app .seg{width:100%}#cad-app .seg button{flex:1;justify-content:center;padding:8px 6px}\n  #cad-app .card-h{flex-wrap:wrap}}\n@media (max-width:560px){#cad-app #cad-today{display:none}#cad-app .card{border-radius:18px;padding:15px}\n  #cad-app .head h1{width:100%}#cad-app .head .spacer{display:none}#cad-app .head .btn{white-space:nowrap}\n  #cad-app .g-stats{grid-template-columns:1fr 1fr;gap:10px}#cad-app .stat{min-height:118px}#cad-app .stat b{font-size:30px;margin-top:10px}\n  #cad-app .stat .lab{font-size:12px;padding-right:30px;display:block}#cad-app .arrow{top:11px;right:11px;width:26px;height:26px}\n  #cad-app #cad-s-run{font-size:17px!important}#cad-app .stat .foot{white-space:normal;display:-webkit-box;-webkit-line-clamp:2;line-clamp:2;-webkit-box-orient:vertical}}\n@media (max-width:340px){#cad-app .g-stats{grid-template-columns:1fr}}\n@media (prefers-reduced-motion:reduce){#cad-app *,#cad-app *::before,#cad-app *::after{animation:none!important;transition:none!important}}\n</style>\n\n<!-- ============ Unlock ============ -->\n<div id=\"cad-lock\" class=\"lockwrap\">\n  <div class=\"lock\">\n    <div class=\"row\" style=\"margin-bottom:18px\">\n      <svg class=\"logo\" viewBox=\"0 0 40 40\" style=\"margin:0\"><g stroke=\"#0e0e0e\" stroke-width=\"3.4\" stroke-linecap=\"round\"><path d=\"M20 3v8M20 29v8M3 20h8M29 20h8M8 8l5.6 5.6M26.4 26.4L32 32M8 32l5.6-5.6M26.4 13.6L32 8\"/></g></svg>\n      <div><h2 style=\"font-size:20px\">Commitment Dashboard</h2><div class=\"sub\">Hubstaff &amp; reporting analysis</div></div>\n    </div>\n    <div class=\"card\">\n      <div id=\"cad-pw-form\" class=\"hide\" style=\"display:grid;gap:14px\">\n        <div><label>Dashboard password</label><input id=\"cad-pw\" type=\"password\" autocomplete=\"current-password\" placeholder=\"Enter the dashboard password\"></div>\n        <label class=\"check\"><input id=\"cad-pw-remember\" type=\"checkbox\" checked> Remember on this device</label>\n        <button id=\"cad-pw-go\" class=\"btn primary\" style=\"width:100%;padding:13px\">Unlock dashboard</button>\n        <button id=\"cad-use-token\" class=\"link small\" style=\"justify-self:center\">Use a GitHub token instead</button>\n      </div>\n      <div id=\"cad-token-form\" style=\"display:grid;gap:14px\">\n        <div><label>GitHub repository</label><input id=\"cad-repo\" value=\"Sarthak-B/Hubstaff_commitment_Agent\"></div>\n        <div><label>GitHub token (fine-grained, this repo only: Actions, Variables and Contents: read &amp; write)</label>\n          <input id=\"cad-token\" type=\"password\" autocomplete=\"off\" placeholder=\"github_pat_...\"></div>\n        <label class=\"check\"><input id=\"cad-remember\" type=\"checkbox\" checked> Remember on this browser</label>\n        <button id=\"cad-unlock\" class=\"btn primary\" style=\"width:100%;padding:13px\">Unlock dashboard</button>\n        <button id=\"cad-use-pw\" class=\"link small hide\" style=\"justify-self:center\">Use the dashboard password</button>\n      </div>\n      <div id=\"cad-lock-err\" class=\"lockerr hide\"></div>\n      <div class=\"note\" id=\"cad-lock-note\">Your token stays in this browser. After unlocking, set a dashboard password in Settings to open this on any device with just the password.</div>\n    </div>\n  </div>\n</div>\n\n<!-- ============ App ============ -->\n<div id=\"cad-main\" class=\"shell hide\">\n  <aside class=\"side\">\n    <svg class=\"logo\" viewBox=\"0 0 40 40\"><g stroke=\"#0e0e0e\" stroke-width=\"3.4\" stroke-linecap=\"round\"><path d=\"M20 3v8M20 29v8M3 20h8M29 20h8M8 8l5.6 5.6M26.4 26.4L32 32M8 32l5.6-5.6M26.4 13.6L32 8\"/></g></svg>\n    <button class=\"nav on\" data-page=\"overview\" data-tip=\"Overview\"><svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\"><rect x=\"3\" y=\"3\" width=\"7\" height=\"7\" rx=\"2\"/><rect x=\"14\" y=\"3\" width=\"7\" height=\"7\" rx=\"2\"/><rect x=\"3\" y=\"14\" width=\"7\" height=\"7\" rx=\"2\"/><rect x=\"14\" y=\"14\" width=\"7\" height=\"7\" rx=\"2\"/></svg></button>\n    <button class=\"nav\" data-page=\"emp\" data-tip=\"Employees\"><svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\" stroke-linecap=\"round\"><circle cx=\"9\" cy=\"8\" r=\"3.5\"/><path d=\"M2.5 20c.8-3.6 3.4-5.5 6.5-5.5s5.7 1.9 6.5 5.5\"/><circle cx=\"17.5\" cy=\"9\" r=\"2.5\"/><path d=\"M17 14.3c2.4.2 4 1.8 4.6 4.7\"/></svg></button>\n    <button class=\"nav\" data-page=\"roster\" data-tip=\"Roster &amp; leave\"><svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\" stroke-linecap=\"round\"><rect x=\"3\" y=\"5\" width=\"18\" height=\"16\" rx=\"3\"/><path d=\"M3 10h18M8 3v4M16 3v4\"/><path d=\"M8 14.5h3M8 17.5h6\"/></svg></button>\n    <button class=\"nav\" data-page=\"run\" data-tip=\"Runs\"><svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\" stroke-linejoin=\"round\"><path d=\"M7 4.5v15l12-7.5z\"/></svg></button>\n    <button class=\"nav\" data-page=\"settings\" data-tip=\"Settings\"><svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\" stroke-linecap=\"round\"><circle cx=\"12\" cy=\"12\" r=\"3\"/><path d=\"M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z\"/></svg></button>\n    <span class=\"spacer\"></span>\n    <button class=\"nav\" id=\"cad-help-btn\" data-tip=\"Shortcuts &amp; gestures (?)\"><svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\" stroke-linecap=\"round\"><rect x=\"2.5\" y=\"6\" width=\"19\" height=\"12\" rx=\"2.5\"/><path d=\"M6 10h.01M10 10h.01M14 10h.01M18 10h.01M7 14h10\"/></svg></button>\n    <button class=\"nav\" id=\"cad-lock-btn\" data-tip=\"Lock\"><svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\" stroke-linecap=\"round\"><rect x=\"4.5\" y=\"10.5\" width=\"15\" height=\"10\" rx=\"2.5\"/><path d=\"M8 10.5V7.5a4 4 0 0 1 8 0v3\"/></svg></button>\n  </aside>\n\n  <div class=\"main\">\n    <div class=\"top\">\n      <label class=\"search\" style=\"margin:0\"><svg viewBox=\"0 0 24 24\" width=\"17\" height=\"17\" fill=\"none\" stroke=\"#7b7b76\" stroke-width=\"2\" stroke-linecap=\"round\"><circle cx=\"11\" cy=\"11\" r=\"7\"/><path d=\"M20 20l-3.5-3.5\"/></svg>\n        <input id=\"cad-search\" placeholder=\"Search employees...\"></label>\n      <span class=\"spacer\"></span>\n      <button class=\"ico btnico\" id=\"cad-refresh\" title=\"Refresh data (Shift+R)\"><svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\"><path d=\"M20 11a8 8 0 1 0-2.3 5.7M20 4v7h-7\"/></svg></button>\n      <span class=\"ico\" title=\"Today\"><svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\"><rect x=\"3\" y=\"5\" width=\"18\" height=\"16\" rx=\"3\"/><path d=\"M3 10h18M8 3v4M16 3v4\"/></svg></span>\n      <span id=\"cad-today\" class=\"small\" style=\"white-space:nowrap\"></span>\n    </div>\n\n    <div class=\"mini-nav\" id=\"cad-dots\"><i></i><i></i><i></i><i></i><i></i></div>\n    <div class=\"head\">\n      <h1 id=\"cad-title\">Team Commitment<br>Analysis</h1>\n      <span class=\"spacer\"></span>\n      <button class=\"btn\" id=\"cad-goto-roster\"><svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\"><path d=\"M12 5v14M5 12h14\"/></svg>Add leave</button>\n      <button class=\"btn primary\" id=\"cad-goto-run\">Run now <svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\"><path d=\"M7 17L17 7M9 7h8v8\"/></svg></button>\n    </div>\n\n    <!-- ===== Overview ===== -->\n    <section data-page=\"overview\">\n      <div class=\"banner hide\" id=\"cad-acc-banner\"><div style=\"flex:1\"><b style=\"font-weight:500\">Open this on any device with just a password</b>\n        <div class=\"small\" style=\"color:#bdbdb8\">Set a dashboard password once in Settings. No token needed on other devices.</div></div>\n        <button class=\"btn\" data-go=\"settings\">Set it up</button></div>\n      <div class=\"grid g-stats\">\n        <div class=\"card stat dark\"><span class=\"lab\">Active employees</span>\n          <button class=\"arrow\" data-go=\"emp\" title=\"Open employees\"><svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.4\" stroke-linecap=\"round\"><path d=\"M7 17L17 7M9 7h8v8\"/></svg></button>\n          <b id=\"cad-s-emp\">0</b><div class=\"foot\" id=\"cad-s-emp-h\">&nbsp;</div></div>\n        <div class=\"card stat\"><span class=\"lab\">Off / leave today</span>\n          <button class=\"arrow\" data-go=\"roster\" title=\"Open roster\"><svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.4\" stroke-linecap=\"round\"><path d=\"M7 17L17 7M9 7h8v8\"/></svg></button>\n          <b id=\"cad-s-off\">0</b><div class=\"foot\" id=\"cad-s-off-h\">&nbsp;</div></div>\n        <div class=\"card stat\"><span class=\"lab\">Departments</span>\n          <b id=\"cad-s-dept\">0</b><div class=\"foot\" id=\"cad-s-dept-h\">&nbsp;</div></div>\n        <div class=\"card stat\"><span class=\"lab\">Last daily run</span>\n          <button class=\"arrow\" data-go=\"run\" title=\"Open runs\"><svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.4\" stroke-linecap=\"round\"><path d=\"M7 17L17 7M9 7h8v8\"/></svg></button>\n          <b id=\"cad-s-run\" style=\"font-size:22px;margin-top:18px\">-</b><div class=\"foot\" id=\"cad-s-run-h\">Runs daily at 12:00 PM</div></div>\n      </div>\n      <div class=\"grid g-2\" style=\"margin-top:12px\">\n        <div class=\"card\"><div class=\"card-h\"><div><h2>Team by department</h2><div class=\"sub\">Active employees per department</div></div></div>\n          <div id=\"cad-bars\" class=\"bars\"></div></div>\n        <div class=\"card\"><div class=\"card-h\"><div><h2>Roster this week</h2><div class=\"sub\">Who is off over the next 7 days</div></div><span class=\"spacer\"></span>\n          <button class=\"chip\" data-go=\"roster\">Manage</button></div>\n          <div id=\"cad-heat\" class=\"heat\"></div>\n          <div class=\"legend\"><span><i style=\"background:#dededa\"></i>Everyone working</span><span><i style=\"background:#a8a8a3\"></i>Some off</span>\n            <span><i style=\"background:#0e0e0e\"></i>All off</span><span><i style=\"background:#5be35a\"></i>Custom hours</span></div></div>\n      </div>\n      <div class=\"card cream\" style=\"margin-top:12px\"><div class=\"card-h\"><div><h2>Upcoming roster</h2><div class=\"sub\" id=\"cad-up-count\">Nothing planned</div></div><span class=\"spacer\"></span>\n        <button class=\"chip\" data-go=\"roster\">View all</button></div>\n        <div id=\"cad-upcoming\"></div></div>\n    </section>\n\n    <!-- ===== Employees ===== -->\n    <section data-page=\"emp\" class=\"hide\">\n      <div class=\"card\">\n        <div class=\"card-h\"><div><h2 id=\"cad-e-title\">Add employee</h2><div class=\"sub\">Fields marked <span style=\"color:var(--red)\">*</span> are required</div></div></div>\n        <div class=\"form\">\n          <div><label>Name <span class=\"req\">*</span></label><input id=\"cad-e-name\" placeholder=\"e.g. Riya Sharma\"></div>\n          <div><label>Department <span class=\"req\">*</span></label><select id=\"cad-e-dept\"></select></div>\n          <div id=\"cad-e-newdept-wrap\" class=\"hide\"><label>New department name <span class=\"req\">*</span></label><input id=\"cad-e-newdept\" placeholder=\"e.g. Content\"></div>\n          <div><label>Type <span class=\"req\">*</span></label>\n            <select id=\"cad-e-type\"><option value=\"\">Select type...</option><option>Full-time</option><option>Intern</option></select></div>\n          <div><label>Name in Hubstaff (if different)</label><input id=\"cad-e-hub\" placeholder=\"same as Name\"></div>\n          <div><label>Commitment sheet link <span class=\"req\">*</span></label><input id=\"cad-e-commit\" placeholder=\"https://docs.google.com/spreadsheets/d/...\"></div>\n          <div><label>Commitment sheet tab (optional)</label><input id=\"cad-e-tab\" placeholder=\"first tab\"></div>\n          <div><label>Reporting sheet link <span class=\"req\">*</span></label><input id=\"cad-e-report\" placeholder=\"https://docs.google.com/spreadsheets/d/...\"></div>\n          <div><label class=\"check\" style=\"margin-bottom:13px\"><input id=\"cad-e-active\" type=\"checkbox\" checked> Active (checked daily)</label></div>\n          <div class=\"row\"><button id=\"cad-e-save\" class=\"btn primary\" style=\"flex:1\">Add employee</button>\n            <button id=\"cad-e-cancel\" class=\"btn hide\">Cancel</button></div>\n        </div>\n        <div class=\"note\">Share both sheets with the Google service account email: the commitment sheet as Editor, the reporting sheet as Viewer.</div>\n      </div>\n      <div class=\"card white\" style=\"margin-top:12px\">\n        <div class=\"row\"><div><h2>Employees</h2><div class=\"sub\" id=\"cad-e-count\"></div></div><span class=\"spacer\"></span>\n          <select id=\"cad-e-filter\" style=\"max-width:200px;background:var(--soft)\"></select>\n          <input id=\"cad-e-q\" placeholder=\"Search...\" style=\"max-width:220px;background:var(--soft)\"></div>\n        <div class=\"scroll\" style=\"margin-top:12px\"><table>\n          <thead><tr><th>Name</th><th>Department</th><th>Type</th><th>Hubstaff name</th><th>Sheets</th><th>Active</th><th></th></tr></thead>\n          <tbody id=\"cad-e-list\"></tbody></table></div>\n      </div>\n    </section>\n\n    <!-- ===== Roster ===== -->\n    <section data-page=\"roster\" class=\"hide\">\n      <div class=\"card\">\n        <div class=\"card-h\"><div><h2>Add roster / leave</h2><div class=\"sub\">Before 12:00 PM so that day's run uses it</div></div><span class=\"spacer\"></span>\n          <div class=\"seg\" id=\"cad-seg\">\n            <button class=\"on\" data-mode=\"manual\"><svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\"><path d=\"M4 20h4L19 9l-4-4L4 16z\"/></svg>Manual</button>\n            <button data-mode=\"sheet\"><svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\"><rect x=\"4\" y=\"3\" width=\"16\" height=\"18\" rx=\"2\"/><path d=\"M4 9h16M4 15h16M10 3v18\"/></svg>Google Sheet</button>\n            <button data-mode=\"image\"><svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linejoin=\"round\"><rect x=\"3\" y=\"5\" width=\"18\" height=\"15\" rx=\"3\"/><circle cx=\"9\" cy=\"10.5\" r=\"1.8\"/><path d=\"M21 16l-5-5-9 9\"/></svg>Photo</button>\n            <span class=\"knob\" id=\"cad-knob\"></span>\n          </div>\n        </div>\n        <div id=\"cad-r-noemp\" class=\"note hide\">Add employees first: roster entries apply to the departments and people on the Employees page.</div>\n\n        <div data-mode-pane=\"manual\">\n          <div class=\"form\" id=\"cad-r-form\">\n            <div><label>From <span class=\"req\">*</span></label><input id=\"cad-r-from\" type=\"date\"></div>\n            <div><label>To (optional, same day if empty)</label><input id=\"cad-r-to\" type=\"date\"></div>\n            <div><label>Department <span class=\"req\">*</span></label><select id=\"cad-r-dept\"></select></div>\n            <div><label>Employee</label><select id=\"cad-r-emp\" disabled></select></div>\n            <div><label>Status <span class=\"req\">*</span></label>\n              <select id=\"cad-r-status\">\n                <option value=\"\">Select status...</option>\n                <option value=\"LEAVE\">Leave</option><option value=\"WEEK OFF\">Week off</option><option value=\"HOLIDAY\">Holiday</option>\n                <option value=\"SUNDAY\">Sunday</option><option value=\"OFF\">Off</option>\n                <option value=\"HALF DAY\">Half day (lower minimum)</option><option value=\"WORKING\">Working, custom minimum</option>\n              </select></div>\n            <div id=\"cad-r-label-wrap\"><label>Text written in the sheet (optional)</label>\n              <select id=\"cad-r-label\">\n                <option value=\"\">Same as status</option>\n                <option>WEEK OFF</option><option>SUNDAY</option><option>LEAVE</option>\n                <option>Republic Day holiday</option><option>Holi holiday</option><option>Independence Day holiday</option>\n                <option>Raksha Bandhan holiday</option><option>Gandhi Jayanti holiday</option><option>Dussehra holiday</option>\n                <option>Diwali holiday</option><option>Christmas holiday</option><option>New Year holiday</option>\n                <option value=\"__custom\">Custom text...</option>\n              </select></div>\n            <div id=\"cad-r-custom-wrap\" class=\"hide\"><label>Custom text <span class=\"req\">*</span></label><input id=\"cad-r-custom\" placeholder=\"e.g. Office closed\"></div>\n            <div id=\"cad-r-min-wrap\" class=\"hide\"><label id=\"cad-r-min-lab\">Minimum hours</label>\n              <select id=\"cad-r-min\">\n                <option value=\"\">Half of normal</option>\n                <option>2:00</option><option>3:00</option><option>3:40</option><option>4:00</option><option>5:00</option>\n                <option>6:00</option><option>7:00</option><option>7:20</option><option>8:00</option>\n              </select></div>\n            <div><button id=\"cad-r-add\" class=\"btn primary\" style=\"width:100%\">Add to roster</button></div>\n          </div>\n        </div>\n\n        <div data-mode-pane=\"sheet\" class=\"hide\">\n          <div class=\"form\">\n            <div style=\"grid-column:1/-1\"><label>Roster Google Sheet link <span class=\"req\">*</span></label>\n              <input id=\"cad-i-url\" placeholder=\"https://docs.google.com/spreadsheets/d/...\"></div>\n            <div><button id=\"cad-i-sheet-go\" class=\"btn primary\" style=\"width:100%\">Read roster sheet</button></div>\n          </div>\n          <div class=\"note\">Any layout works (names by dates, a leave list, codes like WO, L, H, HD). Share the sheet with the Google service account email as Viewer. You review everything before it's saved.</div>\n        </div>\n\n        <div data-mode-pane=\"image\" class=\"hide\">\n          <div class=\"drop\" id=\"cad-i-drop\">\n            <input id=\"cad-i-file\" type=\"file\" accept=\"image/png,image/jpeg,image/webp\" class=\"hide\">\n            <div id=\"cad-i-preview\"></div>\n            <div id=\"cad-i-droptext\"><b>Drop a roster photo or screenshot here</b><div class=\"sub\">or click to choose a JPG, PNG or WebP</div></div>\n          </div>\n          <div class=\"row\" style=\"margin-top:12px\"><span class=\"spacer\"></span><button id=\"cad-i-img-go\" class=\"btn primary\" disabled>Read roster photo</button></div>\n          <div class=\"note\">Use a sharp, straight photo or a screenshot. The photo is encrypted before upload and deleted after it's read. You review everything before it's saved.</div>\n        </div>\n\n        <div id=\"cad-i-progress\" class=\"progress hide\">\n          <div class=\"row\"><b id=\"cad-i-ptitle\">Reading roster...</b><span class=\"spacer\"></span><span class=\"small muted\" id=\"cad-i-time\">0s</span></div>\n          <div class=\"pbar\"><i id=\"cad-i-pbar\"></i></div>\n          <div class=\"steps\"><span id=\"cad-i-st1\">Encrypting &amp; sending</span><span id=\"cad-i-st2\">Reading with AI</span><span id=\"cad-i-st3\">Ready to review</span></div>\n        </div>\n\n        <div id=\"cad-i-review\" class=\"review hide\">\n          <div class=\"row\"><h2>Review imported entries</h2><span class=\"pill\" id=\"cad-i-rcount\"></span><span class=\"spacer\"></span>\n            <label class=\"check\"><input type=\"checkbox\" id=\"cad-i-all\" checked> Select all</label></div>\n          <div class=\"msgs\" id=\"cad-i-msgs\"></div>\n          <div class=\"scroll\" style=\"background:#fff;border-radius:16px;padding:4px 8px\"><table>\n            <thead><tr><th></th><th>From</th><th>To</th><th>Department</th><th>Employee</th><th>Status</th><th>Text / min</th><th>Read from</th></tr></thead>\n            <tbody id=\"cad-i-list\"></tbody></table></div>\n          <div class=\"row\" style=\"margin-top:12px\"><span class=\"spacer\"></span><button class=\"btn\" id=\"cad-i-discard\">Discard</button>\n            <button class=\"btn green\" id=\"cad-i-save\">Add selected</button></div>\n        </div>\n      </div>\n\n      <div class=\"card white\" style=\"margin-top:12px\">\n        <div class=\"row\"><div><h2>Roster entries</h2><div class=\"sub\" id=\"cad-r-count\"></div></div><span class=\"spacer\"></span>\n          <label class=\"check\"><input id=\"cad-r-past\" type=\"checkbox\"> Show past</label></div>\n        <div class=\"scroll\" style=\"margin-top:12px\"><table>\n          <thead><tr><th>From</th><th>To</th><th>Department</th><th>Employee</th><th>Status</th><th>Text</th><th>Min</th><th></th></tr></thead>\n          <tbody id=\"cad-r-list\"></tbody></table></div>\n      </div>\n    </section>\n\n    <!-- ===== Settings ===== -->\n    <section data-page=\"settings\" class=\"hide\">\n      <div class=\"grid g-set\">\n        <div class=\"card\">\n          <div class=\"card-h\"><div><h2>Access on every device</h2><div class=\"sub\" id=\"cad-acc-status\">Checking...</div></div><span class=\"spacer\"></span><span class=\"pill\" id=\"cad-acc-pill\">-</span></div>\n          <div class=\"form\" style=\"grid-template-columns:1fr\">\n            <div><label>New dashboard password <span class=\"req\">*</span></label><input id=\"cad-acc-pw\" type=\"password\" autocomplete=\"new-password\" placeholder=\"At least 10 characters\"></div>\n            <div><label>Repeat password <span class=\"req\">*</span></label><input id=\"cad-acc-pw2\" type=\"password\" autocomplete=\"new-password\"></div>\n            <div class=\"row\"><button class=\"btn primary\" id=\"cad-acc-save\" style=\"flex:1\">Turn on</button><button class=\"btn hide\" id=\"cad-acc-off\">Turn off</button></div>\n          </div>\n          <div class=\"note\">Your current token is encrypted with this password and saved in the repo. On any device, open the page and type only the password. Use a long password: anyone who has it can use the dashboard.</div>\n        </div>\n        <div class=\"card\">\n          <div class=\"card-h\"><div><h2>GitHub token</h2><div class=\"sub\">Replace it when it expires or you make a new one</div></div></div>\n          <div class=\"form\" style=\"grid-template-columns:1fr\">\n            <div><label>New token <span class=\"req\">*</span></label><input id=\"cad-tok-new\" type=\"password\" autocomplete=\"off\" placeholder=\"github_pat_...\"></div>\n            <div id=\"cad-tok-pw-wrap\"><label>Dashboard password (to re-save it for all devices)</label><input id=\"cad-tok-pw\" type=\"password\" autocomplete=\"current-password\"></div>\n            <div><button class=\"btn primary\" id=\"cad-tok-save\" style=\"width:100%\">Replace token</button></div>\n          </div>\n          <div class=\"note\">Token needs, for this repo only: Actions, Variables and Contents, all read &amp; write. Pick the longest expiry you're allowed.</div>\n        </div>\n        <div class=\"card\">\n          <div class=\"card-h\"><div><h2>Connection check</h2><div class=\"sub\">What this token can do</div></div><span class=\"spacer\"></span><button class=\"btn\" id=\"cad-diag-go\">Run check</button></div>\n          <div class=\"diag\" id=\"cad-diag\"></div>\n        </div>\n      </div>\n    </section>\n\n    <!-- ===== Runs ===== -->\n    <section data-page=\"run\" class=\"hide\">\n      <div class=\"card\">\n        <div class=\"card-h\"><div><h2>Run the automation now</h2><div class=\"sub\">It also runs by itself daily at 12:00 PM for the previous day</div></div></div>\n        <div class=\"form\">\n          <div><label>Date to mark <span class=\"req\">*</span></label><input id=\"cad-x-date\" type=\"date\"></div>\n          <div><label>Department</label><select id=\"cad-x-dept\"></select></div>\n          <div><label>Employee</label><select id=\"cad-x-emp\"></select></div>\n          <div><label class=\"check\" style=\"margin-bottom:13px\"><input id=\"cad-x-dry\" type=\"checkbox\"> Dry run (write nothing)</label></div>\n          <div><button id=\"cad-x-go\" class=\"btn primary\" style=\"width:100%\">Run</button></div>\n        </div>\n      </div>\n      <div class=\"card white\" style=\"margin-top:12px\">\n        <div class=\"row\"><h2>Recent runs</h2><span class=\"spacer\"></span><button id=\"cad-x-reload\" class=\"btn\">Reload</button></div>\n        <div class=\"scroll\" style=\"margin-top:12px\"><table>\n          <thead><tr><th>Workflow</th><th>Status</th><th>Started by</th><th>When</th><th></th></tr></thead>\n          <tbody id=\"cad-x-list\"></tbody></table></div>\n      </div>\n    </section>\n  </div>\n</div>\n\n<div id=\"cad-toast\" class=\"toast\"></div>\n<div class=\"ptr\" id=\"cad-ptr\"><svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.2\" stroke-linecap=\"round\"><path d=\"M20 11a8 8 0 1 0-2.3 5.7M20 4v7h-7\"/></svg></div>\n<div class=\"swipe-hint\" id=\"cad-swipe\"><svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.4\" stroke-linecap=\"round\"><path d=\"M9 6l6 6-6 6\"/></svg></div>\n<div class=\"modal hide\" id=\"cad-help\" role=\"dialog\" aria-modal=\"true\" aria-label=\"Shortcuts and gestures\">\n  <div class=\"sheet\">\n    <div class=\"row\"><h2 style=\"font-size:20px\">Shortcuts &amp; gestures</h2><span class=\"spacer\"></span><button class=\"btn\" id=\"cad-help-close\">Close</button></div>\n    <div class=\"sub\" style=\"margin-top:6px\">Browser back / forward and your phone's back gesture move between pages. Each page has its own link you can bookmark or share.</div>\n    <div class=\"keys\">\n      <span><kbd>1</kbd>&ndash;<kbd>5</kbd></span><span>Overview, Employees, Roster, Runs, Settings</span>\n      <span><kbd>[</kbd><kbd>]</kbd></span><span>Previous / next page</span>\n      <span><kbd>/</kbd></span><span>Search employees</span>\n      <span><kbd>N</kbd></span><span>New: add an employee or a roster entry</span>\n      <span><kbd>Shift</kbd><kbd>R</kbd></span><span>Refresh data from GitHub</span>\n      <span><kbd>Shift</kbd><kbd>L</kbd></span><span>Lock the dashboard</span>\n      <span><kbd>Esc</kbd></span><span>Close this, cancel editing, or leave a field</span>\n      <span><kbd>?</kbd></span><span>Show this help</span>\n    </div>\n    <h2 style=\"margin-top:18px\">On phones and tablets</h2>\n    <div class=\"keys\">\n      <span>Swipe &larr; &rarr;</span><span>Next / previous page</span>\n      <span>Pull down</span><span>Refresh data (at the top of the page)</span>\n      <span>Bottom bar</span><span>Jump to any page</span>\n    </div>\n  </div>\n</div>";
})();
if (window.__cadDashboard === true) {
  window.__cadDashboard = "running";
(function () {
  "use strict";
  var root = document.getElementById("cad-app");
  var $ = function (id) { return document.getElementById(id); };
  var KEY = "cad.settings.v2", TZ = "Asia/Kolkata", NEW_DEPT = "__new", BRANCH = "roster-imports";
  var OFF = ["WEEK OFF", "LEAVE", "HOLIDAY", "SUNDAY", "OFF"];
  // Public half of the roster-import key; the private half is the ROSTER_IMPORT_PRIVATE_KEY secret.
  var IMPORT_PUBKEY = "MIIBojANBgkqhkiG9w0BAQEFAAOCAY8AMIIBigKCAYEAkOVxt0DwPPohOEVTeN1mvVBbPPP2/v8ZAWAfcqV0lpDj2w9MGms18XcfV7Fa2VWN0Y+h7o3YinmKSyoDBqTXSKXIf7VGnFbKgibuIJT2NnBB/iHBDiAbISAmmxeUqnSnT7W8+0enRXD0IaPeLn+X9pqQanLwA8LIowpldOLlYGuyAUsGSqowc0hnTMXai1YyYFGQDjenYSeSnqX9Ue/BJ8tFef0heEudQFd/MXEfV5FtxAPov8jgrMMeKd0/baoEwy85aNuXz4tz4OHF4Bc78eeouHAePU3Kh5L6goJ2siY5SmmeUvkLKA5SWbpnoLMMCGFze+QXGSfoloUC2WOGrSfV9DsjIpWwQTsw3YiIHBDXr40hIpZbhLrEFoJB3xyWKQiPyPCaNIFsa70N2R+oBbfXtK+G/0mVrsgKUR70b5+dQEAbvwAUUUeUpN1sMMhKS/Dn1WiGuXSA63FGTrc0QuuOjCq9uvjOVLTDseAJbaHDZHuliAg1IOVs8bo4q+93AgMBAAE=";
  var DEFAULT_REPO = "Sarthak-B/Hubstaff_commitment_Agent", ACCESS_PATH = "dashboard/access.json", PBKDF2_ITER = 600000;
  var ACCESS = null;  // {sha, data:{v, repo, salt, iv, data, iter, updated}} when password access is on
  var S = null, EMP = [], ROSTER = [], editing = null, pollTimer = null, page = "overview", mode = "manual", imageFile = null, IMPORTED = [];

  // ---------- helpers ----------
  function esc(v) { return String(v == null ? "" : v).replace(/[&<>"']/g, function (c) {
    return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function toast(msg, err) { var t = $("cad-toast"); t.textContent = msg; t.className = "toast" + (err ? " err" : "");
    void t.offsetWidth; t.classList.add("show"); clearTimeout(toast._t); toast._t = setTimeout(function () { t.classList.remove("show"); }, 5000); }
  function bad(id, msg) { var el = $(id); el.classList.remove("bad"); void el.offsetWidth; el.classList.add("bad"); el.focus();
    var clear = function () { el.classList.remove("bad"); el.removeEventListener("input", clear); el.removeEventListener("change", clear); };
    el.addEventListener("input", clear); el.addEventListener("change", clear); toast(msg, true); return false; }
  function fmt(d, o) { return new Intl.DateTimeFormat("en-GB", Object.assign({ timeZone: "UTC" }, o)).format(new Date(d + "T00:00:00Z")); }
  function dayISO(offsetDays) {
    return new Intl.DateTimeFormat("en-CA", { timeZone: TZ, year: "numeric", month: "2-digit", day: "2-digit" })
      .format(new Date(Date.now() + (offsetDays || 0) * 864e5)); }
  function ago(iso) { var s = (Date.now() - new Date(iso).getTime()) / 1000;
    if (s < 60) return "just now"; if (s < 3600) return Math.round(s / 60) + " min ago";
    if (s < 86400) return Math.round(s / 3600) + " h ago"; return Math.round(s / 86400) + " d ago"; }
  function busy(btn, on) { if (!btn) return; btn.disabled = on; btn.classList.toggle("loading", on); }
  function countTo(el, n) { var from = +el.textContent || 0; if (from === n) { el.textContent = n; return; }
    var t0 = performance.now(), dur = 700;
    (function step(t) { var k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 3);
      el.textContent = Math.round(from + (n - from) * e); if (k < 1) requestAnimationFrame(step); })(t0); }
  function stagger(tbody) { Array.prototype.forEach.call(tbody.children, function (r, i) { r.style.animationDelay = Math.min(i, 12) * 30 + "ms"; }); }
  function removeRow(btn, then) { var tr = btn.closest("tr"); if (tr) { tr.classList.add("out"); setTimeout(then, 240); } else then(); }
  function lc(s) { return String(s || "").trim().toLowerCase(); }
  function b64(bytes) { var s = "", u = new Uint8Array(bytes); for (var i = 0; i < u.length; i += 32768) s += String.fromCharCode.apply(null, u.subarray(i, i + 32768)); return btoa(s); }
  function unb64(str) { var s = atob(String(str).replace(/\s/g, "")), u = new Uint8Array(s.length); for (var i = 0; i < s.length; i++) u[i] = s.charCodeAt(i); return u; }
  function hex(n) { return Array.prototype.map.call(crypto.getRandomValues(new Uint8Array(n)), function (b) { return ("0" + b.toString(16)).slice(-2); }).join(""); }
  function sleep(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }

  // ---------- settings ----------
  function loadSettings() { try { return JSON.parse(localStorage.getItem(KEY) || sessionStorage.getItem(KEY) || "null"); } catch (e) { return null; } }
  function saveSettings(s, remember) { var v = JSON.stringify(s);
    if (remember) { localStorage.setItem(KEY, v); sessionStorage.removeItem(KEY); } else { sessionStorage.setItem(KEY, v); localStorage.removeItem(KEY); } }
  function clearSettings() { localStorage.removeItem(KEY); sessionStorage.removeItem(KEY); }

  // ---------- GitHub API ----------
  function gh(path, opts) {
    opts = opts || {};
    var headers = { "Authorization": "Bearer " + S.token, "X-GitHub-Api-Version": "2022-11-28", "Accept": "application/vnd.github+json" };
    if (opts.body) headers["Content-Type"] = "application/json";
    return fetch("https://api.github.com/repos/" + S.repo + path, { method: opts.method || "GET", headers: headers,
      body: opts.body ? JSON.stringify(opts.body) : undefined, cache: "no-store" }).then(function (r) {
      if (r.status === 401) throw new Error("GitHub token is invalid or expired.");
      if (r.status === 403) { var need = r.headers.get("x-accepted-github-permissions");
        throw new Error("The GitHub token is missing a permission" + (need ? " (" + need.replace(/=/g, ": ") + ")" : "") + ". It needs Actions, Variables and Contents: read & write for this repo."); }
      return r;
    });
  }
  function readVar(name) {
    return gh("/actions/variables/" + name).then(function (r) {
      if (r.status === 404) return [];
      if (!r.ok) throw new Error("Could not read " + name + " (" + r.status + ").");
      return r.json().then(function (j) { try { var v = JSON.parse(j.value || "[]"); return Array.isArray(v) ? v : []; }
        catch (e) { throw new Error(name + " variable is not valid JSON. Fix or delete it in GitHub."); } });
    });
  }
  function writeVar(name, list) {
    var value = JSON.stringify(list);
    if (value.length > 47000) return Promise.reject(new Error(name + " is too large for a GitHub variable. Remove old entries."));
    return gh("/actions/variables/" + name, { method: "PATCH", body: { name: name, value: value } }).then(function (r) {
      if (r.status === 404) return gh("/actions/variables", { method: "POST", body: { name: name, value: value } });
      return r;
    }).then(function (r) { if (!r.ok) return r.text().then(function (t) { throw new Error("Could not save " + name + ": " + t); }); });
  }
  function update(name, change) {
    return readVar(name).then(function (list) { var next = change(list); return writeVar(name, next).then(function () { return next; }); });
  }
  function dispatch(file, inputs) {
    return gh("/actions/workflows/" + file + "/dispatches", { method: "POST", body: { ref: "main", inputs: inputs } })
      .then(function (r) { if (r.status !== 204) return r.text().then(function (t) { throw new Error("Could not start: " + t); }); });
  }
  function ensureBranch() {
    return gh("/git/ref/heads/" + BRANCH).then(function (r) {
      if (r.ok) return;
      return gh("/git/ref/heads/main").then(function (m) { if (!m.ok) throw new Error("Could not read the main branch."); return m.json(); })
        .then(function (m) { return gh("/git/refs", { method: "POST", body: { ref: "refs/heads/" + BRANCH, sha: m.object.sha } }); })
        .then(function (c) { if (!c.ok && c.status !== 422) throw new Error("Could not create the import branch (" + c.status + ")."); });
    });
  }
  function putFile(path, bytes) {
    return gh("/contents/" + path, { method: "PUT", body: { message: "Roster import upload", content: b64(bytes), branch: BRANCH } })
      .then(function (r) { if (!r.ok) return r.text().then(function (t) { throw new Error("Upload failed: " + t); }); });
  }
  function getFile(path) {
    return gh("/contents/" + path + "?ref=" + BRANCH).then(function (r) { if (r.status === 404) return null; if (!r.ok) throw new Error("GitHub error " + r.status); return r.json(); });
  }

  // ---------- encryption (RSA-OAEP wraps a per-import AES-GCM key) ----------
  function newImportKey() {
    var aes;
    return crypto.subtle.generateKey({ name: "AES-GCM", length: 256 }, true, ["encrypt", "decrypt"]).then(function (k) { aes = k;
      return Promise.all([crypto.subtle.importKey("spki", unb64(IMPORT_PUBKEY), { name: "RSA-OAEP", hash: "SHA-256" }, false, ["encrypt"]),
        crypto.subtle.exportKey("raw", k)]);
    }).then(function (v) { return crypto.subtle.encrypt({ name: "RSA-OAEP" }, v[0], v[1]); })
      .then(function (w) { return { aes: aes, wrapped: b64(w) }; });
  }
  function seal(aes, bytes) { var iv = crypto.getRandomValues(new Uint8Array(12));
    return crypto.subtle.encrypt({ name: "AES-GCM", iv: iv }, aes, bytes).then(function (ct) {
      var out = new Uint8Array(12 + ct.byteLength); out.set(iv); out.set(new Uint8Array(ct), 12); return out; }); }
  function open(aes, bytes) { return crypto.subtle.decrypt({ name: "AES-GCM", iv: bytes.slice(0, 12) }, aes, bytes.slice(12)); }

  // ---------- roster logic (mirrors team.py plan_for) ----------
  function applies(r, e, d) {
    if (!(r.from <= d && d <= (r.to || r.from))) return false;
    if (r.employee) return lc(r.employee) === lc(e.name);
    var dep = lc(r.department); return dep === "all" || dep === "" || dep === lc(e.department);
  }
  function spec(r) { return r.employee ? 2 : (["all", ""].indexOf(lc(r.department)) < 0 ? 1 : 0); }
  function planFor(e, d) { var best = null;
    ROSTER.forEach(function (r) { if (applies(r, e, d) && (!best || spec(r) > spec(best))) best = r; }); return best; }
  function isOff(e, d) { var p = planFor(e, d); return !!p && OFF.indexOf(p.status) >= 0; }
  function sameEntry(a, b) { return a.from === b.from && (a.to || a.from) === (b.to || b.from) && lc(a.department) === lc(b.department) &&
    lc(a.employee) === lc(b.employee) && a.status === b.status; }

  // ---------- rendering ----------
  function active() { return EMP.filter(function (e) { return e.active !== false; }); }
  function departments() { var m = {}; EMP.forEach(function (e) { if (e.department) m[e.department] = 1; }); return Object.keys(m).sort(); }
  function opts(list) { return list.map(function (o) { return '<option value="' + esc(o[0]) + '">' + esc(o[1]) + "</option>"; }).join(""); }
  function keep(sel, html) { var v = sel.value; sel.innerHTML = html;
    if (Array.prototype.some.call(sel.options, function (o) { return o.value === v; })) sel.value = v; }
  function fillEmpDept() { var d = departments(), sel = $("cad-e-dept");
    keep(sel, opts([["", d.length ? "Select department..." : "No departments yet"]].concat(d.map(function (x) { return [x, x]; }), [[NEW_DEPT, "+ New department..."]])));
    if (!d.length && !sel.value) sel.value = NEW_DEPT;
    $("cad-e-newdept-wrap").classList.toggle("hide", sel.value !== NEW_DEPT); }
  function fillRosterDept() { keep($("cad-r-dept"), opts([["", "Select department..."], ["ALL", "ALL (everyone)"]].concat(departments().map(function (x) { return [x, x]; }))));
    fillRosterEmp(); }
  function fillRosterEmp() { var dept = $("cad-r-dept").value, sel = $("cad-r-emp");
    var list = active().filter(function (e) { return dept === "ALL" || e.department === dept; });
    keep(sel, opts([["", dept ? (dept === "ALL" ? "Everyone" : "Whole department") : "Pick a department first"]].concat(list.map(function (e) { return [e.name, e.name]; }))));
    sel.disabled = !dept; }
  function fillRun() { var sd = $("cad-x-dept"), se = $("cad-x-emp");
    keep(sd, opts([["", "All departments"]].concat(departments().map(function (x) { return [x, x]; }))));
    var list = active().filter(function (e) { return !sd.value || e.department === sd.value; });
    keep(se, opts([["", "Everyone"]].concat(list.map(function (e) { return [e.name, e.name]; })))); }
  function fillFilter() { keep($("cad-e-filter"), opts([["", "All departments"]].concat(departments().map(function (x) { return [x, x]; })))); }

  function renderAll() {
    var t = dayISO(0), act = active(), depts = departments();
    var off = act.filter(function (e) { return isOff(e, t); });
    var interns = act.filter(function (e) { return /^intern/i.test(e.type || ""); }).length;
    countTo($("cad-s-emp"), act.length);
    $("cad-s-emp-h").innerHTML = act.length ? "<strong>" + (act.length - interns) + "</strong> full-time &middot; <strong>" + interns + "</strong> interns" +
      (EMP.length > act.length ? " &middot; " + (EMP.length - act.length) + " inactive" : "") : "Add your first employee";
    countTo($("cad-s-dept"), depts.length);
    $("cad-s-dept-h").textContent = depts.length ? depts.slice(0, 3).join(", ") + (depts.length > 3 ? " +" + (depts.length - 3) : "") : "Created when you add employees";
    countTo($("cad-s-off"), off.length);
    $("cad-s-off-h").textContent = off.length ? off.slice(0, 3).map(function (e) { return e.name; }).join(", ") + (off.length > 3 ? " +" + (off.length - 3) : "") : "Everyone is working today";
    fillEmpDept(); fillRosterDept(); fillRun(); fillFilter();
    var none = !act.length;
    $("cad-r-noemp").classList.toggle("hide", !none);
    root.querySelectorAll("[data-mode-pane]").forEach(function (p) { p.style.opacity = none ? ".45" : ""; p.style.pointerEvents = none ? "none" : ""; });
    $("cad-e-count").textContent = EMP.length ? EMP.length + " total" : "";
    renderBars(); renderHeat(); renderUpcoming(); renderEmployees(); renderRoster();
  }

  function renderBars() {
    var depts = departments(), act = active(), el = $("cad-bars");
    if (!depts.length) { el.innerHTML = '<div class="muted small" style="margin:auto">Add employees to see your team here.</div>'; return; }
    var counts = depts.map(function (d) { return act.filter(function (e) { return e.department === d; }).length; });
    var max = Math.max.apply(null, counts.concat([1])), top = counts.indexOf(max);
    el.innerHTML = depts.map(function (d, i) {
      return '<div class="bar' + (i === top ? " top" : "") + '" title="' + esc(d) + '"><i data-h="' + Math.max(8, Math.round(counts[i] / max * 100)) + '"><span>' +
        counts[i] + (counts[i] === 1 ? " person" : " people") + "</span></i><em>" + esc(d) + "</em></div>"; }).join("");
    requestAnimationFrame(function () { requestAnimationFrame(function () {
      el.querySelectorAll("i[data-h]").forEach(function (b, i) { setTimeout(function () { b.style.height = b.getAttribute("data-h") + "%"; }, i * 60); }); }); });
  }
  function renderHeat() {
    var depts = departments(), act = active(), el = $("cad-heat"), days = [];
    for (var k = 0; k < 7; k++) days.push(dayISO(k));
    if (!depts.length) { el.style.gridTemplateColumns = "1fr"; el.innerHTML = '<div class="muted small" style="text-align:center;padding:40px 0">No departments yet.</div>'; return; }
    el.style.gridTemplateColumns = "minmax(60px,110px) repeat(7,minmax(0,1fr))";
    var html = "<span></span>" + days.map(function (d, i) { return '<span class="cl">' + (i === 0 ? "Today" : fmt(d, { weekday: "short" })) + "</span>"; }).join("");
    depts.slice(0, 7).forEach(function (dep, ri) {
      var people = act.filter(function (e) { return e.department === dep; });
      html += '<span class="rl" title="' + esc(dep) + '">' + esc(dep) + "</span>";
      days.forEach(function (d, ci) {
        var offN = people.filter(function (e) { return isOff(e, d); }).length;
        var custom = people.some(function (e) { var p = planFor(e, d); return p && OFF.indexOf(p.status) < 0; });
        var cls = offN && offN === people.length ? "c2" : offN ? "c1" : custom ? "cw" : "";
        var tip = fmt(d, { weekday: "long", day: "numeric", month: "short" }) + ": " + (offN ? offN + " of " + people.length + " off" : custom ? "custom hours" : "everyone working");
        html += '<span class="cell ' + cls + '" title="' + esc(dep + " - " + tip) + '" style="animation-delay:' + (ri * 7 + ci) * 18 + 'ms"></span>';
      });
    });
    el.innerHTML = html;
  }
  function renderUpcoming() {
    var t = dayISO(0), list = ROSTER.filter(function (r) { return (r.to || r.from) >= t; })
      .sort(function (a, b) { return a.from < b.from ? -1 : a.from > b.from ? 1 : 0; });
    $("cad-up-count").textContent = list.length ? list.length + " upcoming " + (list.length === 1 ? "entry" : "entries") : "Nothing planned";
    var el = $("cad-upcoming");
    el.innerHTML = list.length ? list.slice(0, 6).map(function (r, i) {
      var cls = OFF.indexOf(r.status) >= 0 ? "LEAVE" : r.status === "HALF DAY" ? "HALF" : "WORKING";
      var range = r.to && r.to !== r.from ? "until " + fmt(r.to, { day: "numeric", month: "short" }) : fmt(r.from, { weekday: "long" });
      return '<div class="up-item" style="animation-delay:' + i * 40 + 'ms"><div class="date-badge"><div><b>' + fmt(r.from, { day: "numeric" }) + "</b><small>" +
        fmt(r.from, { month: "short" }) + '</small></div></div><div style="flex:1;min-width:0"><div><b style="font-weight:500">' +
        esc(r.employee || (r.department === "ALL" ? "Everyone" : r.department + " team")) + '</b></div><div class="sub">' + esc(range) +
        (r.label ? " &middot; " + esc(r.label) : "") + (r.min_hours ? " &middot; min " + esc(r.min_hours) : "") + '</div></div><span class="pill ' + cls + '">' + esc(r.status) + "</span></div>";
    }).join("") : '<div class="muted small" style="padding:10px 0">No leave, week offs or holidays planned. <a href="#" data-go="roster">Add some</a>.</div>';
    el.querySelectorAll("[data-go]").forEach(bindGo);
  }

  function renderEmployees() {
    var q = lc($("cad-e-q").value), f = $("cad-e-filter").value;
    var rows = EMP.filter(function (e) { return (!q || lc(e.name + " " + e.department + " " + (e.hubstaff_name || "")).indexOf(q) >= 0) && (!f || e.department === f); })
      .sort(function (a, b) { return (a.department + a.name).localeCompare(b.department + b.name); });
    var missing = '<span style="color:var(--red)">missing</span>', tb = $("cad-e-list");
    tb.innerHTML = rows.length ? rows.map(function (e) {
      var intern = /^intern/i.test(e.type || "");
      return "<tr><td><b style='font-weight:500'>" + esc(e.name) + "</b></td><td>" + esc(e.department) + '</td><td><span class="pill' + (intern ? " intern" : "") + '">' +
        esc(e.type || "Full-time") + "</span></td><td>" + (esc(e.hubstaff_name) || '<span class="muted">same</span>') + "</td><td>" +
        (e.commitment_url ? '<a href="' + esc(e.commitment_url) + '" target="_blank" rel="noopener">Commitment</a>' : missing) + " &middot; " +
        (e.reporting_url ? '<a href="' + esc(e.reporting_url) + '" target="_blank" rel="noopener">Reporting</a>' : missing) +
        "</td><td>" + (e.active === false ? '<span class="pill">No</span>' : '<span class="pill ok">Yes</span>') + '</td><td style="white-space:nowrap;text-align:right">' +
        '<button class="link" data-edit="' + esc(e.name) + '">Edit</button><button class="link danger" data-del="' + esc(e.name) + '">Delete</button></td></tr>';
    }).join("") : '<tr class="empty"><td colspan="7">' + (EMP.length ? "No employees match." : "No employees yet. Add the first one above.") + "</td></tr>";
    stagger(tb);
    tb.querySelectorAll("[data-edit]").forEach(function (b) { b.onclick = function () { startEdit(b.getAttribute("data-edit")); }; });
    tb.querySelectorAll("[data-del]").forEach(function (b) { b.onclick = function () {
      var name = b.getAttribute("data-del");
      if (!confirm("Delete " + name + "? Their sheets are not touched; they just stop being checked.")) return;
      busy(b, true);
      update("EMPLOYEES", function (list) { return list.filter(function (e) { return e.name !== name; }); })
        .then(function (list) { removeRow(b, function () { EMP = list; if (editing === name) stopEdit(); renderAll(); toast(name + " deleted."); }); })
        .catch(function (e) { busy(b, false); toast(e.message, true); });
    }; });
  }
  function formEmployee() {
    var d = $("cad-e-dept").value;
    return { name: $("cad-e-name").value.trim(), department: d === NEW_DEPT ? $("cad-e-newdept").value.trim() : d, type: $("cad-e-type").value,
      hubstaff_name: $("cad-e-hub").value.trim(), commitment_url: $("cad-e-commit").value.trim(),
      commitment_tab: $("cad-e-tab").value.trim(), reporting_url: $("cad-e-report").value.trim(), active: $("cad-e-active").checked };
  }
  function setForm(e) {
    $("cad-e-name").value = e.name || ""; fillEmpDept(); $("cad-e-dept").value = e.department || (departments().length ? "" : NEW_DEPT);
    $("cad-e-newdept").value = ""; $("cad-e-newdept-wrap").classList.toggle("hide", $("cad-e-dept").value !== NEW_DEPT);
    $("cad-e-type").value = e.type ? (/^intern/i.test(e.type) ? "Intern" : "Full-time") : "";
    $("cad-e-hub").value = e.hubstaff_name || ""; $("cad-e-commit").value = e.commitment_url || ""; $("cad-e-tab").value = e.commitment_tab || "";
    $("cad-e-report").value = e.reporting_url || ""; $("cad-e-active").checked = e.active !== false;
    root.querySelectorAll("[data-page=emp] .bad").forEach(function (x) { x.classList.remove("bad"); });
  }
  function startEdit(name) {
    var e = EMP.filter(function (x) { return x.name === name; })[0]; if (!e) return;
    editing = name; setForm(e);
    $("cad-e-title").textContent = "Edit " + name; $("cad-e-save").textContent = "Save changes"; $("cad-e-cancel").classList.remove("hide");
    $("cad-e-name").scrollIntoView({ behavior: "smooth", block: "center" });
  }
  function stopEdit() {
    editing = null; setForm({ active: true });
    $("cad-e-title").textContent = "Add employee"; $("cad-e-save").textContent = "Add employee"; $("cad-e-cancel").classList.add("hide");
  }

  function renderRoster() {
    var t = dayISO(0), showPast = $("cad-r-past").checked;
    var rows = ROSTER.filter(function (r) { return showPast || (r.to || r.from) >= t; })
      .sort(function (a, b) { return a.from < b.from ? -1 : a.from > b.from ? 1 : 0; });
    $("cad-r-count").textContent = ROSTER.length ? rows.length + " shown of " + ROSTER.length : "";
    var tb = $("cad-r-list");
    tb.innerHTML = rows.length ? rows.map(function (r, i) {
      var cls = OFF.indexOf(r.status) >= 0 ? "LEAVE" : r.status === "HALF DAY" ? "HALF" : "WORKING";
      return "<tr><td>" + esc(r.from) + "</td><td>" + esc(r.to || r.from) + "</td><td>" + esc(r.department) + "</td><td>" +
        (esc(r.employee) || '<span class="muted">' + (r.department === "ALL" ? "everyone" : "whole dept") + "</span>") + '</td><td><span class="pill ' + cls + '">' + esc(r.status) +
        "</span></td><td>" + esc(r.label) + "</td><td>" + esc(r.min_hours) + '</td><td style="text-align:right"><button class="link danger" data-rm="' + i + '">Remove</button></td></tr>';
    }).join("") : '<tr class="empty"><td colspan="8">' + (ROSTER.length ? "No upcoming entries. Tick Show past to see older ones." : "No roster entries yet.") + "</td></tr>";
    stagger(tb);
    tb.querySelectorAll("[data-rm]").forEach(function (b) { b.onclick = function () {
      var r = rows[+b.getAttribute("data-rm")], key = JSON.stringify(r);
      if (!confirm("Remove " + r.status + " on " + r.from + " for " + (r.employee || r.department) + "?")) return;
      busy(b, true);
      update("ROSTER", function (list) { var done = false;
        return list.filter(function (x) { if (!done && JSON.stringify(x) === key) { done = true; return false; } return true; }); })
        .then(function (list) { removeRow(b, function () { ROSTER = list; renderAll(); toast("Removed."); }); })
        .catch(function (e) { busy(b, false); toast(e.message, true); });
    }; });
  }

  function loadRuns() {
    return gh("/actions/runs?per_page=15").then(function (r) { return r.json(); }).then(function (j) {
      var runs = (j.workflow_runs || []).filter(function (r) { return r.name !== "Tests"; });
      var daily = runs.filter(function (r) { return r.name === "Commitment sheets"; })[0];
      $("cad-s-run").innerHTML = daily ? '<span class="pill ' + esc(daily.conclusion || daily.status) + '">' + esc(daily.conclusion || daily.status) + "</span>" : "No runs yet";
      $("cad-s-run-h").textContent = daily ? "Started " + ago(daily.created_at) : "Runs daily at 12:00 PM";
      var tb = $("cad-x-list");
      tb.innerHTML = runs.length ? runs.map(function (r) { var st = r.conclusion || r.status;
        return "<tr><td>" + esc(r.name) + '</td><td><span class="pill ' + esc(st) + '">' + esc(st) + "</span></td><td>" + esc(r.event) +
          "</td><td>" + esc(ago(r.created_at)) + '</td><td style="text-align:right"><a href="' + esc(r.html_url) + '" target="_blank" rel="noopener">Open</a></td></tr>';
      }).join("") : '<tr class="empty"><td colspan="5">No runs yet.</td></tr>';
      stagger(tb);
      return runs;
    });
  }
  function poll() {
    clearInterval(pollTimer); var n = 0;
    pollTimer = setInterval(function () { n++;
      loadRuns().then(function (runs) { if ((n > 2 && !runs.some(function (r) { return r.status !== "completed"; })) || n > 60) clearInterval(pollTimer); })
        .catch(function () {}); }, 10000);
  }

  // ---------- roster import ----------
  function setStep(n, pct, title) {
    [1, 2, 3].forEach(function (i) { var s = $("cad-i-st" + i); s.className = i < n ? "done" : i === n ? "on" : ""; });
    $("cad-i-pbar").style.width = pct + "%"; if (title) $("cad-i-ptitle").textContent = title; }
  function shrink(file) {
    if (!window.createImageBitmap) return Promise.reject(new Error("This browser can't prepare images. Try Chrome."));
    return createImageBitmap(file).catch(function () { throw new Error("This image type can't be read. Use JPG, PNG or WebP."); }).then(function (img) {
      var s = Math.min(1, 2200 / Math.max(img.width, img.height)), c = document.createElement("canvas");
      c.width = Math.round(img.width * s); c.height = Math.round(img.height * s);
      var g = c.getContext("2d"); g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height); g.drawImage(img, 0, 0, c.width, c.height);
      return new Promise(function (res) { c.toBlob(res, "image/jpeg", 0.88); });
    }).then(function (blob) { return blob.arrayBuffer(); });
  }
  function startImport(source, btn) {
    var rid = hex(16), key, started = Date.now(), timer;
    busy(btn, true); $("cad-i-review").classList.add("hide"); $("cad-i-progress").classList.remove("hide");
    setStep(1, 8, source === "sheet" ? "Reading roster sheet..." : "Reading roster photo...");
    timer = setInterval(function () { $("cad-i-time").textContent = Math.round((Date.now() - started) / 1000) + "s"; }, 1000);
    var done = function () { clearInterval(timer); busy(btn, false); };
    newImportKey().then(function (k) { key = k; return ensureBranch(); }).then(function () {
      if (source === "sheet") return seal(key.aes, new TextEncoder().encode($("cad-i-url").value.trim())).then(function (p) { return b64(p); });
      return shrink(imageFile).then(function (buf) {
        return seal(key.aes, new TextEncoder().encode(JSON.stringify({ mime: "image/jpeg", data: b64(buf) })));
      }).then(function (blob) { setStep(1, 20); return putFile("uploads/" + rid + ".bin", blob); }).then(function () { return ""; });
    }).then(function (payload) {
      setStep(2, 30, "Reading with AI...");
      return dispatch("roster-import.yml", { request_id: rid, source: source, wrapped_key: key.wrapped, payload: payload });
    }).then(function () { return waitResult(rid, started); })
      .then(function (file) { setStep(3, 100, "Ready to review");
        return open(key.aes, unb64(file.content)).then(function (plain) {
          // remove the temporary branch so GitHub doesn't offer it as a pull request
          gh("/git/refs/heads/" + BRANCH, { method: "DELETE" }).catch(function () {});
          return JSON.parse(new TextDecoder().decode(plain)); }); })
      .then(function (res) { done(); setTimeout(function () { $("cad-i-progress").classList.add("hide"); }, 600);
        if (res.error) throw new Error(res.error); showReview(res); })
      .catch(function (e) { done(); $("cad-i-progress").classList.add("hide"); toast(e.message, true); });
  }
  function waitResult(rid, started) {
    var n = 0, since = new Date(started - 60000).toISOString();
    return (function loop() {
      n++; $("cad-i-pbar").style.width = Math.min(92, 30 + n * 2) + "%";
      return getFile("results/" + rid + ".bin").then(function (f) {
        if (f) return f;
        if (n > 75) throw new Error("The import is taking too long. Check it on the Runs page.");
        var check = n % 5 ? Promise.resolve() : gh("/actions/workflows/roster-import.yml/runs?per_page=5&created=>" + since).then(function (r) { return r.ok ? r.json() : {}; })
          .then(function (j) { var bad = (j.workflow_runs || []).filter(function (r) { return r.status === "completed" && r.conclusion !== "success"; })[0];
            if (bad) throw new Error("The import run failed. Open it from the Runs page to see why."); });
        return check.then(function () { return sleep(4000); }).then(loop);
      });
    })();
  }
  function showReview(res) {
    IMPORTED = (res.entries || []).map(function (e) { return { e: e, dup: ROSTER.some(function (r) { return sameEntry(r, e); }) }; });
    var msgs = (res.warnings || []).map(function (w) { return "<div>" + esc(w) + "</div>"; })
      .concat((res.notes || []).map(function (n) { return '<div class="info">AI note: ' + esc(n) + "</div>"; }));
    $("cad-i-msgs").innerHTML = msgs.join("");
    $("cad-i-rcount").textContent = IMPORTED.length + (IMPORTED.length === 1 ? " entry" : " entries");
    var tb = $("cad-i-list");
    tb.innerHTML = IMPORTED.length ? IMPORTED.map(function (x, i) { var e = x.e;
      var cls = OFF.indexOf(e.status) >= 0 ? "LEAVE" : e.status === "HALF DAY" ? "HALF" : "WORKING";
      return '<tr><td><input type="checkbox" data-pick="' + i + '"' + (x.dup ? "" : " checked") + "></td><td>" + esc(e.from) + "</td><td>" + esc(e.to) + "</td><td>" +
        esc(e.department) + "</td><td>" + (esc(e.employee) || '<span class="muted">' + (e.department === "ALL" ? "everyone" : "whole dept") + "</span>") +
        '</td><td><span class="pill ' + cls + '">' + esc(e.status) + "</span>" + (x.dup ? ' <span class="pill warn">already added</span>' : "") + "</td><td>" +
        esc(e.label || e.min_hours) + '</td><td class="muted small">' + esc(e.source_text) + "</td></tr>"; }).join("")
      : '<tr class="empty"><td colspan="8">No roster entries were found. ' + (msgs.length ? "See the notes above." : "Try a clearer photo or check the sheet.") + "</td></tr>";
    stagger(tb); $("cad-i-all").checked = true; updatePicked();
    tb.querySelectorAll("[data-pick]").forEach(function (c) { c.onchange = updatePicked; });
    $("cad-i-review").classList.remove("hide"); $("cad-i-review").scrollIntoView({ behavior: "smooth", block: "nearest" });
  }
  function picked() { return Array.prototype.filter.call($("cad-i-list").querySelectorAll("[data-pick]"), function (c) { return c.checked; })
    .map(function (c) { return IMPORTED[+c.getAttribute("data-pick")].e; }); }
  function updatePicked() { var n = picked().length; $("cad-i-save").textContent = n ? "Add " + n + " selected" : "Nothing selected"; $("cad-i-save").disabled = !n; }

  // ---------- navigation ----------
  var TITLES = { overview: "Team Commitment<br>Analysis", emp: "Employees", roster: "Roster &amp;<br>Leave", run: "Runs", settings: "Settings" };
  var ORDER = ["overview", "emp", "roster", "run", "settings"];
  var SLUG = { overview: "overview", emp: "employees", roster: "roster", run: "runs", settings: "settings" };
  var NAMES = { overview: "Overview", emp: "Employees", roster: "Roster", run: "Runs", settings: "Settings" };
  var scrollMem = {}, baseTitle = document.title;
  function pageFromHash() { var h = (location.hash || "").replace(/^#\/?/, "").split(/[/?]/)[0];
    for (var k in SLUG) if (SLUG[k] === h) return k; return null; }
  function appTop() { return root.getBoundingClientRect().top + window.pageYOffset; }
  // opts.history: "push" (default), "replace" or "none" (back/forward already changed the URL)
  function go(p, opts) {
    opts = opts || {}; if (ORDER.indexOf(p) < 0) p = "overview";
    var prev = page, dir = ORDER.indexOf(p) - ORDER.indexOf(prev);
    if (prev !== p) scrollMem[prev] = window.pageYOffset;
    page = p;
    var mode = opts.history || "push", url = "#/" + SLUG[p];
    if (mode !== "none" && location.hash !== url) { try { history[mode === "replace" ? "replaceState" : "pushState"]({ cad: p }, "", url); } catch (e) {} }
    root.querySelectorAll(".nav[data-page]").forEach(function (n) { var on = n.getAttribute("data-page") === p; n.classList.toggle("on", on);
      if (on) n.setAttribute("aria-current", "page"); else n.removeAttribute("aria-current"); });
    root.querySelectorAll("section[data-page]").forEach(function (s) { var show = s.getAttribute("data-page") === p;
      s.classList.toggle("hide", !show); s.classList.remove("in-r", "in-l");
      if (show && dir) { void s.offsetWidth; s.classList.add(dir > 0 ? "in-r" : "in-l"); } });
    Array.prototype.forEach.call($("cad-dots").children, function (d, i) { d.classList.toggle("on", ORDER[i] === p); });
    try { document.title = NAMES[p] + " \u00b7 Commitment Dashboard"; } catch (e) {}
    if (prev !== p && !$("cad-main").classList.contains("hide")) {
      var y = scrollMem[p] != null ? scrollMem[p] : Math.min(window.pageYOffset, appTop());
      window.scrollTo(0, Math.max(0, y));
    }
    $("cad-title").innerHTML = TITLES[p];
    if (p === "overview") { renderBars(); renderHeat(); }
    if (p === "roster") requestAnimationFrame(moveKnob);
    if (p === "run") loadRuns().catch(function (e) { toast(e.message, true); });
    if (p === "settings") renderAccess();
  }
  function step(d) { var i = ORDER.indexOf(page) + d; if (i >= 0 && i < ORDER.length) go(ORDER[i]); return i >= 0 && i < ORDER.length; }
  window.addEventListener("popstate", function () { if (!S || $("cad-main").classList.contains("hide")) return;
    var p = pageFromHash(); if (p && p !== page) go(p, { history: "none" }); });
  window.addEventListener("hashchange", function () { if (!S) return; var p = pageFromHash(); if (p && p !== page) go(p, { history: "none" }); });

  // refresh data (button, Shift+R, pull to refresh)
  var refreshing = false;
  function refresh() {
    if (!S || refreshing) return Promise.resolve(); refreshing = true;
    var b = $("cad-refresh"); b.classList.add("loading");
    return Promise.all([readVar("EMPLOYEES"), readVar("ROSTER"), loadRuns().catch(function () {}), fetchAccess(S.repo)])
      .then(function (v) { EMP = v[0]; ROSTER = v[1]; ACCESS = v[3]; renderAll(); renderAccess(); toast("Up to date."); })
      .catch(function (e) { toast(e.message, true); })
      .then(function () { refreshing = false; b.classList.remove("loading"); });
  }
  $("cad-refresh").onclick = refresh;

  // help
  function help(open) { $("cad-help").classList.toggle("hide", !open); if (open) $("cad-help-close").focus(); }
  $("cad-help-btn").onclick = function () { help(true); };
  $("cad-help-close").onclick = function () { help(false); };
  $("cad-help").onclick = function (e) { if (e.target === this) help(false); };

  // keyboard
  function typing(el) { return el && (/^(INPUT|SELECT|TEXTAREA)$/.test(el.tagName) || el.isContentEditable); }
  document.addEventListener("keydown", function (e) {
    if (!S || $("cad-main").classList.contains("hide") || e.metaKey || e.ctrlKey || e.altKey) return;
    if (e.key === "Escape") {
      if (!$("cad-help").classList.contains("hide")) return help(false);
      if (typing(document.activeElement)) return document.activeElement.blur();
      if (editing) return stopEdit();
      if (!$("cad-i-review").classList.contains("hide")) return $("cad-i-discard").click();
      return;
    }
    if (typing(e.target)) return;
    var k = e.key, used = true;
    if (k >= "1" && k <= "5") go(ORDER[+k - 1]);
    else if (k === "[") step(-1);
    else if (k === "]") step(1);
    else if (k === "/") { $("cad-search").focus(); }
    else if (k === "?") help(true);
    else if (k === "R") refresh();
    else if (k === "L") $("cad-lock-btn").click();
    else if (k === "n" || k === "N") {
      if (page === "roster") { setMode("manual"); $("cad-r-from").focus(); }
      else { go("emp"); stopEdit(); setTimeout(function () { $("cad-e-name").focus(); }, 60); }
    } else used = false;
    if (used) e.preventDefault();
  });

  // touch: swipe between pages, pull down to refresh
  (function () {
    var sx = 0, sy = 0, st = 0, track = false, pull = false, horiz = null, ptr = $("cad-ptr"), hint = $("cad-swipe");
    var blocked = "input,select,textarea,button,a,.scroll,.heat,.bars,.seg,.drop,table,.modal";
    var main = root.querySelector(".main");
    main.addEventListener("touchstart", function (e) {
      if (e.touches.length !== 1) { track = false; return; }
      var t = e.touches[0]; sx = t.clientX; sy = t.clientY; st = Date.now(); horiz = null;
      track = !e.target.closest(blocked);
      pull = !refreshing && window.pageYOffset <= 2 && root.getBoundingClientRect().top >= -2;
    }, { passive: true });
    main.addEventListener("touchmove", function (e) {
      if (!track && !pull) return;
      var t = e.touches[0], dx = t.clientX - sx, dy = t.clientY - sy;
      if (horiz === null && (Math.abs(dx) > 10 || Math.abs(dy) > 10)) horiz = Math.abs(dx) > Math.abs(dy);
      if (horiz && track) {
        var can = ORDER.indexOf(page) + (dx < 0 ? 1 : -1); can = can >= 0 && can < ORDER.length;
        hint.style.opacity = can ? Math.min(1, Math.abs(dx) / 90) : 0;
        hint.style.left = dx < 0 ? "auto" : "14px"; hint.style.right = dx < 0 ? "14px" : "auto";
        hint.style.transform = "scaleX(" + (dx < 0 ? 1 : -1) + ")";
      } else if (horiz === false && pull && dy > 0) {
        var d = Math.min(dy, 140);
        ptr.style.opacity = Math.min(1, d / 80); ptr.style.transform = "translateY(" + (d * 0.6 - 30) + "px) rotate(" + d * 2.4 + "deg)";
      }
    }, { passive: true });
    main.addEventListener("touchend", function (e) {
      var t = e.changedTouches[0], dx = t.clientX - sx, dy = t.clientY - sy, fast = Date.now() - st < 700;
      hint.style.opacity = 0;
      if (track && horiz && fast && Math.abs(dx) > 70 && Math.abs(dx) > Math.abs(dy) * 1.6) step(dx < 0 ? 1 : -1);
      if (pull && horiz === false && dy > 90) {
        ptr.classList.add("spin"); ptr.style.opacity = 1; ptr.style.transform = "translateY(24px)";
        refresh().then(function () { ptr.classList.remove("spin"); ptr.style.opacity = 0; ptr.style.transform = "translateY(-60px)"; });
      } else if (pull) { ptr.style.opacity = 0; ptr.style.transform = "translateY(-60px)"; }
      track = pull = false;
    }, { passive: true });
  })();

  function bindGo(el) { el.onclick = function (ev) { ev.preventDefault(); go(el.getAttribute("data-go")); }; }
  root.querySelectorAll(".nav[data-page]").forEach(function (n) { n.onclick = function () { go(n.getAttribute("data-page")); }; });
  root.querySelectorAll("[data-go]").forEach(bindGo);
  $("cad-goto-run").onclick = function () { go("run"); };
  $("cad-goto-roster").onclick = function () { go("roster"); setMode("manual"); };
  $("cad-search").oninput = function () { $("cad-e-q").value = this.value; if (page !== "emp") go("emp"); renderEmployees(); };

  function moveKnob() { var on = $("cad-seg").querySelector("button.on"), k = $("cad-knob"); if (!on || !on.offsetWidth) return;
    k.style.left = on.offsetLeft + "px"; k.style.width = on.offsetWidth + "px"; }
  function setMode(m) { mode = m;
    $("cad-seg").querySelectorAll("button").forEach(function (b) { b.classList.toggle("on", b.getAttribute("data-mode") === m); });
    root.querySelectorAll("[data-mode-pane]").forEach(function (p) { var show = p.getAttribute("data-mode-pane") === m; p.classList.toggle("hide", !show);
      if (show) { p.classList.remove("reveal"); void p.offsetWidth; p.classList.add("reveal"); } });
    moveKnob(); }
  $("cad-seg").querySelectorAll("button").forEach(function (b) { b.onclick = function () { setMode(b.getAttribute("data-mode")); }; });
  window.addEventListener("resize", moveKnob);

  // ---------- events ----------
  $("cad-e-q").oninput = renderEmployees;
  $("cad-e-filter").onchange = renderEmployees;
  $("cad-e-cancel").onclick = stopEdit;
  $("cad-e-dept").onchange = function () { var w = $("cad-e-newdept-wrap"), show = this.value === NEW_DEPT;
    w.classList.toggle("hide", !show); if (show) { w.classList.remove("reveal"); void w.offsetWidth; w.classList.add("reveal"); $("cad-e-newdept").focus(); } };
  $("cad-r-dept").onchange = fillRosterEmp;
  $("cad-x-dept").onchange = fillRun;
  $("cad-r-status").onchange = function () { var s = this.value, w = $("cad-r-min-wrap"), need = s === "HALF DAY" || s === "WORKING";
    w.classList.toggle("hide", !need); if (need) { w.classList.remove("reveal"); void w.offsetWidth; w.classList.add("reveal"); }
    $("cad-r-min").options[0].textContent = s === "WORKING" ? "Select minimum..." : "Half of normal";
    $("cad-r-min-lab").innerHTML = "Minimum hours" + (s === "WORKING" ? ' <span class="req">*</span>' : "");
    $("cad-r-label-wrap").classList.toggle("hide", need); if (need) { $("cad-r-label").value = ""; $("cad-r-custom-wrap").classList.add("hide"); } };
  $("cad-r-label").onchange = function () { var show = this.value === "__custom"; $("cad-r-custom-wrap").classList.toggle("hide", !show); if (show) $("cad-r-custom").focus(); };
  $("cad-r-past").onchange = renderRoster;
  $("cad-x-reload").onclick = function () { var b = this; busy(b, true); loadRuns().catch(function (e) { toast(e.message, true); }).then(function () { busy(b, false); }); };

  $("cad-e-save").onclick = function () {
    var e = formEmployee(), btn = this, sheet = /^https:\/\/docs\.google\.com\/spreadsheets\/d\/[\w-]{10,}/;
    if (!e.name) return bad("cad-e-name", "Enter the employee's name.");
    if (!$("cad-e-dept").value) return bad("cad-e-dept", "Pick a department, or choose + New department.");
    if (!e.department) return bad("cad-e-newdept", "Type the new department's name.");
    if (!e.type) return bad("cad-e-type", "Pick Full-time or Intern.");
    if (!sheet.test(e.commitment_url)) return bad("cad-e-commit", "Paste the commitment sheet's Google Sheets link.");
    if (!sheet.test(e.reporting_url)) return bad("cad-e-report", "Paste the reporting sheet's Google Sheets link.");
    if (!e.hubstaff_name) delete e.hubstaff_name;
    if (!e.commitment_tab) delete e.commitment_tab;
    var was = editing; busy(btn, true);
    update("EMPLOYEES", function (list) {
      var clash = list.some(function (x) { return lc(x.name) === lc(e.name) && x.name !== was; });
      if (clash) throw new Error("An employee named " + e.name + " already exists.");
      if (was) return list.map(function (x) { return x.name === was ? e : x; });
      return list.concat([e]);
    }).then(function (list) { EMP = list; stopEdit(); renderAll(); toast(was ? "Saved." : e.name + " added."); })
      .catch(function (err) { toast(err.message, true); }).then(function () { busy(btn, false); });
  };

  $("cad-r-add").onclick = function () {
    var btn = this, from = $("cad-r-from").value, to = $("cad-r-to").value || from, status = $("cad-r-status").value;
    var dept = $("cad-r-dept").value, emp = $("cad-r-emp").value, lab = $("cad-r-label").value, min = $("cad-r-min").value;
    if (!active().length) return toast("Add employees first.", true);
    if (!from) return bad("cad-r-from", "Pick the From date.");
    if (to < from) return bad("cad-r-to", "The To date is before the From date.");
    if (!dept) return bad("cad-r-dept", "Pick a department, or ALL for everyone.");
    if (!status) return bad("cad-r-status", "Pick a status.");
    if (status === "WORKING" && !min) return bad("cad-r-min", "Pick the minimum hours for this custom working day.");
    if (lab === "__custom") { lab = $("cad-r-custom").value.trim(); if (!lab) return bad("cad-r-custom", "Type the custom text, or pick another option."); }
    if (emp) { var e = active().filter(function (x) { return x.name === emp; })[0]; if (e) dept = e.department; }
    var isMin = status === "HALF DAY" || status === "WORKING";
    var entry = { from: from, to: to, department: dept, employee: emp, status: status, label: isMin ? "" : lab, min_hours: isMin ? min : "" };
    var who = emp || (dept === "ALL" ? "everyone" : "the whole " + dept + " department");
    if (dept === "ALL" && !emp && OFF.indexOf(status) >= 0 && !confirm("Mark " + who + " as " + status + " from " + from + " to " + to + "?")) return;
    var cutoff = dayISO(-60); busy(btn, true);
    update("ROSTER", function (list) {
      if (list.some(function (x) { return sameEntry(x, entry); })) throw new Error("That entry is already in the roster.");
      return list.filter(function (x) { return (x.to || x.from) >= cutoff; }).concat([entry]);
    }).then(function (list) {
      ROSTER = list; renderAll(); toast("Added " + status + " for " + who + ".");
      ["cad-r-from", "cad-r-to", "cad-r-custom"].forEach(function (id) { $(id).value = ""; });
      ["cad-r-status", "cad-r-label", "cad-r-min"].forEach(function (id) { $(id).value = ""; });
      $("cad-r-status").onchange.call($("cad-r-status")); $("cad-r-custom-wrap").classList.add("hide");
    }).catch(function (err) { toast(err.message, true); }).then(function () { busy(btn, false); });
  };

  // import events
  $("cad-i-sheet-go").onclick = function () {
    if (!/^https:\/\/docs\.google\.com\/spreadsheets\/d\/[\w-]{10,}/.test($("cad-i-url").value.trim())) return bad("cad-i-url", "Paste the roster's Google Sheets link.");
    if (!active().length) return toast("Add employees first.", true);
    startImport("sheet", this);
  };
  function pickFile(f) {
    if (!f) return;
    if (!/^image\/(png|jpe?g|webp)$/.test(f.type)) return toast("Use a JPG, PNG or WebP image.", true);
    if (f.size > 15 * 1024 * 1024) return toast("That image is over 15 MB. Use a smaller one.", true);
    imageFile = f; var url = URL.createObjectURL(f);
    $("cad-i-preview").innerHTML = '<img alt="Roster preview" src="' + url + '">';
    $("cad-i-droptext").innerHTML = "<b>" + esc(f.name) + '</b><div class="sub">' + Math.round(f.size / 1024) + " KB &middot; click to change</div>";
    $("cad-i-img-go").disabled = false;
  }
  $("cad-i-drop").onclick = function () { $("cad-i-file").click(); };
  $("cad-i-file").onchange = function () { pickFile(this.files[0]); };
  ["dragenter", "dragover"].forEach(function (ev) { $("cad-i-drop").addEventListener(ev, function (e) { e.preventDefault(); this.classList.add("over"); }); });
  ["dragleave", "drop"].forEach(function (ev) { $("cad-i-drop").addEventListener(ev, function (e) { e.preventDefault(); this.classList.remove("over"); }); });
  $("cad-i-drop").addEventListener("drop", function (e) { pickFile(e.dataTransfer.files[0]); });
  $("cad-i-img-go").onclick = function () { if (!imageFile) return toast("Choose a roster image first.", true);
    if (!active().length) return toast("Add employees first.", true); startImport("image", this); };
  $("cad-i-all").onchange = function () { var on = this.checked; $("cad-i-list").querySelectorAll("[data-pick]").forEach(function (c) { c.checked = on; }); updatePicked(); };
  $("cad-i-discard").onclick = function () { IMPORTED = []; $("cad-i-review").classList.add("hide"); };
  $("cad-i-save").onclick = function () {
    var btn = this, chosen = picked().map(function (e) { return { from: e.from, to: e.to, department: e.department, employee: e.employee, status: e.status, label: e.label || "", min_hours: e.min_hours || "" }; });
    if (!chosen.length) return; var cutoff = dayISO(-60), added = 0; busy(btn, true);
    update("ROSTER", function (list) {
      var next = list.filter(function (x) { return (x.to || x.from) >= cutoff; });
      chosen.forEach(function (e) { if (!next.some(function (x) { return sameEntry(x, e); })) { next.push(e); added++; } });
      return next;
    }).then(function (list) { ROSTER = list; renderAll(); IMPORTED = []; $("cad-i-review").classList.add("hide");
      toast("Added " + added + " roster " + (added === 1 ? "entry" : "entries") + "."); })
      .catch(function (err) { toast(err.message, true); }).then(function () { busy(btn, false); });
  };

  $("cad-x-go").onclick = function () {
    var btn = this, date = $("cad-x-date").value, dept = $("cad-x-dept").value, emp = $("cad-x-emp").value, dry = $("cad-x-dry").checked;
    if (!date) return bad("cad-x-date", "Pick the date to mark.");
    if (date >= dayISO(0)) return bad("cad-x-date", "Pick a past date: a day can only be marked after it's over.");
    if (!active().length) return toast("Add employees first.", true);
    if (!confirm((dry ? "Dry run" : "Mark commitment sheets") + " for " + (emp || dept || "everyone") + " on " + date + "?")) return;
    busy(btn, true);
    dispatch("daily.yml", { date: date, department: emp ? "" : dept, employee: emp, dry_run: dry ? "true" : "false" })
      .then(function () { toast("Started. Progress shows under Recent runs."); setTimeout(function () { loadRuns().catch(function () {}); poll(); }, 3000); })
      .catch(function (e) { toast(e.message, true); }).then(function () { busy(btn, false); });
  };

  // ---------- shared password access (token encrypted with a password, stored in the public repo) ----------
  function fetchAccess(repo) {
    var api = "https://api.github.com/repos/" + repo + "/contents/" + ACCESS_PATH + "?ref=main";
    var parse = function (txt, sha) { var d = JSON.parse(txt); return d && d.data ? { sha: sha, data: d } : null; };
    return fetch(api, { cache: "no-store", headers: { Accept: "application/vnd.github+json" } }).then(function (r) {
      if (r.status === 404) return null;
      if (!r.ok) throw new Error("api " + r.status);
      return r.json().then(function (j) { return parse(new TextDecoder().decode(unb64(j.content)), j.sha); });
    }).catch(function () {  // rate-limited or offline: fall back to the raw file
      return fetch("https://raw.githubusercontent.com/" + repo + "/main/" + ACCESS_PATH + "?t=" + Date.now(), { cache: "no-store" })
        .then(function (r) { return r.ok ? r.text().then(function (t) { return parse(t, null); }) : null; }).catch(function () { return null; });
    });
  }
  function pwKey(password, salt, iter) {
    return crypto.subtle.importKey("raw", new TextEncoder().encode(password), "PBKDF2", false, ["deriveKey"]).then(function (base) {
      return crypto.subtle.deriveKey({ name: "PBKDF2", salt: salt, iterations: iter, hash: "SHA-256" }, base, { name: "AES-GCM", length: 256 }, false, ["encrypt", "decrypt"]); });
  }
  function lockToken(password, repo, token) {
    var salt = crypto.getRandomValues(new Uint8Array(16)), iv = crypto.getRandomValues(new Uint8Array(12));
    return pwKey(password, salt, PBKDF2_ITER).then(function (k) {
      return crypto.subtle.encrypt({ name: "AES-GCM", iv: iv }, k, new TextEncoder().encode(JSON.stringify({ token: token }))); })
      .then(function (ct) { return { v: 1, repo: repo, iter: PBKDF2_ITER, salt: b64(salt), iv: b64(iv), data: b64(ct), updated: new Date().toISOString() }; });
  }
  function unlockToken(password, d) {
    return pwKey(password, unb64(d.salt), d.iter || PBKDF2_ITER).then(function (k) { return crypto.subtle.decrypt({ name: "AES-GCM", iv: unb64(d.iv) }, k, unb64(d.data)); })
      .then(function (pt) { return JSON.parse(new TextDecoder().decode(pt)).token; }, function () { throw new Error("Wrong password."); });
  }
  function accessSha() { return gh("/contents/" + ACCESS_PATH + "?ref=main").then(function (r) { return r.ok ? r.json().then(function (j) { return j.sha; }) : null; }); }
  function saveAccess(password) {
    var data;
    return lockToken(password, S.repo, S.token).then(function (d) { data = d; return accessSha(); }).then(function (sha) {
      var body = { message: "Dashboard: update shared access", content: b64(new TextEncoder().encode(JSON.stringify(data, null, 1) + "\n")), branch: "main" };
      if (sha) body.sha = sha;
      return gh("/contents/" + ACCESS_PATH, { method: "PUT", body: body });
    }).then(function (r) { if (!r.ok) return r.text().then(function (t) { throw new Error("Could not save access: " + t); });
      return r.json().then(function (j) { ACCESS = { sha: j.content.sha, data: data }; }); });
  }
  function removeAccess() {
    return accessSha().then(function (sha) { if (!sha) return;
      return gh("/contents/" + ACCESS_PATH, { method: "DELETE", body: { message: "Dashboard: turn off shared access", sha: sha, branch: "main" } })
        .then(function (r) { if (!r.ok) throw new Error("Could not turn it off (" + r.status + ")."); }); })
      .then(function () { ACCESS = null; });
  }
  function renderAccess() {
    var on = !!ACCESS;
    $("cad-acc-pill").textContent = on ? "On" : "Off"; $("cad-acc-pill").className = "pill " + (on ? "ok" : "");
    $("cad-acc-status").textContent = on ? "Any device can unlock with the password. Last changed " + ago(ACCESS.data.updated) + "." : "Off: each device needs the GitHub token.";
    $("cad-acc-save").textContent = on ? "Change password" : "Turn on";
    $("cad-acc-off").classList.toggle("hide", !on); $("cad-tok-pw-wrap").classList.toggle("hide", !on);
    $("cad-acc-banner").classList.toggle("hide", on);
  }
  $("cad-acc-save").onclick = function () {
    var a = $("cad-acc-pw").value, b2 = $("cad-acc-pw2").value, btn = this;
    if (a.length < 10) return bad("cad-acc-pw", "Use at least 10 characters.");
    if (a !== b2) return bad("cad-acc-pw2", "The passwords don't match.");
    busy(btn, true);
    saveAccess(a).then(function () { $("cad-acc-pw").value = $("cad-acc-pw2").value = ""; renderAccess();
      toast("Done. On any device, open the page and enter this password."); })
      .catch(function (e) { toast(e.message, true); }).then(function () { busy(btn, false); });
  };
  $("cad-acc-off").onclick = function () {
    if (!confirm("Turn off password access? Other devices will need the GitHub token again.")) return;
    var btn = this; busy(btn, true);
    removeAccess().then(function () { renderAccess(); toast("Password access is off."); })
      .catch(function (e) { toast(e.message, true); }).then(function () { busy(btn, false); });
  };
  $("cad-tok-save").onclick = function () {
    var tok = $("cad-tok-new").value.trim(), pw = $("cad-tok-pw").value, btn = this, old = S;
    if (!tok) return bad("cad-tok-new", "Paste the new token.");
    if (ACCESS && !pw) return bad("cad-tok-pw", "Enter the dashboard password so every device gets the new token.");
    busy(btn, true);
    var check = ACCESS ? unlockToken(pw, ACCESS.data) : Promise.resolve();
    check.then(function () { S = { repo: old.repo, token: tok }; return gh("").then(function (r) { if (!r.ok) throw new Error("The new token can't open the repository (" + r.status + ")."); }); })
      .then(function () { return ACCESS ? saveAccess(pw) : null; })
      .then(function () { saveSettings(S, !!localStorage.getItem(KEY)); $("cad-tok-new").value = $("cad-tok-pw").value = ""; renderAccess(); toast("Token replaced."); })
      .catch(function (e) { S = old; toast(e.message, true); }).then(function () { busy(btn, false); });
  };
  $("cad-diag-go").onclick = function () {
    var btn = this, out = $("cad-diag"); busy(btn, true); out.innerHTML = "";
    var row = function (state, text) { out.insertAdjacentHTML("beforeend", '<div class="' + state + '"><b>' + (state === "y" ? "&#10003;" : state === "n" ? "&#10007;" : "!") + "</b>" + text + "</div>"); };
    var test = function (label, path, need) { return gh(path).then(function (r) { row(r.ok ? "y" : "n", label + (r.ok ? "" : " &mdash; needs " + need)); }, function (e) { row("n", label + " &mdash; " + esc(e.message)); }); };
    test("Open the repository", "", "access to this repo")
      .then(function () { return test("Read employees and roster (Variables)", "/actions/variables?per_page=1", "Variables: read &amp; write"); })
      .then(function () { return test("See and start runs (Actions)", "/actions/workflows?per_page=1", "Actions: read &amp; write"); })
      .then(function () { return test("Read repo files (Contents)", "/contents/README.md", "Contents: read &amp; write"); })
      .then(function () { row("w", "Write access is only confirmed when you save (roster import and password access need Contents: write)."); })
      .then(function () { busy(btn, false); });
  };

  // ---------- lock screen ----------
  function lockErr(msg) { var el = $("cad-lock-err"); el.textContent = msg || ""; el.classList.toggle("hide", !msg); }
  function lockMode(m) { $("cad-pw-form").classList.toggle("hide", m !== "pw"); $("cad-token-form").classList.toggle("hide", m === "pw");
    $("cad-use-pw").classList.toggle("hide", !ACCESS); $("cad-lock-note").classList.toggle("hide", m === "pw");
    setTimeout(function () { (m === "pw" ? $("cad-pw") : $("cad-token")).focus(); }, 50); }
  $("cad-use-token").onclick = function () { lockErr(""); lockMode("token"); };
  $("cad-use-pw").onclick = function () { lockErr(""); lockMode("pw"); };
  $("cad-lock-btn").onclick = function () { clearSettings(); S = null; EMP = []; ROSTER = []; clearInterval(pollTimer); try { document.title = baseTitle; } catch (e) {} showLock(); };
  $("cad-unlock").onclick = function () {
    var s = { repo: $("cad-repo").value.trim(), token: $("cad-token").value.trim() };
    if (!/^[\w.-]+\/[\w.-]+$/.test(s.repo)) return bad("cad-repo", "Enter the repository as owner/name.");
    if (!s.token) return bad("cad-token", "Paste your GitHub token.");
    var btn = this; busy(btn, true); S = s; lockErr("");
    start().then(function () { saveSettings(s, $("cad-remember").checked); })
      .catch(function (e) { S = null; showLock(e.message); })
      .then(function () { busy(btn, false); });
  };
  $("cad-pw-go").onclick = function () {
    var pw = $("cad-pw").value, btn = this;
    if (!pw) return bad("cad-pw", "Enter the dashboard password.");
    if (!ACCESS) return lockErr("Password access isn't set up yet. Use a GitHub token.");
    busy(btn, true); lockErr("");
    unlockToken(pw, ACCESS.data).then(function (token) { S = { repo: ACCESS.data.repo || DEFAULT_REPO, token: token };
      return start().catch(function (e) { throw new Error("The saved token no longer works: " + e.message + " Unlock with a new token, then replace it in Settings."); }); })
      .then(function () { saveSettings(S, $("cad-pw-remember").checked); $("cad-pw").value = ""; })
      .catch(function (e) { S = null; lockErr(e.message); if (/Wrong password/.test(e.message)) bad("cad-pw", e.message); })
      .then(function () { busy(btn, false); });
  };
  $("cad-token").onkeydown = function (e) { if (e.key === "Enter") $("cad-unlock").click(); };
  $("cad-pw").onkeydown = function (e) { if (e.key === "Enter") $("cad-pw-go").click(); };

  function showLock(err) { $("cad-lock").classList.remove("hide"); $("cad-main").classList.add("hide"); lockErr(err || "");
    var repo = (S && S.repo) || $("cad-repo").value.trim() || DEFAULT_REPO;
    fetchAccess(repo).then(function (a) { ACCESS = a; lockMode(a ? "pw" : "token"); }); }
  function showMain() { $("cad-lock").classList.add("hide"); $("cad-main").classList.remove("hide"); }

  function start() {
    return gh("").then(function (r) {
      if (r.status === 404) throw new Error("Repository not found, or the token has no access to it.");
      if (!r.ok) throw new Error("GitHub error " + r.status + ".");
      return Promise.all([readVar("EMPLOYEES"), readVar("ROSTER")]);
    }).then(function (v) {
      EMP = v[0]; ROSTER = v[1]; showMain(); stopEdit(); go(pageFromHash() || page, { history: "replace" }); renderAll();
      try { document.documentElement.style.overscrollBehaviorY = "contain"; } catch (e) {}
      $("cad-today").textContent = fmt(dayISO(0), { weekday: "short", day: "numeric", month: "short", year: "numeric" });
      $("cad-x-date").value = dayISO(-1); $("cad-x-date").max = dayISO(-1);
      fetchAccess(S.repo).then(function (a) { ACCESS = a; renderAccess(); });
      return loadRuns().catch(function () {});
    });
  }

  S = loadSettings();
  if (S) { $("cad-repo").value = S.repo; start().catch(function (e) { S = null; showLock(e.message); }); }
  else showLock();
})();
}
