"""Builds the DelveGrid Cloud Solutions website.

    python3 build.py   ->  dist/ (upload or let Cloudflare Pages build it) and preview/ (Claude preview)

Edit words in content.py. This file holds the layout, styles, illustrations and script.
"""
import os, re, shutil, html
from content import SERVICES, HOME_FAQ, QUICK, CERTS

ROOT = os.path.dirname(os.path.abspath(__file__))
e = html.escape
OPTIONS = ['Microsoft cloud security', 'Microsoft 365 or Azure migration', 'Licence and cost review',
           'Atlassian Cloud migration or adoption', 'Quick check', 'Website design', 'Something else']

# ------------------------------------------------------------------ styles
CSS = r'''
:root{color-scheme:light;
--bg:light-dark(#ffffff,#0b1220);--ink:light-dark(#0f172a,#e8edf5);--sl:light-dark(#566173,#9aa7b8);--line:light-dark(#e3e8ef,#223047);
--soft:light-dark(#f5f7fa,#101a2c);--card:light-dark(#ffffff,#121d31);--navy:#0b1f3a;--navy2:#08172c;--blue:#2f6fed;--link:light-dark(#1f5fd6,#7fa8ff);--y:#ffd84a}
:root[data-theme]{color-scheme:light}
*{box-sizing:border-box;min-width:0}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 Geist,"Segoe UI",system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:clip}
h1,h2,h3{margin:0;font-weight:600;letter-spacing:-.025em;line-height:1.1;text-wrap:balance}
h1{font-size:clamp(40px,5.4vw,68px);letter-spacing:-.035em;line-height:1.02}h2{font-size:clamp(30px,3.6vw,46px)}h3{font-size:21px;line-height:1.3;letter-spacing:-.01em}
p{margin:0}a{color:inherit}.in{max-width:1240px;margin:auto;padding-inline:clamp(20px,4vw,48px)}
section{padding-block:clamp(72px,9vw,128px)}.lead{font-size:clamp(18px,1.6vw,21px);color:var(--sl);margin-top:18px;max-width:38em}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:12px 26px;border-radius:999px;border:1px solid transparent;background:var(--blue);color:#fff;font:600 16px/1 Geist,system-ui,sans-serif;text-decoration:none;cursor:pointer;transition:background .2s,color .2s,border-color .2s}
.btn:hover{background:#1f5fd6}.btn.w{background:#fff;color:var(--navy)}.btn.w:hover{background:#dfe8f7}
.btn.o{background:transparent;color:inherit;border-color:currentColor}.btn.o:hover{background:rgba(127,140,160,.14)}
.arrow{display:inline-flex;align-items:center;gap:8px;min-height:44px;font-weight:600;color:var(--link);text-decoration:none}.arrow::after{content:"";width:8px;height:8px;border:solid currentColor;border-width:2px 2px 0 0;transform:rotate(45deg);transition:transform .2s}
.arrow:hover::after{transform:translate(3px) rotate(45deg)}
.dark{background:linear-gradient(180deg,#eef4ff,#f7faff);color:var(--ink)}.dark .lead,.dark p{color:var(--sl)}
:focus-visible{outline:3px solid var(--blue);outline-offset:3px}
.vh{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation:none!important;transition:none!important}}

/* header */
.top{position:sticky;top:0;z-index:20;background:color-mix(in srgb,var(--bg) 88%,transparent);backdrop-filter:blur(12px);border-bottom:1px solid var(--line)}
.top .in{display:flex;align-items:center;gap:32px;min-height:72px}
.brand{display:inline-flex;align-items:center;gap:11px;text-decoration:none;margin-right:auto}.brand svg{width:32px;height:32px}
.brand b{font-size:19px;font-weight:700;letter-spacing:-.02em;line-height:1}.brand small{display:block;font-size:12px;font-weight:500;color:var(--sl);margin-top:3px}
.menu{display:flex;gap:30px}.menu a{text-decoration:none;font-weight:500;font-size:16px;color:var(--sl);display:inline-flex;align-items:center;min-height:44px}.menu a:hover,.menu a[aria-current]{color:var(--ink)}
.top .btn{min-height:44px;padding:10px 20px;font-size:15px}
.mtog{display:none;min-height:44px;min-width:44px;border:1px solid var(--line);border-radius:10px;background:none;color:var(--ink);font:600 15px Geist,sans-serif;padding:0 14px;cursor:pointer}
@media(max-width:900px){.mtog{display:inline-flex;align-items:center}.top .btn{display:none}.menu{display:none;position:absolute;left:0;right:0;top:100%;flex-direction:column;gap:0;background:var(--bg);border-bottom:1px solid var(--line);padding:8px clamp(20px,4vw,48px) 16px}.menu.open{display:flex}.menu a{min-height:52px;border-bottom:1px solid var(--line);font-size:17px}}

/* hero */
.hero{position:relative;overflow:hidden;background:radial-gradient(900px 520px at 88% 8%,#dbe7ff 0,transparent 62%),radial-gradient(700px 420px at 0% 100%,#eef3fb 0,transparent 60%),linear-gradient(180deg,#f4f8ff,#fff);color:var(--ink);border-bottom:1px solid var(--line)}
.hero .btn.w,.closing .btn.w{background:var(--blue);color:#fff}.hero .btn.w:hover,.closing .btn.w:hover{background:#1f5fd6}
.hero .in{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:48px;align-items:center;padding-block:clamp(64px,8vw,112px) clamp(48px,6vw,80px)}
.hero p{font-size:clamp(18px,1.6vw,21px);color:var(--sl);margin:26px 0 38px;max-width:30em}
.hero .cta{display:flex;flex-wrap:wrap;gap:14px}.hero .art{width:100%;height:auto;display:block}
.plat{border-top:1px solid var(--line);background:rgba(255,255,255,.6)}.plat .in{display:flex;flex-wrap:wrap;align-items:center;gap:14px 40px;padding-block:26px}
.plat span{font-size:14px;color:var(--sl)}.plat b{font-weight:600;font-size:17px;color:#334155;letter-spacing:-.01em}
.phero .in{grid-template-columns:minmax(0,7fr) minmax(0,5fr)}.phero h1{font-size:clamp(38px,4.6vw,58px)}
.crumb{font-size:14px;color:var(--sl);margin-bottom:22px}.crumb a{color:var(--link);text-decoration:none}.crumb a:hover{text-decoration:underline}
.solo .in{grid-template-columns:minmax(0,1fr)}.solo p{max-width:40em}
@media(max-width:900px){.hero .in,.phero .in{grid-template-columns:minmax(0,1fr)}.hero .art{max-width:560px}}
@media(max-width:480px){.hero .cta .btn{width:100%}}

/* statement + pillars */
.state{font-size:clamp(26px,3vw,40px);line-height:1.2;letter-spacing:-.025em;font-weight:500;max-width:24em}.state em{font-style:normal;color:var(--sl)}
.pillars{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;margin-top:64px;border-top:1px solid var(--line)}
.pillars a{display:block;padding:36px 36px 8px 0;text-decoration:none}.pillars a+a{padding-left:36px;border-left:1px solid var(--line)}
.pillars svg{width:36px;height:36px;color:var(--blue);margin-bottom:22px}.pillars p{color:var(--sl);margin:10px 0 14px}
@media(max-width:860px){.pillars{grid-template-columns:minmax(0,1fr)}.pillars a,.pillars a+a{padding:30px 0 6px;border-left:0;border-bottom:1px solid var(--line)}}

/* feature rows */
.feat{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:clamp(40px,7vw,96px);align-items:center}
.feat+.feat{margin-top:clamp(80px,10vw,140px)}.feat.rev>div:first-child{order:2}
.feat .k{font-size:15px;font-weight:600;color:var(--link);margin-bottom:14px}
.feat p{color:var(--sl);margin:18px 0 22px;font-size:18px}
.feat ul{list-style:none;padding:0;margin:0 0 26px;display:grid;gap:10px}.feat li{display:flex;gap:12px;align-items:flex-start}
.feat li::before{content:"";flex:none;width:18px;height:18px;margin-top:4px;border-radius:50%;background:color-mix(in srgb,var(--blue) 16%,transparent) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 18 18'%3E%3Cpath d='M5 9.5l2.5 2.5L13 6.5' fill='none' stroke='%232f6fed' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E")}
.shot{border-radius:18px;background:linear-gradient(140deg,light-dark(#e9f0fb,#132744),light-dark(#f6f8fb,#0e1a2e));padding:clamp(20px,4vw,44px);border:1px solid var(--line)}
.shot svg{display:block;width:100%;height:auto;filter:drop-shadow(0 24px 40px rgba(11,31,58,.16))}
@media(max-width:860px){.feat{grid-template-columns:minmax(0,1fr)}.feat.rev>div:first-child{order:0}}

/* stats */
.stats .in>div{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:40px;margin-top:56px}
.stats b{display:block;font-size:clamp(48px,6vw,80px);font-weight:600;letter-spacing:-.04em;line-height:1;color:var(--navy)}
.stats span{display:block;margin-top:14px;color:var(--sl);max-width:18em}.stats small{display:block;margin-top:48px;color:var(--sl);font-size:14px}
.stats .in>div>p{border-top:2px solid var(--blue);padding-top:28px}
@media(max-width:760px){.stats .in>div{grid-template-columns:minmax(0,1fr)}}

/* quick checks strip */
.qhead{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:20px 40px}
.qrow{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px;margin-top:48px}
.qrow a{display:flex;flex-direction:column;gap:10px;padding:26px;border:1px solid var(--line);border-radius:14px;background:var(--card);text-decoration:none;transition:border-color .2s,transform .2s}
.qrow a:hover{border-color:var(--blue);transform:translateY(-3px)}.qrow b{font-size:18px;font-weight:600;line-height:1.3;letter-spacing:-.01em}.qrow span{color:var(--sl);font-size:15.5px;flex:1}.qrow i{font-style:normal;font-size:13px;font-weight:600;color:var(--link)}
@media(max-width:1000px){.qrow{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:560px){.qrow{grid-template-columns:minmax(0,1fr)}}

/* website callout */
.webc{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(32px,6vw,80px);align-items:center;padding:clamp(32px,5vw,64px);border-radius:24px;background:var(--soft);border:1px solid var(--line)}
.webc p{color:var(--sl);margin:16px 0 28px;font-size:18px}.webc svg{width:100%;height:auto;display:block}
@media(max-width:860px){.webc{grid-template-columns:minmax(0,1fr)}}

/* why */
.why{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:48px;margin-top:56px}
.why svg{width:40px;height:40px;color:var(--blue);margin-bottom:20px}.why p{color:var(--sl);margin-top:10px}
.engage{margin-top:64px;padding-top:28px;border-top:1px solid var(--line);display:flex;flex-wrap:wrap;gap:12px 32px;align-items:center;justify-content:space-between}.engage p{color:var(--sl);max-width:44em}
@media(max-width:860px){.why{grid-template-columns:minmax(0,1fr);gap:36px}}

/* closing CTA */
.closing{background:radial-gradient(700px 400px at 90% 0,#dbe7ff 0,transparent 70%),linear-gradient(180deg,#f4f8ff,#eef4ff);color:var(--ink);text-align:center;border-top:1px solid var(--line)}
.closing h2{max-width:16em;margin:auto}.closing p{color:var(--sl);margin:20px auto 36px;max-width:34em;font-size:19px}
.closing .cta{display:flex;flex-wrap:wrap;gap:14px;justify-content:center}

/* service + inner pages */
.grid3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1px;background:var(--line);border:1px solid var(--line);border-radius:18px;overflow:hidden;margin-top:56px}
.grid3>div{background:var(--card);padding:34px}.grid3 svg{width:28px;height:28px;color:var(--blue);margin-bottom:18px}.grid3 p{color:var(--sl);margin-top:10px;font-size:16px}
@media(max-width:1000px){.grid3{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:600px){.grid3{grid-template-columns:minmax(0,1fr)}}
.panel{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:40px clamp(32px,6vw,80px);padding:clamp(30px,5vw,60px);border-radius:24px;background:var(--soft);border:1px solid var(--line)}
.panel .k{font-size:15px;font-weight:600;color:var(--link);margin-bottom:12px}.panel>div:first-child p{color:var(--sl);margin:14px 0 28px}
.panel .cols{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:28px 40px}.panel h3{font-size:17px;margin-bottom:12px}
.panel ul{margin:0;padding:0;list-style:none;display:grid;gap:10px;font-size:16px}.panel li{padding-left:18px;position:relative;color:var(--sl)}.panel li::before{content:"";position:absolute;left:0;top:.6em;width:7px;height:7px;border-radius:50%;background:var(--blue)}
@media(max-width:860px){.panel{grid-template-columns:minmax(0,1fr)}}@media(max-width:520px){.panel .cols{grid-template-columns:minmax(0,1fr)}}
.qlist{display:grid;gap:28px}.qlist .panel{background:var(--card);scroll-margin-top:96px}
.faq{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:40px clamp(32px,6vw,80px)}
details{border-bottom:1px solid var(--line)}details:first-child{border-top:1px solid var(--line)}
summary{display:flex;justify-content:space-between;gap:24px;align-items:center;min-height:72px;padding-block:14px;cursor:pointer;font-weight:600;font-size:18px;list-style:none}summary::-webkit-details-marker{display:none}
summary::after{content:"";flex:none;width:10px;height:10px;border:solid var(--sl);border-width:0 2px 2px 0;transform:rotate(45deg);transition:transform .2s;margin-right:6px}details[open] summary::after{transform:rotate(225deg)}
details p{color:var(--sl);padding-bottom:24px;max-width:42em}
@media(max-width:860px){.faq{grid-template-columns:minmax(0,1fr)}}
.rel{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-top:40px}
.rel a{display:flex;flex-direction:column;gap:14px;padding:24px;border:1px solid var(--line);border-radius:14px;text-decoration:none;font-weight:600;line-height:1.3}.rel a:hover{border-color:var(--blue)}.rel svg{width:28px;height:28px;color:var(--blue)}
@media(max-width:1000px){.rel{grid-template-columns:repeat(2,minmax(0,1fr))}}
.soft{background:var(--soft)}
.models{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px;margin-top:48px}
.models>div{padding:36px;border:1px solid var(--line);border-radius:18px;background:var(--card)}.models .k{font-size:14px;font-weight:600;color:var(--link)}.models h3{margin:10px 0}.models>div>p{color:var(--sl)}
.models ul{margin:22px 0 0;padding:0;list-style:none;display:grid;gap:10px;font-size:16px}.models li{padding-left:18px;position:relative}.models li::before{content:"";position:absolute;left:0;top:.6em;width:7px;height:7px;border-radius:50%;background:var(--blue)}
.gov{list-style:none;padding:0;margin:56px 0 0;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:28px}.gov li{border-top:2px solid var(--blue);padding-top:16px}.gov b{display:block;font-weight:600}.gov span{color:var(--sl);font-size:15px}
.certs{display:flex;flex-wrap:wrap;gap:10px;margin:36px 0 0;padding:0;list-style:none}.certs li{padding:10px 16px;border:1px solid var(--line);border-radius:999px;font-weight:500;font-size:15px}
@media(max-width:1000px){.gov{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:760px){.models{grid-template-columns:minmax(0,1fr)}}

/* contact */
.ct{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:48px clamp(32px,6vw,96px)}
.ct>div p{color:var(--sl);margin:16px 0}.ct>div a{color:var(--link);font-weight:600}
form{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px;padding:clamp(24px,4vw,44px);border:1px solid var(--line);border-radius:20px;background:var(--card)}
form>*{grid-column:1/-1}.h{grid-column:auto}label{display:block;font-weight:600;font-size:15px}label span{font-weight:400;color:var(--sl)}
input,select,textarea{display:block;width:100%;min-height:52px;margin-top:8px;padding:12px 14px;border:1px solid var(--line);border-radius:10px;background:var(--bg);color:var(--ink);font:16px/1.5 Geist,system-ui,sans-serif}
input:focus,select:focus,textarea:focus{border-color:var(--blue);outline:3px solid color-mix(in srgb,var(--blue) 25%,transparent);outline-offset:0}
textarea{min-height:150px;resize:vertical}[aria-invalid=true]{border-color:#d4483b}
.trap{position:absolute;left:-9999px}#status{font-weight:600}#status:empty{display:none}#status a{color:var(--link)}
form .btn{justify-self:start}
@media(max-width:860px){.ct{grid-template-columns:minmax(0,1fr)}}@media(max-width:520px){.h{grid-column:1/-1}form .btn{justify-self:stretch}}

/* footer */
footer{background:#f6f8fb;border-top:1px solid var(--line);color:var(--sl);padding-block:72px 36px;font-size:15px}
footer .cols{display:grid;grid-template-columns:minmax(0,2fr) repeat(3,minmax(0,1fr));gap:36px 48px}
footer h3{color:var(--ink);font-size:15px;font-weight:600;margin-bottom:14px}footer a{color:var(--sl);text-decoration:none;display:flex;align-items:center;min-height:34px}footer a:hover{color:var(--ink)}
footer .cols>div:first-child p{margin-top:18px;max-width:22em}
footer .legal{margin-top:56px;padding-top:24px;border-top:1px solid var(--line);display:flex;flex-wrap:wrap;gap:8px 32px;justify-content:space-between;font-size:13.5px;color:var(--sl)}
@media(max-width:860px){footer .cols{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:520px){footer .cols{grid-template-columns:minmax(0,1fr)}}
'''

