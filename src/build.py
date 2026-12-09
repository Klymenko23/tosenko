import os as _os
BASE = _os.path.dirname(_os.path.abspath(__file__)) + "/"
import shutil
import os, re, shutil, sys
sys.path.insert(0, BASE)
import picker
SRC = BASE + "project/"
OUT = BASE + "../public/"
NAMES = {"EcoHub": "index", "EcoAbundance": "dostatok", "EcoExpress": "tayemnytsia", "EcoGift": "rozkryttia-daru",
         "EcoTreasury": "skarbnytsia", "Register": "reyestratsiia", "Cabinet": "kabinet"}
IMG = {"c8f99ef3b9506ae9f7ab3da698595ae7": "krislo.jpg", "12b8f4feb3269ffba4c73ac2a1201c44": "selfie.jpg",
       "f8f3fc00579fa5a01ba6aef0ed5436d9": "mrii.jpg", "e72e26598a09e66c1da7f272bc821811": "noutbuk.jpg", "0a8e66be542508d2c4a9bc72530ba7cc": "pro-mene.jpg", "7a3b1c9e0d2f4e6a8b5c7d9e1f3a5b70": "namaste.jpg", "5e1fc0a7d3b94c2e8f6a1b2c3d4e5f60": "selfie-c.jpg"}
DESC = {"index": "Курси та практики Тетяни Тосенко: жіноча магія достатку, таємниця щасливої жінки, розкриття дару та скарбниця жіночої сили.",
        "dostatok": "Експрес-курс на 21 день: новий рівень мислення та життя в достатку.",
        "tayemnytsia": "Експрес-курс про жіночу силу, мислення багатства та кармічні задачі.",
        "rozkryttia-daru": "13 эфиров с практиками духовного целительства: маятник, глубинные убеждения, тета-состояние. Книга в подарок.",
        "skarbnytsia": "Три пакети практик у закритому Telegram-каналі з доступом на 5 років.",
        "reyestratsiia": "Створіть акаунт, щоб навчатися в особистому кабінеті.",
        "kabinet": "Особистий кабінет учениці."}

if os.path.exists(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT + "img")
if os.path.isdir(BASE + "files"):
    shutil.copytree(BASE + "files", OUT + "f")
for src, dst in [("krislo.jpg", "armchair.jpg"), ("selfie.jpg", "selfie.jpg"), ("mrii.jpg", "dreamy.jpg"), ("noutbuk.jpg", "laptop.jpg"), ("namaste.jpg", "namaste.jpg"), ("selfie-c.jpg", "selfie-c.jpg")]:
    shutil.copy(BASE + "photos/" + dst, OUT + "img/" + src)

FAV = '<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 32 32%22%3E%3Ccircle cx=%2216%22 cy=%2216%22 r=%2216%22 fill=%22%23D62F73%22/%3E%3Cpath d=%22M16 7l2.2 6.8L25 16l-6.8 2.2L16 25l-2.2-6.8L7 16l6.8-2.2z%22 fill=%22%23F2B92A%22/%3E%3C/svg%3E">'

def convert(stem):
    s = open(SRC + stem + ".dc.html").read()
    name = NAMES[stem]
    title = re.search(r"<title>(.*?)</title>", s).group(1)
    helmet = re.search(r"<helmet>(.*?)</helmet>", s, re.S).group(1)
    body = re.search(r"</helmet>(.*?)</x-dc>", s, re.S).group(1)
    for k, v in NAMES.items():
        body = body.replace(k + ".dc.html", v + ".html")
    for k, v in IMG.items():
        body = body.replace("/_blob/" + k, "img/" + v)
    body = body.replace("onClick=", "data-x=").replace("onSubmit=", "data-x=").replace("onInput=", "data-x=")
    return name, title, helmet.strip(), body.strip()

def page(name, title, helmet, body, js=""):
    og = "img/krislo.jpg"
    return f'''<!doctype html>
<html lang="uk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{DESC[name]}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{DESC[name]}">
<meta property="og:image" content="{og}">
<meta name="theme-color" content="#FBF7F4">
{FAV}
<style>[hidden]{{display:none!important}}</style>
{helmet}
</head>
<body>
{body}
{('<script>' + chr(10) + js.strip() + chr(10) + '</script>') if js else ''}
</body>
</html>
'''