# ------------------------------------------------------------------ icons and illustrations
def ic(d):
    return f'<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'

ICON = {
 'shield': ic('<path d="M16 3l11 4v8c0 7.5-4.8 12-11 14-6.2-2-11-6.5-11-14V7z"/><path d="M11 16l3.5 3.5L21 13"/>'),
 'cloud': ic('<path d="M9 25h15a6 6 0 0 0 .6-12A9 9 0 0 0 7.2 15 5 5 0 0 0 9 25z"/><path d="M16 22v-8M12.5 17.5L16 14l3.5 3.5"/>'),
 'gauge': ic('<path d="M5 22a11 11 0 1 1 22 0"/><path d="M16 22l6-7"/><circle cx="16" cy="22" r="1.6"/><path d="M5 27h22"/>'),
 'board': ic('<rect x="4" y="5" width="24" height="22" rx="3"/><path d="M12 5v22M20 5v22"/><path d="M7 10h2M15 10h2M15 15h2M23 10h2"/>'),
 'web': ic('<rect x="3" y="6" width="26" height="20" rx="3"/><path d="M3 11h26M7 8.5h.01M10 8.5h.01"/><path d="M8 16h8M8 20h5M20 15h5v6h-5z"/>'),
 'key': ic('<circle cx="11" cy="16" r="5"/><path d="M16 16h12M24 16v4M28 16v3"/>'),
 'lock': ic('<rect x="7" y="14" width="18" height="13" rx="2.5"/><path d="M11 14v-4a5 5 0 0 1 10 0v4M16 19v3"/>'),
 'device': ic('<rect x="4" y="7" width="18" height="13" rx="2"/><path d="M2 24h22"/><rect x="23" y="11" width="7" height="13" rx="1.5"/>'),
 'data': ic('<ellipse cx="16" cy="8" rx="10" ry="4"/><path d="M6 8v8c0 2.2 4.5 4 10 4s10-1.8 10-4V8M6 16v8c0 2.2 4.5 4 10 4s10-1.8 10-4v-8"/>'),
 'map': ic('<path d="M4 8l8-3 8 3 8-3v19l-8 3-8-3-8 3z"/><path d="M12 5v19M20 8v19"/>'),
 'flow': ic('<rect x="3" y="5" width="9" height="7" rx="1.5"/><rect x="20" y="5" width="9" height="7" rx="1.5"/><rect x="11.5" y="21" width="9" height="7" rx="1.5"/><path d="M7.5 12v4h17v-4M16 16v5"/>'),
 'people': ic('<circle cx="11" cy="11" r="4"/><circle cx="22" cy="12" r="3"/><path d="M3 26a8 8 0 0 1 16 0M19 21.5a6 6 0 0 1 10 4.5"/>'),
 'spark': ic('<path d="M16 4l2.6 7.4L26 14l-7.4 2.6L16 24l-2.6-7.4L6 14l7.4-2.6z"/><path d="M25 22l1 3 3 1-3 1-1 3-1-3-3-1 3-1z"/>'),
 'chart': ic('<path d="M4 27h24"/><rect x="6" y="16" width="4" height="8"/><rect x="14" y="10" width="4" height="14"/><rect x="22" y="5" width="4" height="19"/>'),
 'check': ic('<circle cx="16" cy="16" r="12"/><path d="M11 16.5l3.5 3.5L21 13"/>'),
 'compass': ic('<circle cx="16" cy="16" r="12"/><path d="M20.5 11.5l-2.8 6.2-6.2 2.8 2.8-6.2z"/>'),
 'scale': ic('<path d="M16 4v24M8 28h16M6 9h20"/><path d="M6 9l-4 9a4 4 0 0 0 8 0zM26 9l-4 9a4 4 0 0 0 8 0z"/>'),
 'handshake': ic('<path d="M3 14l6-6 5 3 4-2 5 2 6 6"/><path d="M9 8l-6 6 9 9 3-3M23 9l6 5-8 8"/><path d="M14 17l3 3M17 14l4 4"/>'),
}
SVC_ICON = {'cloud-security': 'shield', 'microsoft-cloud-adoption': 'cloud', 'licence-cost-review': 'gauge', 'atlassian-cloud': 'board', 'website-design': 'web'}
INC_ICONS = {'cloud-security': ['key', 'lock', 'data', 'device', 'people', 'map'],
             'microsoft-cloud-adoption': ['cloud', 'map', 'data', 'flow', 'key', 'people'],
             'licence-cost-review': ['gauge', 'chart', 'check', 'data', 'scale', 'compass'],
             'atlassian-cloud': ['compass', 'flow', 'cloud', 'key', 'spark', 'people'],
             'website-design': ['web', 'map', 'cloud', 'data', 'compass', 'check']}

LOGO = '<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="7" fill="#0b1f3a"/><g fill="#fff"><rect x="7" y="7" width="5" height="5" rx="1"/><rect x="13.5" y="7" width="5" height="5" rx="1"/><rect x="20" y="7" width="5" height="5" rx="1"/><rect x="7" y="13.5" width="5" height="5" rx="1"/><rect x="7" y="20" width="5" height="5" rx="1"/><rect x="13.5" y="20" width="5" height="5" rx="1"/></g><rect x="20" y="20" width="5" height="5" rx="1" fill="#ffd84a"/><rect x="13.5" y="13.5" width="5" height="5" rx="1" fill="#2f6fed"/></svg>'
FAVICON = '<link rel="icon" href="data:image/svg+xml,' + LOGO.replace(' aria-hidden="true"', ' xmlns="http://www.w3.org/2000/svg"').replace('#', '%23').replace('"', "'").replace('<', '%3C').replace('>', '%3E') + '">'

F = 'font-family="Geist,Segoe UI,sans-serif"'

def hero_art():
    nodes = [(110, 110, 'Microsoft 365'), (110, 250, 'Azure'), (110, 390, 'Intune'), (490, 110, 'Jira'), (490, 250, 'Confluence'), (490, 390, 'Service desk')]
    s = f'<svg class="art" viewBox="0 0 600 500" role="img" aria-label="Illustration: Microsoft 365, Azure and Intune on the left and Jira, Confluence and a service desk on the right, each connected to a central shield for identity and access.">'
    s += '<defs><radialGradient id="hg" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#2f6fed" stop-opacity=".16"/><stop offset="1" stop-color="#2f6fed" stop-opacity="0"/></radialGradient>'
    s += '<pattern id="hgd" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0v24" fill="none" stroke="#0b1f3a" stroke-opacity=".05"/></pattern></defs>'
    s += '<rect width="600" height="500" fill="url(#hgd)"/><circle cx="300" cy="250" r="190" fill="url(#hg)"/>'
    for r in (150, 110):
        s += f'<circle cx="300" cy="250" r="{r}" fill="none" stroke="#2f6fed" stroke-opacity=".3" stroke-dasharray="3 7"/>'
    for x, y, t in nodes:
        ex = 262 if x < 300 else 338
        s += f'<path d="M{x + (70 if x < 300 else -70)} {y}C{(x + 300) / 2} {y} {(x + 300) / 2} 250 {ex} 250" fill="none" stroke="#2f6fed" stroke-opacity=".45" stroke-width="1.5"/>'
    for x, y, t in nodes:
        s += f'<g transform="translate({x - 80},{y - 26})"><rect width="160" height="52" rx="12" fill="#fff" stroke="#d3deef" style="filter:drop-shadow(0 8px 16px rgba(11,31,58,.08))"/><circle cx="24" cy="26" r="6" fill="{"#2f6fed" if x < 300 else "#f2b705"}"/><text x="40" y="31" {F} font-size="15" font-weight="600" fill="#0f172a">{t}</text></g>'
    s += '<path d="M300 182l58 22v50c0 40-25 62-58 75-33-13-58-35-58-75v-50z" fill="#2f6fed" stroke="#1f5fd6" stroke-width="2"/>'
    s += '<path d="M287 250v-10a13 13 0 0 1 26 0v10" fill="none" stroke="#fff" stroke-width="4"/><rect x="280" y="248" width="40" height="32" rx="6" fill="#fff"/><circle cx="300" cy="262" r="4" fill="#2f6fed"/>'
    s += f'<text x="300" y="365" text-anchor="middle" {F} font-size="15" font-weight="600" fill="#0f172a">Identity and access</text><text x="300" y="385" text-anchor="middle" {F} font-size="13" fill="#566173">Zero Trust at the centre</text></svg>'
    return s