# ---------- hub: quiz
name, title, helmet, body = convert("EcoHub")
opts = [("a", "Спробувати без великих вкладень"), ("b", "Повернути собі енергію та радість"), ("c", "Зрозуміти своє призначення"), ("d", "Вернуть энергию через тело")]
buttons = "\n".join(f'<button type="button" class="qopt" data-id="{i}" aria-pressed="false" style="text-align: left; font: inherit; font-weight: 600; cursor: pointer; border-radius: 18px; padding: 16px 20px; min-height: 56px; border: 1.5px solid rgba(42,22,38,0.15); background: #FFFFFF; color: #2A1626; transition: background .2s ease">{l}</button>' for i, l in opts)
body = re.sub(r"<sc-for list=\"\{\{answers\}\}\".*?</sc-for>", buttons, body, flags=re.S)
body = re.sub(r'<sc-if value="\{\{noPick\}\}"[^>]*>(.*?)</sc-if>', r'<div id="qwait">\1</div>', body, flags=re.S)
m = re.search(r'<sc-if value="\{\{picked\}\}"[^>]*>(.*?)</sc-if>', body, re.S)
res = m.group(1)
res = res.replace('<div class="rise"', '<div id="qres" hidden class="rise"', 1)
res = res.replace("background: {{res.bg}}; color: {{res.fg}}", "background: #F7941D; color: #2A1626")
res = res.replace(">{{res.title}}<", ' id="qtitle">' + "<").replace('<span style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: clamp(28px, 3vw, 40px); line-height: 1.08; letter-spacing: -0.02em; max-width: 12em" id="qtitle"><', '<span id="qtitle" style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: clamp(28px, 3vw, 40px); line-height: 1.08; letter-spacing: -0.02em; max-width: 12em"><')
res = res.replace(">{{res.text}}<", ' id="qtext"><')
res = res.replace('<a href="{{res.href}}" style="margin-top: auto; align-self: flex-start; background: {{res.fg}}; color: {{res.bg}};', '<a id="qlink" href="dostatok.html" style="margin-top: auto; align-self: flex-start; background: #2A1626; color: #F7941D;')
body = body[:m.start()] + res + body[m.end():]
body = body.replace('<span style="font-size: 17px; max-width: 26em" id="qtext"><', '<span id="qtext" style="font-size: 17px; max-width: 26em"><')
hub_js = """
var Q = {
a: ['Жіноча магія достатку', '21 день практик у Telegram-боті. 377 ₴, доступ одразу.', 'dostatok.html', '#F7941D', '#2A1626'],
b: ['Таємниця щасливої жінки', 'Экспресс-курс о женской силе и кармических задачах. 550 ₴.', 'tayemnytsia.html', '#D62F73', '#FFFFFF'],
c: ['Целитель. Раскрытие дара', '13 эфиров с практиками духовного целительства. 5 500 ₴ вместо 20 000 ₴, книга в подарок.', 'rozkryttia-daru.html', '#6A3FD0', '#FFFFFF', ['Для лёгкого старта: «Магия женского достатка», 21 утренняя настройка за 377 ₴', 'dostatok.html']],
d: ['Пространство Кундалини', 'Практики кундалини-йоги в Telegram. 30 дней за 2 799 ₴.', 'checkout.html?p=kundalini', '#F2B92A', '#2A1626']
};
var btns = document.querySelectorAll('.qopt');
btns.forEach(function (b) {
b.addEventListener('click', function () {
var r = Q[b.dataset.id];
btns.forEach(function (o) {
var on = o === b;
o.setAttribute('aria-pressed', on ? 'true' : 'false');
o.style.background = on ? Q[o.dataset.id][3] : '#FFFFFF';
o.style.color = on ? Q[o.dataset.id][4] : '#2A1626';
o.style.borderColor = on ? Q[o.dataset.id][3] : 'rgba(42,22,38,0.15)';
});
var box = document.getElementById('qres');
document.getElementById('qwait').hidden = true;
box.hidden = false;
box.style.background = r[3];
box.style.color = r[4];
document.getElementById('qtitle').textContent = r[0];
document.getElementById('qtext').textContent = r[1];
var a = document.getElementById('qlink');
a.href = r[2];
a.style.background = r[4];
a.style.color = r[3];
var x = document.getElementById('qextra');
if (!x) { x = document.createElement('a'); x.id = 'qextra'; x.style.cssText = 'display:block;margin-top:14px;padding:14px 16px;border-radius:16px;background:rgba(255,255,255,.16);color:inherit;font-weight:600;font-size:15px;line-height:1.4;text-decoration:none'; a.parentNode.insertBefore(x, a.nextSibling); }
x.hidden = !r[5];
if (r[5]) { x.textContent = r[5][0] + ' →'; x.href = r[5][1]; }
box.classList.remove('rise'); void box.offsetWidth; box.classList.add('rise');
});
});
"""
assert "{{" not in body, re.findall(r"\{\{[^}]*\}\}", body)
open(OUT + name + ".html", "w").write(page(name, title, helmet, body, hub_js))

# ---------- static pages
name, title, helmet, body = convert("EcoTreasury")
body = re.sub(r'<section id="packs".*?</section>', lambda m: picker.static("b"), body, count=1, flags=re.S)
assert "{{" not in body, re.findall(r"\{\{[^}]*\}\}", body)
open(OUT + name + ".html", "w").write(page(name, title, helmet, body, picker.JS))
for stem in ["EcoAbundance", "EcoGift"]:
    name, title, helmet, body = convert(stem)
    assert "{{" not in body
    open(OUT + name + ".html", "w").write(page(name, title, helmet, body))

# ---------- express: timer
name, title, helmet, body = convert("EcoExpress")
body = body.replace("{{hh}}:{{mm}}:{{ss}}", '<span id="timer">24:00:00</span>')
timer_js = """
var t = document.getElementById('timer');
function tick() {
if (!t) return;
var now = new Date(), end = new Date(now);
end.setHours(24, 0, 0, 0);
var left = Math.max(0, Math.floor((end - now) / 1000));
function p(n) { return String(n).padStart(2, '0'); }
t.textContent = p(Math.floor(left / 3600)) + ':' + p(Math.floor(left % 3600 / 60)) + ':' + p(left % 60);
}
tick();
setInterval(tick, 1000);
"""
assert "{{" not in body
open(OUT + name + ".html", "w").write(page(name, title, helmet, body, timer_js))

# ---------- register
name, title, helmet, body = convert("Register")
body = re.sub(r'<sc-if value="\{\{notDone\}\}"[^>]*>(.*?)</sc-if>', r'<div id="regform">\1</div>', body, flags=re.S)
body = re.sub(r'<sc-if value="\{\{done\}\}"[^>]*>(.*?)</sc-if>', r'<div id="regdone" hidden>\1</div>', body, flags=re.S)
body = body.replace('data-x="{{submit}}"', 'data-submit')
body = body.replace(' data-x="{{setName}}"', ' id="regname"')
body = body.replace("Акаунт створено, {{name}}", 'Акаунт створено, <span id="regwho">ласкаво просимо</span>')
reg_js = """
function done(e) {
if (e) e.preventDefault();
var n = document.getElementById('regname').value.trim();
if (n) document.getElementById('regwho').textContent = n;
document.getElementById('regform').hidden = true;
document.getElementById('regdone').hidden = false;
}
document.querySelector('form').addEventListener('submit', done);
document.querySelectorAll('button[data-submit]').forEach(function (b) { b.addEventListener('click', done); });
"""
assert "{{" not in body, re.findall(r"\{\{[^}]*\}\}", body)
open(OUT + name + ".html", "w").write(page(name, title, helmet, body, reg_js))