def win(title, body, w=520, h=360):
    return (f'<svg viewBox="0 0 {w} {h}" aria-hidden="true"><rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="14" fill="#fff" stroke="#dbe3ee"/>'
            f'<path d="M1 46h{w - 2}" stroke="#e8edf4"/><circle cx="24" cy="23" r="5" fill="#e3e8ef"/><circle cx="40" cy="23" r="5" fill="#e3e8ef"/><circle cx="56" cy="23" r="5" fill="#e3e8ef"/>'
            f'<text x="80" y="28" {F} font-size="14" font-weight="600" fill="#0f172a">{title}</text>{body}</svg>')

def pill(x, y, t, c):
    col = {'g': ('#e3f6ec', '#167a47'), 'a': ('#fff4d6', '#8a6100'), 'b': ('#e6efff', '#1f5fd6')}[c]
    return f'<rect x="{x}" y="{y}" width="{len(t) * 7.2 + 20}" height="24" rx="12" fill="{col[0]}"/><text x="{x + 10}" y="{y + 16.5}" {F} font-size="12" font-weight="600" fill="{col[1]}">{t}</text>'

def mock_security():
    b = '<circle cx="110" cy="160" r="56" fill="none" stroke="#e8edf4" stroke-width="14"/><circle cx="110" cy="160" r="56" fill="none" stroke="#2f6fed" stroke-width="14" stroke-dasharray="270 352" stroke-linecap="round" transform="rotate(-90 110 160)"/>'
    b += f'<text x="110" y="166" text-anchor="middle" {F} font-size="15" font-weight="600" fill="#0f172a">Posture</text>'
    rows = [('MFA for all users', 'Enforced', 'g'), ('Conditional Access', 'Enforced', 'g'), ('Privileged roles', 'Review', 'a'), ('Data loss prevention', 'Pilot', 'b')]
    for i, (t, p, c) in enumerate(rows):
        y = 84 + i * 44
        b += f'<text x="210" y="{y + 16}" {F} font-size="13.5" fill="#334155">{t}</text>' + pill(410, y, p, c)
        if i < 3: b += f'<path d="M210 {y + 32}h290" stroke="#eef2f7"/>'
    b += '<rect x="24" y="270" width="472" height="66" rx="10" fill="#f5f8fc"/>'
    b += f'<text x="44" y="298" {F} font-size="13" font-weight="600" fill="#0f172a">Next recommended change</text><text x="44" y="318" {F} font-size="12.5" fill="#64748b">Block legacy sign-in for all users</text>' + pill(390, 290, 'Planned', 'b')
    return win('Security posture', b)