# ---------- cabinet
name, title, helmet, body = convert("Cabinet")
body = body.replace("{{greeting}}, Анна", '<span id="greet">Добрий день</span>, Анна')
body = body.replace('box-shadow: inset {{moonShadow}}px 0 0 0 #2A1626, 0 0 30px rgba(246,211,227,0.35); flex-shrink: 0"', 'box-shadow: inset 0px 0 0 0 #2A1626, 0 0 30px rgba(246,211,227,0.35); flex-shrink: 0" id="moon"')
body = body.replace(">{{phase}}<", ' id="phase"><').replace(">{{tip}}<", ' id="tip"><')
body = body.replace('data-x="{{toggle}}" aria-pressed="{{playingAttr}}"', 'id="play" aria-pressed="false"').replace(">{{playLabel}}<", ">Слухати<")
body = body.replace('<span style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 22px; line-height: 1.15" id="phase"><', '<span id="phase" style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 22px; line-height: 1.15"><')
body = body.replace('<span style="color: #E7DEFF" id="tip"><', '<span id="tip" style="color: #E7DEFF"><')
cab_js = """
var now = new Date(), h = now.getHours();
document.getElementById('greet').textContent = h < 5 ? 'Доброї ночі' : h < 12 ? 'Доброго ранку' : h < 18 ? 'Добрий день' : 'Добрий вечір';
var syn = 29.530588853, ref = Date.UTC(2000, 0, 6, 18, 14);
var age = (((now.getTime() - ref) / 86400000) % syn + syn) % syn, f = age / syn;
var P = [
[0.03, 'Молодик', 'Час загадувати бажання та ставити наміри.'],
[0.22, 'Молодий серп', 'Добре починати нове: курс, звичку, практику.'],
[0.28, 'Перша чверть', 'Час діяти й не відкладати.'],
[0.47, 'Зростаючий місяць', 'Енергія прибуває: підтримайте її медитацією.'],
[0.53, 'Повня', 'Пік енергії: вдячність і розкриття.'],
[0.72, 'Спадний місяць', 'Відпускайте зайве й наводьте лад.'],
[0.78, 'Остання чверть', 'Підбийте підсумки й звільніть місце новому.'],
[0.97, 'Старий серп', 'Час відпочинку й тиші перед новим циклом.'],
[1.01, 'Молодик', 'Час загадувати бажання та ставити наміри.']
];
var p = P.find(function (x) { return f < x[0]; });
document.getElementById('phase').textContent = p[1];
document.getElementById('tip').textContent = p[2];
var lit = f <= 0.5 ? f * 2 : (1 - f) * 2;
var sh = Math.round((1 - lit) * 64) * (f <= 0.5 ? 1 : -1);
document.getElementById('moon').style.boxShadow = 'inset ' + sh + 'px 0 0 0 #2A1626, 0 0 30px rgba(246,211,227,0.35)';
var pl = document.getElementById('play');
pl.addEventListener('click', function () {
var on = pl.getAttribute('aria-pressed') !== 'true';
pl.setAttribute('aria-pressed', on ? 'true' : 'false');
pl.textContent = on ? 'Пауза' : 'Слухати';
});
"""
assert "{{" not in body, re.findall(r"\{\{[^}]*\}\}", body)
open(OUT + name + ".html", "w").write(page(name, title, helmet, body, cab_js))

for fn, key in [("dostatok", "dostatok"), ("tayemnytsia", "tayemnytsia")]:
    t = open(OUT + fn + ".html").read()
    t = re.sub(r'<a class="btn" href="#"', '<a class="btn" href="checkout.html?p=' + key + '"', t)
    open(OUT + fn + ".html", "w").write(t)
import subprocess
subprocess.run([sys.executable, BASE + "newpages.py"], check=True)
SCALE_CSS = "<style>body>div>section[style*='background'],body>div>a[style*='display: block; background'],body>div>div[style*='white-space: nowrap'],body>div>div[style*='text-align: center; font-size: 15px']{margin:14px 20px;border-radius:36px;overflow:hidden}body>div>div[style*='text-align: center; font-size: 15px']{border-radius:999px;margin-top:12px}section h1[style*='clamp']{font-size:clamp(32px,4.4vw,60px)!important}section h2[style*='clamp']{font-size:clamp(24px,2.9vw,38px)!important}@media (max-width:960px){body>div>section[style*='background'],body>div>a[style*='display: block; background'],body>div>div[style*='white-space: nowrap']{margin:10px 10px;border-radius:26px}body>div[style*='font-size: 17px']{font-size:16px!important}section h1[style*='clamp']{font-size:31px!important}section h2[style*='clamp']{font-size:24px!important}.w{padding-left:18px!important;padding-right:18px!important}}</style>"
TOP_CSS = SCALE_CSS + "<style>.totop{position:fixed;right:20px;bottom:20px;z-index:50;width:56px;height:56px;border-radius:50%;border:none;cursor:pointer;background:#2A1626;color:#FFFFFF;display:flex;align-items:center;justify-content:center;box-shadow:0 12px 28px rgba(42,22,38,.28);opacity:0;translate:0 16px;pointer-events:none;transition:opacity .3s ease,translate .3s ease,background .2s ease}.totop.on{opacity:1;translate:0 0;pointer-events:auto}.totop:hover{background:#D62F73}.totop:focus-visible{outline:2px solid #6A3FD0;outline-offset:3px}@media (prefers-reduced-motion:reduce){.totop{transition:none}}</style>"
BAR_CSS = "<style>.promo{border-bottom:1px solid rgba(255,255,255,.08);display:flex;align-items:center;justify-content:center;gap:10px;flex-wrap:wrap;background:#2A1626;color:#FFFFFF;font-size:14px;padding:9px 16px;text-align:center;text-decoration:none}.promo b{color:#F2B92A;font-variant-numeric:tabular-nums}.promo u{text-underline-offset:3px}.topbar{position:sticky;top:0;z-index:50;color:#2A1626;padding:10px 12px 0;background:transparent}.topbar>header{max-width:1240px;box-sizing:border-box;margin:0 auto;background:#FFFFFF;border:1px solid rgba(42,22,38,.07);border-radius:24px;box-shadow:0 10px 28px -18px rgba(42,22,38,.35);transition:background .35s ease,box-shadow .35s ease,border-color .35s ease}.topbar.sc>header{background:linear-gradient(180deg,rgba(255,255,255,.72),rgba(255,255,255,.55));-webkit-backdrop-filter:blur(24px) saturate(190%);backdrop-filter:blur(24px) saturate(190%);border-color:rgba(255,255,255,.75);box-shadow:inset 0 1px 0 rgba(255,255,255,.9),0 14px 34px -16px rgba(42,22,38,.4)}.topbar a{color:inherit}.mmenu.on{background:rgba(255,255,255,.96);-webkit-backdrop-filter:blur(20px);backdrop-filter:blur(20px);border-radius:24px;margin:8px auto 0;max-width:1240px;box-shadow:0 18px 40px -18px rgba(42,22,38,.4)}.topbar>header{padding-top:10px!important;padding-bottom:10px!important;padding-left:20px!important;padding-right:10px!important}.burger{display:none;width:44px;height:44px;border-radius:50%;border:1px solid rgba(255,255,255,.7);background:rgba(255,255,255,.65);box-shadow:0 4px 14px -6px rgba(42,22,38,.25);align-items:center;justify-content:center;cursor:pointer;color:#2A1626}.mmenu{display:none}.ps{display:none}body>div{overflow:clip!important}@media (max-width:960px){.burger{display:inline-flex}.pl{display:none}.ps{display:inline}.promo u{display:none}.promo{font-size:13px;gap:8px;padding:8px 12px}.topbar>header a[href*='Register'],.topbar>header a[href*='reyestratsiia']{padding:10px 16px!important;min-height:44px!important;font-size:14px!important}.topbar>header>a:first-child{font-size:16px!important}.mmenu.on{display:flex;flex-direction:column;padding:6px 20px 18px;gap:2px}.mmenu a{font-weight:600;font-size:17px;padding:13px 4px;border-bottom:1px solid rgba(42,22,38,.08);text-decoration:none}.mmenu a:last-child{border:0;color:#6A3FD0}}</style>"
BAR_TOP = '<a class="promo" href="rozkryttia-daru.html"><span class="pl">Курс «Целитель. Раскрытие дара» за 5 500 ₴ вместо 20 000 ₴ и книга в подарок</span><span class="ps">«Раскрытие дара» 5 500 ₴ вместо 20 000 ₴</span><u>Смотреть</u></a>\n<div class="topbar">'
BURGER = '<button type="button" class="burger" aria-label="Меню" aria-expanded="false" aria-controls="mmenu"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h10"></path></svg></button>'
MMENU = '<nav id="mmenu" class="mmenu" aria-label="Меню"><a href="index.html#branches">Курси</a><a href="index.html#sessions">Тета-сесії</a><a href="index.html#kundalini">Кундалини</a><a href="test.html">Підібрати курс</a><a href="vidguky.html">Відгуки</a><a href="pro-mene.html">Про мене</a><a href="reyestratsiia.html">Реєстрація</a><a href="kabinet.html">Увійти в кабінет</a></nav>\n</div>'
BAR_JS = "<script>(function(){var bt=document.querySelector('.burger'),mm=document.getElementById('mmenu');if(bt&&mm){bt.addEventListener('click',function(){var o=mm.classList.toggle('on');bt.setAttribute('aria-expanded',o?'true':'false');});mm.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){mm.classList.remove('on');bt.setAttribute('aria-expanded','false');});});}var bar=document.querySelector('.topbar');if(bar)window.addEventListener('scroll',function(){bar.classList.toggle('sc',window.scrollY>10);},{passive:true});var e=document.getElementById('pcd');if(!e)return;function t(){var n=new Date(),m=new Date(n);m.setHours(24,0,0,0);var s=Math.max(0,Math.floor((m-n)/1000)),p=function(x){return String(x).padStart(2,'0')};e.textContent=p(Math.floor(s/3600))+':'+p(Math.floor(s%3600/60))+':'+p(s%60);}t();setInterval(t,1000);})();</script>"