def mock_migration():
    rows = [('Discovery', 30, 90, 'g'), ('Pilot group', 110, 70, 'g'), ('Wave 1', 170, 110, 'b'), ('Wave 2', 270, 110, 'n'), ('Hypercare', 370, 110, 'n')]
    b = ''.join(f'<text x="{150 + i * 64}" y="72" {F} font-size="11.5" fill="#94a3b8">{m}</text>' for i, m in enumerate(['Plan', 'Pilot', 'Move', 'Move', 'Adopt']))
    for i, (t, x, w, c) in enumerate(rows):
        y = 92 + i * 42
        fill = {'g': '#2f6fed', 'b': '#7fa8ff', 'n': '#dbe5f5'}[c]
        b += f'<text x="24" y="{y + 18}" {F} font-size="13.5" fill="#334155">{t}</text><rect x="{110 + x}" y="{y + 4}" width="{w}" height="20" rx="10" fill="{fill}"/>'
        if c == 'g': b += f'<circle cx="{110 + x + w - 10}" cy="{y + 14}" r="6" fill="#fff"/><path d="M{110 + x + w - 13} {y + 14}l2 2 4-4" stroke="#2f6fed" stroke-width="2" fill="none"/>'
    b += '<path d="M310 80v220" stroke="#ffd84a" stroke-width="2" stroke-dasharray="4 4"/>' + f'<text x="316" y="314" {F} font-size="11.5" font-weight="600" fill="#8a6100">Today</text>'
    return win('Migration plan', b)

def mock_atlassian():
    cols = [('To do', ['Map Marketplace apps', 'Plan SSO with Entra ID']), ('In progress', ['Test migration', 'Rovo agent pilot']), ('Done', ['Readiness review', 'User clean-up'])]
    b = ''
    for i, (t, cards) in enumerate(cols):
        x = 20 + i * 164
        b += f'<rect x="{x}" y="62" width="152" height="276" rx="10" fill="#f5f8fc"/><text x="{x + 14}" y="86" {F} font-size="12.5" font-weight="600" fill="#64748b">{t}</text>'
        for j, c in enumerate(cards):
            y = 100 + j * 76
            b += f'<rect x="{x + 10}" y="{y}" width="132" height="64" rx="8" fill="#fff" stroke="#e3e8ef"/><text x="{x + 22}" y="{y + 26}" {F} font-size="12" font-weight="600" fill="#0f172a">{c}</text><rect x="{x + 22}" y="{y + 40}" width="{40 + j * 18}" height="8" rx="4" fill="{"#ffd84a" if "Rovo" in c else "#dbe5f5"}"/>'
    b += '<g transform="translate(300 270)"><rect width="190" height="52" rx="26" fill="#0b1f3a"/><path d="M28 14l3 7 7 3-7 3-3 7-3-7-7-3 7-3z" fill="#ffd84a"/>' + f'<text x="48" y="31" {F} font-size="13" font-weight="600" fill="#fff">AI agent suggestions</text></g>'
    return win('Cloud migration board', b)

def mock_cost():
    rows = [('E5', 84, 70), ('E3', 120, 92), ('Business Premium', 66, 60), ('Visio and Project', 40, 14)]
    b = f'<rect x="300" y="64" width="12" height="12" rx="3" fill="#dbe5f5"/><text x="318" y="75" {F} font-size="11.5" fill="#64748b">Assigned</text><rect x="390" y="64" width="12" height="12" rx="3" fill="#2f6fed"/><text x="408" y="75" {F} font-size="11.5" fill="#64748b">Active</text>'
    for i, (t, a, u) in enumerate(rows):
        y = 100 + i * 46
        b += f'<text x="24" y="{y + 14}" {F} font-size="13.5" fill="#334155">{t}</text><rect x="170" y="{y}" width="{a * 2.6}" height="10" rx="5" fill="#dbe5f5"/><rect x="170" y="{y + 14}" width="{u * 2.6}" height="10" rx="5" fill="#2f6fed"/>'
    b += '<rect x="24" y="290" width="472" height="48" rx="10" fill="#fff8e1"/>' + f'<text x="44" y="319" {F} font-size="13" font-weight="600" fill="#8a6100">Unused seats found. Recommendation ready.</text>'
    return win('Licence usage', b)

def mock_web():
    b = ('<rect x="24" y="66" width="472" height="150" rx="10" fill="#0b1f3a"/><rect x="48" y="96" width="210" height="14" rx="7" fill="#fff"/><rect x="48" y="120" width="160" height="14" rx="7" fill="#fff"/>'
         '<rect x="48" y="146" width="180" height="8" rx="4" fill="#7f93b0"/><rect x="48" y="174" width="92" height="26" rx="13" fill="#2f6fed"/><circle cx="410" cy="140" r="44" fill="#2f6fed" opacity=".5"/><circle cx="380" cy="120" r="20" fill="#ffd84a"/>'
         + ''.join(f'<rect x="{24 + i * 162}" y="232" width="148" height="104" rx="10" fill="#f5f8fc" stroke="#e3e8ef"/><rect x="{40 + i * 162}" y="252" width="28" height="28" rx="7" fill="#dbe5f5"/><rect x="{40 + i * 162}" y="294" width="96" height="8" rx="4" fill="#cbd5e1"/><rect x="{40 + i * 162}" y="310" width="70" height="8" rx="4" fill="#e2e8f0"/>' for i in range(3))
         + '<g transform="translate(410 200)"><rect width="84" height="136" rx="14" fill="#fff" stroke="#0b1f3a" stroke-width="3"/><rect x="10" y="18" width="64" height="40" rx="6" fill="#0b1f3a"/><rect x="10" y="66" width="50" height="7" rx="3" fill="#cbd5e1"/><rect x="10" y="80" width="40" height="7" rx="3" fill="#e2e8f0"/><rect x="10" y="100" width="44" height="18" rx="9" fill="#2f6fed"/></g>')
    return win('yourcompany.com', b)