SWIPE_CSS = "<style>.sbar{display:none}@media (max-width:960px){.sbar{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-top:6px}.sdots{display:flex;gap:6px}.sdots i{width:7px;height:7px;border-radius:999px;background:rgba(42,22,38,.18);transition:width .3s ease,background .3s ease}.sdots i.on{width:22px;background:#2A1626}.shint{display:inline-flex;align-items:center;gap:8px;font-size:14px;font-weight:600;color:#5A4756;transition:opacity .4s ease}.shint svg{animation:swipe 1.6s ease-in-out infinite}.shint.off{opacity:0}@keyframes swipe{0%,100%{transform:translateX(6px)}50%{transform:translateX(-8px)}}}@media (prefers-reduced-motion:reduce){.shint svg{animation:none}}</style>"
SWIPE_JS = """<script>(function(){var HAND='<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 11V5.5a1.5 1.5 0 0 1 3 0V11"></path><path d="M12 10.5V9a1.5 1.5 0 0 1 3 0v2"></path><path d="M15 10.5a1.5 1.5 0 0 1 3 0V15a6 6 0 0 1-6 6h-1a6 6 0 0 1-4.6-2.2L4 15.5a1.6 1.6 0 0 1 2.4-2l2.6 2.2V11"></path></svg>';document.querySelectorAll('.bento,.revs').forEach(function(row){if(getComputedStyle(row).display!=='flex')return;var items=[].filter.call(row.children,function(c){return c.offsetWidth>0});if(items.length<2)return;var bar=document.createElement('div');bar.className='sbar';var dots=document.createElement('div');dots.className='sdots';items.forEach(function(_,i){var d=document.createElement('i');if(!i)d.className='on';dots.appendChild(d);});var hint=document.createElement('span');hint.className='shint';hint.innerHTML='Листайте '+HAND;bar.appendChild(dots);bar.appendChild(hint);row.parentNode.insertBefore(bar,row.nextSibling);row.addEventListener('scroll',function(){var w=items[0].offsetWidth+12,k=Math.round(row.scrollLeft/w);[].forEach.call(dots.children,function(d,i){d.classList.toggle('on',i===k)});if(row.scrollLeft>20)hint.classList.add('off');},{passive:true});});})();</script>"""
TT_HEAD = '<script src="/api/config"></script><script src="assets/tt.js"></script>'
def add_app(html, fn):
    if '/assets/tt.js' in html:
        return html
    html = html.replace("</head>", TT_HEAD + "</head>", 1)
    return html.replace("<body", '<body data-page="' + fn[:-5] + '"', 1)

def add_bar(html):
    i = html.find('<header class="w"')
    if i < 0 or 'class="promo"' in html: return html
    j = html.index('</header>', i)
    head = html[i:j]
    k = head.rfind('</div>')
    if k < 0: return html
    head = head[:k] + '<!--LANG-->' + BURGER + head[k:]
    html = html[:i] + BAR_TOP + head + '</header>\n' + MMENU + html[j+len('</header>'):]
    html = html.replace('</head>', BAR_CSS + '</head>', 1)
    html = html.replace('</body>', BAR_JS + '</body>', 1)
    return html

TOP_HTML = '<button type="button" class="totop" aria-label="Нагору"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5"></path><path d="M5 12l7-7 7 7"></path></svg></button>'
TOP_JS = "<script>(function(){var b=document.querySelector('.totop');function u(){b.classList.toggle('on',window.scrollY>600);}window.addEventListener('scroll',u,{passive:true});u();b.addEventListener('click',function(){var r=window.matchMedia('(prefers-reduced-motion: reduce)').matches;window.scrollTo({top:0,behavior:r?'auto':'smooth'});});})();</script>"
for fn in os.listdir(OUT):
    if fn.endswith(".html"):
        t = open(OUT + fn).read()
        if 'class="totop"' not in t:
            t = t.replace("</head>", TOP_CSS + "\n</head>", 1).replace("</body>", TOP_HTML + "\n" + TOP_JS + "\n</body>", 1)
            open(OUT + fn, "w").write(t)
        if fn == "index.html":
            t3 = open(OUT + fn).read().replace("</head>", SWIPE_CSS + "</head>", 1).replace("</body>", SWIPE_JS + "</body>", 1)
            open(OUT + fn, "w").write(t3)
        t4 = add_app(open(OUT + fn).read(), fn)
        open(OUT + fn, "w").write(t4)
        if fn not in ("kabinet.html", "reyestratsiia.html", "checkout.html", "dyakuyu.html", "urok.html", "admin.html"):
            t2 = add_bar(open(OUT + fn).read())
            open(OUT + fn, "w").write(t2)

import json as _json, re as _re
RU = _json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ru.json")))
def _txt(m):
    raw = m.group(1); k = raw.strip()
    if k in RU:
        return ">" + raw.replace(k, RU[k], 1) + "<"
    return m.group(0)
def _attr(m):
    v = m.group(2)
    return m.group(1) + '="' + RU.get(v, v) + '"'
def _lit(m):
    q, v = m.group(1), m.group(2)
    return q + RU.get(v, v) + q
def to_ru(h):
    parts = _re.split(r'(<script[^>]*>.*?</script>|<style[^>]*>.*?</style>)', h, flags=_re.S)
    out = []
    for p in parts:
        if p.startswith('<script'):
            p = _re.sub(r"(')((?:[^'\\\n]|\\.)*)'|(\")((?:[^\"\\\n]|\\.)*)\"", lambda m: (m.group(1) + RU.get(m.group(2), m.group(2)) + m.group(1)) if m.group(1) else (m.group(3) + RU.get(m.group(4), m.group(4)) + m.group(3)), p)
        elif not p.startswith('<style'):
            p = _re.sub(r'>([^<>]+)<', _txt, p)
            p = _re.sub(r'(alt|aria-label|placeholder|title|content|data-label|data-name|value)="([^"]*)"', _attr, p)
        out.append(p)
    h = "".join(out)
    return h.replace('lang="uk"', 'lang="ru"').replace('uk_UA', 'ru_RU')
UK = _json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "uk.json")))
APP_PAGES = {"kabinet.html", "reyestratsiia.html", "checkout.html", "dyakuyu.html", "urok.html", "admin.html", "meditatsiya.html", "oferta.html"}
LANG_CSS = "<style>.lng{display:inline-flex;align-items:center;gap:2px;background:#F6F1EE;border-radius:999px;padding:3px;margin-right:8px;font-size:13px;font-weight:800;line-height:1}.lng a,.lng span{padding:8px 10px;border-radius:999px;text-decoration:none;min-width:22px;text-align:center}.lng span{background:#2A1626;color:#FFFFFF}.lng a{color:#6E5A69}</style>"
def lang_switch(fn, ua):
    if ua: return '<nav class="lng" aria-label="Мова"><a href="../' + fn + '" hreflang="ru" lang="ru">RU</a><span aria-current="true">UA</span></nav>'
    return '<nav class="lng" aria-label="Язык"><span aria-current="true">RU</span><a href="ua/' + fn + '" hreflang="uk" lang="uk">UA</a></nav>'