MOCK = {'cloud-security': mock_security, 'microsoft-cloud-adoption': mock_migration, 'licence-cost-review': mock_cost, 'atlassian-cloud': mock_atlassian, 'website-design': mock_web}

# ------------------------------------------------------------------ shared page parts
def head(title, desc, search, p):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="{e(search)}">
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
{FAVICON}
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="{p}css/site.css">
</head>
<body>
'''

def header(p, cur=''):
    items = [('Services', f'{p}index.html#services', 'services'), ('Quick checks', f'{p}quick-checks.html', 'quick'), ('Websites', f'{p}services/website-design.html', 'web'), ('About', f'{p}about.html', 'about')]
    links = ''.join(f'<a href="{h}"{" aria-current=\"page\"" if k == cur else ""}>{t}</a>' for t, h, k in items)
    return f'''<header class="top"><div class="in">
<a class="brand" href="{p}index.html">{LOGO}<span><b>DelveGrid</b><small>Cloud Solutions</small></span></a>
<nav class="menu" id="menu" aria-label="Main">{links}</nav>
<a class="btn" href="{p}contact.html">Contact us</a>
<button class="mtog" type="button" aria-expanded="false" aria-controls="menu">Menu</button>
</div></header>
'''

def closing(p, pick=''):
    dp = f' data-pick="{pick}"' if pick else ''
    return f'''<section class="closing"><div class="in">
<h2>Ready to move forward with confidence?</h2>
<p>Tell us where you are today. We’ll suggest a clear first step.</p>
<div class="cta"><a class="btn w" href="{p}contact.html"{dp}>Talk to an expert</a><a class="btn o" href="{p}quick-checks.html">Start with a quick check</a></div>
</div></section>
'''

def footer(p):
    svc = ''.join(f'<a href="{p}services/{s["slug"]}.html">{s["title"]}</a>' for s in SERVICES)
    qc = ''.join(f'<a href="{p}quick-checks.html#{q["id"]}">{q["title"]}</a>' for q in QUICK[:4])
    return f'''<footer><div class="in"><div class="cols">
<div><a class="brand" href="{p}index.html">{LOGO}<span><b>DelveGrid</b><small>Cloud Solutions</small></span></a><p>Secure cloud adoption for Microsoft and Atlassian customers.</p></div>
<div><h3>Services</h3>{svc}</div>
<div><h3>Quick checks</h3>{qc}</div>
<div><h3>Company</h3><a href="{p}about.html">About us</a><a href="{p}about.html#engagement">How we engage</a><a href="{p}contact.html">Contact</a><a href="mailto:hello@delvegrid.com">hello@delvegrid.com</a></div>
</div>
<div class="legal"><span>© <span id="yr">2026</span> DelveGrid Cloud Solutions</span><span>Independent consultancy, not affiliated with or endorsed by Microsoft or Atlassian. Product names are trademarks of their respective owners.</span></div>
</div></footer>
'''

HOT_FILE = os.path.join(ROOT, 'src/preview-restore.html')
HOT = open(HOT_FILE).read().strip() if os.path.exists(HOT_FILE) else ''

def tail(p):
    return f'<script src="{p}js/site.js"></script>\n{HOT}\n</body>\n</html>\n'

def faq_block(items, heading, sub=''):
    det = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items)
    return f'<section id="faq"><div class="in faq"><div><h2>{heading}</h2>{f"<p class=lead>{sub}</p>" if sub else ""}</div><div>{det}</div></div></section>\n'

def phero(p, crumb, h1, intro, cta, art='', solo=False, pick=''):
    dp = f' data-pick="{pick}"' if pick else ''
    right = f'<div>{art}</div>' if art else ''
    return f'''<div class="hero phero{" solo" if solo else ""}"><div class="in">
<div><div class="crumb">{crumb}</div><h1>{h1}</h1><p>{intro}</p><div class="cta"><a class="btn w" href="{p}contact.html"{dp}>{cta}</a></div></div>
{right}
</div></div>
'''

# ------------------------------------------------------------------ pages
FIGS = [('20+', 'years delivering enterprise cloud migration, security and adoption programmes'),
        ('120,000', 'users moved to Microsoft 365 in a single migration programme'),
        ('10', 'enterprises guided through Atlassian AI adoption, from pilot to production')]
PLATFORMS = ['Microsoft 365', 'Azure', 'Entra ID', 'Intune', 'Jira', 'Confluence']

def home():
    by = {s['slug']: s for s in SERVICES}
    pillars = [('shield', 'Secure', 'Protect identity, devices and data across Microsoft 365 and Azure.', 'cloud-security'),
               ('cloud', 'Modernise', 'Move to Microsoft 365, Azure and Atlassian Cloud without disruption.', 'microsoft-cloud-adoption'),
               ('gauge', 'Optimise', 'Pay only for what you use, and use what you pay for.', 'licence-cost-review')]
    pil = ''.join(f'<a href="services/{s}.html">{ICON[i]}<h3>{t}</h3><p>{d}</p><span class="arrow">Learn more</span></a>' for i, t, d, s in pillars)
    feats = [('cloud-security', 'Microsoft cloud security', 'Security that doesn’t slow people down',
              'Strong identity, device and data controls, designed for your licences and rolled out in stages.',
              ['Zero Trust identity and access', 'Data protection with Microsoft Purview', 'Devices managed with Intune and Defender']),
             ('microsoft-cloud-adoption', 'Microsoft 365 and Azure', 'Migrations without the disruption',
              'Every move is planned in waves, piloted first and backed by a rollback plan.',
              ['Microsoft 365 and Teams migration', 'Azure landing zones and infrastructure', 'Application modernisation']),
             ('atlassian-cloud', 'Atlassian Cloud and AI', 'Get more from Jira and Confluence',
              'Move to Atlassian Cloud with confidence, then put AI to work where it helps your teams.',
              ['Data Center to Cloud migration', 'Marketplace apps and integrations', 'Rovo and AI adoption'])]
    frows = ''.join(f'''<div class="feat{" rev" if n % 2 else ""}"><div><div class="k">{k}</div><h2>{h}</h2><p>{d}</p><ul>{"".join(f"<li>{x}</li>" for x in li)}</ul><a class="arrow" href="services/{s}.html">Explore {by[s]["title"]}</a></div><div class="shot">{MOCK[s]()}</div></div>''' for n, (s, k, h, d, li) in enumerate(feats))
    figs = ''.join(f'<p><b>{a}</b><span>{b}</span></p>' for a, b in FIGS)
    qrow = ''.join(f'<a href="quick-checks.html#{q["id"]}"><i>Quick check</i><b>{q["title"]}</b><span>{q["short"]}</span><span class="arrow">See details</span></a>' for q in QUICK)
    why = [('compass', 'Independent advice', 'We don’t resell licences, so our recommendations serve your goals, not a quota.'),
           ('handshake', 'Enterprise discipline', 'Programme governance proven on large global migrations, sized for your team.'),
           ('lock', 'Secure by default', 'Read-only access for every review, and security designed into every change.')]
    whys = ''.join(f'<div>{ICON[i]}<h3>{t}</h3><p>{d}</p></div>' for i, t, d in why)
    body = f'''<div class="hero"><div class="in">
<div><h1>Cloud adoption, secured.</h1><p>DelveGrid helps organisations move to Microsoft and Atlassian cloud, protect what matters, and get full value from every licence.</p>
<div class="cta"><a class="btn w" href="contact.html">Talk to an expert</a><a class="btn o" href="#services">Explore services</a></div></div>
<div>{hero_art()}</div>
</div>
<div class="plat"><div class="in"><span>Platforms we work with</span>{"".join(f"<b>{x}</b>" for x in PLATFORMS)}</div></div></div>
<section id="services"><div class="in">
<p class="state">Cloud done right is secure, adopted and cost-effective. <em>We bring enterprise delivery discipline to all three.</em></p>
<div class="pillars">{pil}</div>
</div></section>
<section class="soft"><div class="in">{frows}</div></section>
<section class="dark stats"><div class="in"><h2>Experience you can build on</h2><div>{figs}</div><small>Delivery experience behind DelveGrid, from programmes run at Microsoft and Atlassian.</small></div></section>
<section><div class="in">
<div class="qhead"><div><h2>Start small with a quick check</h2><p class="lead">Read-only reviews that show where you stand, with clear advice on what to change.</p></div><a class="btn o" href="quick-checks.html">All quick checks</a></div>
<div class="qrow">{qrow}</div>
</div></section>
<section style="padding-top:0"><div class="in"><div class="webc"><div><div class="feat"><div class="k" style="margin:0">Website design</div></div><h2>A website that works as hard as you do</h2><p>Fast, professional websites for growing businesses, with your domain, hosting and business email set up for you.</p><a class="btn" href="services/website-design.html">Explore website design</a></div><div>{mock_web()}</div></div></div></section>
<section class="soft"><div class="in"><h2>Why DelveGrid</h2><div class="why">{whys}</div>
<div class="engage"><p>Fixed-fee and time-and-materials engagements, run with full programme governance.</p><a class="arrow" href="about.html#engagement">How we engage</a></div></div></section>
'''
    return (head('DelveGrid Cloud Solutions | Secure cloud adoption for Microsoft and Atlassian',
                 'DelveGrid helps organisations move to Microsoft and Atlassian cloud securely: security, migration, licence optimisation and adoption.',
                 'Home page of DelveGrid Cloud Solutions, a cloud services consultancy for Microsoft 365, Azure and Atlassian Cloud. A navy hero with a connected-platforms illustration, three service pillars, product-style feature rows, a dark experience band, quick check cards, a website design callout and a closing call to action. Enterprise style in navy, white and blue.', '')
            + header('', 'services') + body + closing('') + footer('') + tail(''))

def service(s):
    p = '../'
    icons = INC_ICONS[s['slug']]
    grid = ''.join(f'<div>{ICON[icons[i]]}<h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(s['included']))
    st = s['start']
    cols = ''.join(f'<div><h3>{h}</h3><ul>{"".join(f"<li>{x}</li>" for x in items)}</ul></div>' for h, items in st['lists'])
    rel = ''.join(f'<a href="{o["slug"]}.html">{ICON[SVC_ICON[o["slug"]]]}{o["title"]}<span class="arrow">Learn more</span></a>' for o in SERVICES if o is not s)
    body = (phero(p, f'<a href="../index.html">Home</a> / <a href="../index.html#services">Services</a> / {s["title"]}', s['h1'], s['intro'], 'Talk to an expert', f'<div class="shot" style="background:none;border:0;padding:0">{MOCK[s["slug"]]()}</div>', pick=s['form'])
            + f'''<section><div class="in"><h2>What we deliver</h2><p class="lead">{s["included_lead"]}</p><div class="grid3">{grid}</div></div></section>
<section style="padding-top:0"><div class="in"><div class="panel"><div><div class="k">{st["tag"]}</div><h2>{st["title"]}</h2><p>{st["for"]}</p><a class="btn" href="../contact.html" data-pick="{s["form"]}">{st["cta"]}</a></div><div class="cols">{cols}</div></div></div></section>
''' + faq_block(s['faq'], 'Common questions') + f'<section class="soft"><div class="in"><h2>Explore other services</h2><div class="rel">{rel}</div></div></section>\n')
    return (head(f'{s["title"]} | DelveGrid Cloud Solutions', s['intro'],
                 f'Service page for {s["title"]} at DelveGrid Cloud Solutions: a navy hero with a product-style illustration, what is delivered, how to start, common questions and related services.', p)
            + header(p, 'web' if s.get('minor') else 'services') + body + closing(p, s['form']) + footer(p) + tail(p))

def quick():
    items = ''.join(f'''<article id="{q["id"]}" class="panel"><div><div class="k">Quick check</div><h2>{q["title"]}</h2><p>{q["intro"]}</p><a class="btn" href="contact.html" data-pick="Quick check">Request this check</a></div>
<div class="cols"><div><h3>What we look at</h3><ul>{"".join(f"<li>{x}</li>" for x in q["look"])}</ul></div><div><h3>What you get</h3><ul>{"".join(f"<li>{x}</li>" for x in q["get"])}</ul></div></div></article>''' for q in QUICK)
    body = phero('', '<a href="index.html">Home</a> / Quick checks', 'Quick checks', 'Small, read-only reviews of your Microsoft and Atlassian cloud. Each one shows where you stand today, with clear advice on what to change.', 'Request a quick check', solo=True, pick='Quick check')
    body += f'<section class="soft"><div class="in qlist">{items}</div></section>\n'
    return (head('Quick checks | DelveGrid Cloud Solutions', 'Read-only quick checks for Microsoft 365, Azure and Atlassian Cloud: licence usage, Secure Score, Azure costs and Atlassian seats.',
                 'Quick checks page of DelveGrid Cloud Solutions listing four small read-only reviews, each with what is checked and what the client receives.', '')
            + header('', 'quick') + body + closing('', 'Quick check') + footer('') + tail(''))

def about():
    figs = ''.join(f'<p><b>{a}</b><span>{b}</span></p>' for a, b in FIGS)
    gov = [('Weekly status', 'Progress, risks and next steps'), ('RAID log', 'Risks, assumptions, issues and dependencies'), ('Steering reviews', 'Scope, schedule and budget with your sponsor'), ('Change control', 'Scope changes agreed in writing'), ('Quality gates', 'Pilot checks and sign-off at each stage')]
    body = phero('', '<a href="index.html">Home</a> / About', 'Enterprise experience, sized for your team', 'DelveGrid Cloud Solutions brings two decades of cloud migration, security and adoption delivery for global enterprises, banks and public sector organisations to every engagement.', 'Talk to an expert', solo=True)
    body += f'''<section class="dark stats" style="padding-top:clamp(56px,7vw,96px)"><div class="in"><h2>Track record</h2><div>{figs}</div><small>Delivery experience behind DelveGrid, from programmes run at Microsoft and Atlassian.</small></div></section>