def to_uk(h):
    parts = _re.split(r'(<script[^>]*>.*?</script>|<style[^>]*>.*?</style>)', h, flags=_re.S)
    out = []
    for p in parts:
        if p.startswith('<script'):
            p = _re.sub(r"(')((?:[^'\\\n]|\\.)*)'|(\")((?:[^\"\\\n]|\\.)*)\"", lambda m: (m.group(1) + UK.get(m.group(2), m.group(2)) + m.group(1)) if m.group(1) else (m.group(3) + UK.get(m.group(4), m.group(4)) + m.group(3)), p)
        elif not p.startswith('<style'):
            p = _re.sub(r'>([^<>]+)<', lambda m: (">" + m.group(1).replace(m.group(1).strip(), UK[m.group(1).strip()], 1) + "<") if m.group(1).strip() in UK else m.group(0), p)
            p = _re.sub(r'(alt|aria-label|placeholder|title|content|data-label|data-name|value)="([^"]*)"', lambda m: m.group(1) + '="' + UK.get(m.group(2), m.group(2)) + '"', p)
        out.append(p)
    h = "".join(out)
    h = _re.sub(r'(src|href|content)="(img/|assets/|f/)', r'\1="../\2', h)
    h = _re.sub(r'href="((?:' + "|".join(_re.escape(x) for x in APP_PAGES) + r')[^"]*)"', r'href="../\1"', h)
    h = h.replace('href="../oferta.html"', 'href="../oferta.html#uk"')
    h = _re.sub(r"'((?:" + "|".join(_re.escape(x) for x in APP_PAGES) + r")[^']*)'", r"'../\1'", h)
    return h
ZOOM_CSS = "<style>@media (max-width:640px){body{zoom:.9}}</style>"
for fn in os.listdir(OUT):
    if fn.endswith(".html") and fn not in ("index.html", "kabinet.html", "urok.html", "admin.html"):
        t = open(OUT + fn).read()
        if "zoom:.9" not in t and "zoom: .9" not in t:
            open(OUT + fn, "w").write(t.replace("</head>", ZOOM_CSS + "</head>", 1))
os.makedirs(OUT + "ua", exist_ok=True)
for fn in os.listdir(OUT):
    if fn.endswith(".html"):
        t = open(OUT + fn).read()
        if fn not in APP_PAGES:
            u = to_uk(t).replace("<!--LANG-->", lang_switch(fn, True)).replace("</head>", LANG_CSS + '<link rel="alternate" hreflang="ru" href="../' + fn + '">' + "</head>", 1)
            open(OUT + "ua/" + fn, "w").write(u)
        r = to_ru(t).replace("<!--LANG-->", lang_switch(fn, False) if fn not in APP_PAGES else "")
        if fn not in APP_PAGES:
            r = r.replace("</head>", LANG_CSS + '<link rel="alternate" hreflang="uk" href="ua/' + fn + '">' + "</head>", 1)
        open(OUT + fn, "w").write(r)
os.makedirs(OUT + "assets", exist_ok=True)
shutil.copy(BASE + "assets/tt.js", OUT + "assets/tt.js")
print(sorted(os.listdir(OUT)))

# версія скриптів, щоб браузер не тримав старі файли
import hashlib as _h
for _root, _d, _fs in os.walk(OUT):
    for _f in _fs:
        if _f.endswith(".html"):
            _p = os.path.join(_root, _f); _t = open(_p).read()
            def _v(m):
                _a = os.path.join(OUT, "assets", m.group(2))
                if not os.path.exists(_a): return m.group(0)
                return m.group(1) + m.group(2) + "?v=" + _h.md5(open(_a, "rb").read()).hexdigest()[:8] + '"'
            _n = _re.sub(r'((?:\.\./)?assets/)([\w.-]+\.(?:js|css))"', _v, _t)
            if _n != _t: open(_p, "w").write(_n)