<section id="engagement"><div class="in"><h2>How we engage</h2><p class="lead">Choose the commercial model that fits your scope. Both run with the same programme governance.</p>
<div class="models">
<div><span class="k">Fixed fee</span><h3>When the scope is clear</h3><p>Assessments, quick checks and well-defined migrations.</p><ul><li>Scope, deliverables and acceptance criteria agreed up front</li><li>Billing tied to milestones you sign off</li><li>Changes handled through change requests</li></ul></div>
<div><span class="k">Time and materials</span><h3>When the scope will evolve</h3><p>Adoption programmes, phased rollouts and ongoing support.</p><ul><li>Agreed team, rates and monthly cap</li><li>Backlog prioritised with you at regular reviews</li><li>Effort and burn reported every week</li></ul></div>
</div>
<ul class="gov">{"".join(f"<li><b>{t}</b><span>{d}</span></li>" for t, d in gov)}</ul>
</div></section>
<section class="soft"><div class="in"><h2>Certifications</h2><p class="lead">Microsoft, Atlassian and programme management credentials behind our delivery.</p><ul class="certs">{"".join(f"<li>{c}</li>" for c in CERTS)}</ul></div></section>
''' + faq_block(HOME_FAQ, 'Common questions')
    return (head('About | DelveGrid Cloud Solutions', 'About DelveGrid Cloud Solutions: track record, engagement models, governance and certifications.',
                 'About page of DelveGrid Cloud Solutions with its track record, fixed-fee and time-and-materials engagement models, governance practices, certifications and common questions.', '')
            + header('', 'about') + body + closing('') + footer('') + tail(''))

def contact():
    opts = ''.join(f'<option>{o}</option>' for o in OPTIONS)
    body = phero('', '<a href="index.html">Home</a> / Contact', 'Let’s talk about your cloud', 'Tell us what you want to achieve. We’ll come back with a clear next step.', 'Email hello@delvegrid.com', solo=True).replace('href="contact.html">Email', 'href="mailto:hello@delvegrid.com">Email')
    body += f'''<section><div class="in ct">
<div><h2>Send us a message</h2><p>A few lines are enough. We reply by email.</p><p>Prefer email? <a href="mailto:hello@delvegrid.com">hello@delvegrid.com</a></p></div>
<form id="form" novalidate>
<label class="h" for="name">Your name<input id="name" name="name" autocomplete="name" required></label>
<label class="h" for="email">Work email<input id="email" name="email" type="email" autocomplete="email" required></label>
<label class="h" for="company">Organisation <span>(optional)</span><input id="company" name="company" autocomplete="organization"></label>
<label class="h" for="service">Interested in<select id="service" name="service">{opts}</select></label>
<label for="message">How can we help?<textarea id="message" name="message" required></textarea></label>
<div class="trap" aria-hidden="true"><label>Leave this empty<input type="checkbox" name="botcheck" id="botcheck" tabindex="-1"></label></div>
<button class="btn" id="send" type="submit">Send message</button>
<p id="status" role="status"></p>
</form>
</div></section>
'''
    return (head('Contact | DelveGrid Cloud Solutions', 'Contact DelveGrid Cloud Solutions about cloud security, migration, licence reviews, Atlassian Cloud or website design.',
                 'Contact page of DelveGrid Cloud Solutions with an enquiry form and email address.', '')
            + header('') + body + footer('') + tail(''))

# ------------------------------------------------------------------ script
JS = r'''{
/* CONTACT FORM: paste your free access key from web3forms.com between the quotes. */
const ACCESS_KEY = '';
const EMAIL = 'hello@delvegrid.com';
const $ = id => document.getElementById(id);
if ($('yr')) $('yr').textContent = new Date().getFullYear();

/* mobile menu */
const tog = document.querySelector('.mtog');
if (tog) tog.addEventListener('click', () => { const o = $('menu').classList.toggle('open'); tog.setAttribute('aria-expanded', o); });

/* remember which service a visitor asked about, and pick it on the contact page */
document.querySelectorAll('[data-pick]').forEach(l => l.addEventListener('click', () => { try { sessionStorage.setItem('pick', l.dataset.pick); } catch {} }));
if ($('service')) { try { const v = sessionStorage.getItem('pick'); if (v) $('service').value = v; } catch {} }

const say = (text, mail) => {
  $('status').textContent = text;
  if (mail) { const l = document.createElement('a'); l.href = 'mailto:' + EMAIL; l.textContent = EMAIL; $('status').append(' ', l); }
};
if ($('form')) $('form').addEventListener('submit', async ev => {
  ev.preventDefault();
  const bad = [['name', 'Enter your name.'], ['email', 'Enter an email address like name@company.com.'], ['message', 'Add a line about what you need.']]
    .filter(([id]) => { const f = $(id), no = !f.value.trim() || !f.checkValidity(); f.setAttribute('aria-invalid', no); return no; });
  if (bad.length) { say(bad.map(b => b[1]).join(' ')); $(bad[0][0]).focus(); return; }
  if (!ACCESS_KEY) { say('This form isn’t connected yet, so nothing was sent. Please email', true); return; }
  $('send').disabled = true; say('Sending…');
  try {
    const d = new FormData(ev.target);
    d.append('access_key', ACCESS_KEY);
    d.append('subject', 'Website enquiry: ' + $('service').value);
    const r = await fetch('https://api.web3forms.com/submit', {method: 'POST', body: d});
    if (!(await r.json()).success) throw 0;
    ev.target.reset(); say('Message sent. We’ll reply by email.');
  } catch { say('Your message wasn’t sent. Try again, or email', true); }
  $('send').disabled = false;
});
}
'''

# ------------------------------------------------------------------ write
def write(base, path, text):
    f = os.path.join(ROOT, base, path)
    os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, 'w').write(text)

pages = {'index.html': home(), 'quick-checks.html': quick(), 'about.html': about(), 'contact.html': contact(),
         **{f'services/{s["slug"]}.html': service(s) for s in SERVICES}}
for base in ('preview', 'dist'):
    shutil.rmtree(os.path.join(ROOT, base), ignore_errors=True)
    write(base, 'css/site.css', CSS)
    write(base, 'js/site.js', JS)
    for path, text in pages.items():
        if base == 'dist':
            text = re.sub(r'<!--preview-only-->.*?<!--/preview-only-->\n?', '', text, flags=re.S)
            text = re.sub(r'<meta name="claude:search".*?>\n', '', text)
        write(base, path, text)
print('built', len(pages), 'pages')
