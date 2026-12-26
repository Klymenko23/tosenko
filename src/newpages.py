import os as _os
BASE = _os.path.dirname(_os.path.abspath(__file__)) + "/"
import sys
sys.path.insert(0, BASE)
from content import *
from fairy import fairy, star, ANIM_CSS
OUT = BASE + "../public/"
FAV = '<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 32 32%22%3E%3Ccircle cx=%2216%22 cy=%2216%22 r=%2216%22 fill=%22%23D62F73%22/%3E%3Cpath d=%22M16 7l2.2 6.8L25 16l-6.8 2.2L16 25l-2.2-6.8L7 16l6.8-2.2z%22 fill=%22%23F2B92A%22/%3E%3C/svg%3E">'
H1 = 'style="margin: 0; font-family: Unbounded, sans-serif; font-weight: 500; font-size: clamp(36px, 5vw, 64px); line-height: 1.04; letter-spacing: -0.035em"'
H2 = 'style="margin: 0; font-family: Unbounded, sans-serif; font-weight: 500; font-size: clamp(26px, 3.2vw, 40px); line-height: 1.1; letter-spacing: -0.03em"'
FIELD = 'style="font: inherit; font-size: 17px; padding: 14px 16px; min-height: 52px; box-sizing: border-box; border-radius: 14px; border: 1.5px solid rgba(42,22,38,0.2); background: #FFFFFF; color: #2A1626; width: 100%"'
LBL = 'style="display: flex; flex-direction: column; gap: 6px; font-weight: 600; font-size: 15px"'

def btn(text, href, bg="#D62F73", fg="#FFFFFF", extra=""):
    return f'<a class="btn" href="{href}" {extra} style="background: {bg}; color: {fg}; text-decoration: none; border-radius: 999px; padding: 18px 30px; font-weight: 700; min-height: 56px; box-sizing: border-box; display: inline-flex; align-items: center; justify-content: center">{text}</a>'

def page(name, title, desc, body, css="", js="", plain=False, robots=""):
    header = "" if plain else '''<header class="w" style="display: flex; align-items: center; justify-content: space-between; gap: 16px; padding-top: 22px; padding-bottom: 22px">
<a href="index.html" style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 18px; text-decoration: none; white-space: nowrap">Тетяна Тосенко</a>
<nav class="nav" style="font-size: 15px"><a href="index.html#branches" style="text-decoration: none">Курси</a><a href="test.html" style="text-decoration: none">Підібрати курс</a><a href="vidguky.html" style="text-decoration: none">Відгуки</a><a href="pro-mene.html" style="text-decoration: none">Про мене</a></nav>
<div style="display: flex; align-items: center; gap: 18px"><a class="login" href="kabinet.html" style="font-weight: 600; font-size: 15px">Увійти</a></div>
</header>'''
    footer = '''<footer style="border-top: 1px solid rgba(42,22,38,0.1)">
<div class="w" style="padding-top: 28px; padding-bottom: 36px; display: flex; flex-wrap: wrap; justify-content: space-between; gap: 16px; font-size: 14px; color: #6E5A69">
<span>ФОП Тосенко Тетяна Володимирівна, РНОКПП 2856412040</span>
<nav style="display: flex; flex-wrap: wrap; gap: 20px"><a href="oferta.html" style="color: #6E5A69">Оферта</a><a href="oferta.html#oplata" style="color: #6E5A69">Повернення</a><a href="oferta.html#dani" style="color: #6E5A69">Конфіденційність</a><a href="https://t.me/Tatyanatosenko" style="color: #6E5A69">Допомога в Telegram</a></nav>
<span style="flex-basis: 100%">Матеріали не є медичною допомогою. Конкретні результати не гарантуються.</span>
</div>
</footer>'''
    html = f'''<!doctype html>
<html lang="uk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="img/krislo.jpg">
<meta name="theme-color" content="#FBF7F4">
{robots}{FAV}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@400;500;600&family=Manrope:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
[hidden]{{display:none!important}}
body{{margin:0;background:#FBF7F4}}
a,button{{color:#2A1626}}a:focus-visible,button:focus-visible,input:focus-visible,label:focus-within{{outline:2px solid #6A3FD0;outline-offset:3px}}
.w{{max-width:1240px;margin:0 auto;padding:0 40px;box-sizing:border-box}}
.nav{{display:flex;gap:30px}}
.btn{{transition:translate .25s ease,box-shadow .25s ease}}.btn:hover{{translate:0 -3px;box-shadow:0 12px 24px rgba(42,22,38,.18)}}
.two{{display:grid;grid-template-columns:minmax(0,6fr) minmax(0,5fr);gap:56px;align-items:center}}
{ANIM_CSS}
{css}
@media (max-width:960px){{.nav,.login,.spk{{display:none}}.two{{grid-template-columns:1fr;gap:32px}}.w{{padding:0 20px}}.ord{{order:-1}}}}
</style>
</head>
<body>
<div style="font-family: Manrope, system-ui, sans-serif; color: #2A1626; background: #FBF7F4; font-size: 17px; line-height: 1.6; overflow: hidden">
{header}
{body}
{footer}
</div>
{('<script>' + chr(10) + js.strip() + chr(10) + '</script>') if js else ''}
</body>
</html>
'''
    open(OUT + name + ".html", "w").write(html)

# product catalogue shared by checkout and thank-you
PRODUCTS_JS = """
var P = {
'dostatok': {name: 'Жіноча магія достатку', note: '21 день практик у Telegram-боті', price: 377, cur: '₴', old: '', color: '#F7941D', fg: '#2A1626', next: 'dar'},
'tayemnytsia': {name: 'Таємниця щасливої жінки', note: 'Експрес-курс', price: 550, cur: '₴', old: '', color: '#D62F73', fg: '#FFFFFF', next: 'dar'},
'dar': {name: 'Курс «Целитель. Раскрытие дара»', note: '13 эфиров и книга «Раскрытие дара» в подарок', price: 5500, cur: '₴', old: '20 000 ₴', color: '#6A3FD0', fg: '#FFFFFF', next: ''},
'kvant': {name: 'Сборник авторских тета-медитаций', note: '10 медитаций и практик', price: 7, cur: '$', old: '70 $', color: '#D62F73', fg: '#FFFFFF', next: 'dar'},
'kundalini': {name: 'Пространство Кундалини', note: '30 дней в закрытой Telegram-группе с практиками. Ссылка на группу придет сразу после оплаты', price: 2799, cur: '₴', old: '3 999 ₴', color: '#F2B92A', fg: '#2A1626', next: ''},
'test1': {name: 'Тестовая оплата Кундалини', note: 'Проверка оплаты, 1 гривна', price: 1, cur: '₴', old: '', color: '#F2B92A', fg: '#2A1626', next: ''},
'epoha': {name: 'Практикум «Женщина новой эпохи»', note: 'Три дня практик в записи', price: 430, cur: '₴', old: '', color: '#2A1626', fg: '#FFFFFF', next: 'dar'},
'skarb-a': {name: 'Скарбниця: Базовий «Жінка-магніт»', note: '4 матеріали, доступ на 5 років', price: 666, cur: '₴', old: '3 500 ₴', color: '#F2B92A', fg: '#2A1626', next: 'dar'},
'skarb-b': {name: 'Скарбниця: Розширений «Нова гілка ймовірності 2027»', note: '7 матеріалів, доступ на 5 років', price: 998, cur: '₴', old: '8 500 ₴', color: '#F2B92A', fg: '#2A1626', next: 'skarb-c'},
'skarb-c': {name: 'Скарбниця: VIP «Я — Творець»', note: '10 матеріалів і курс «Розкриття дару»', price: 3740, cur: '₴', old: '24 000 ₴', color: '#6A3FD0', fg: '#FFFFFF', next: ''}
};
function fmt(p) { return p.price ? (p.cur === '$' ? p.price + ' $' : p.price.toLocaleString('uk-UA').replace(/\\u00a0/g, ' ') + ' ₴') : '[ціна]'; }
var key = new URLSearchParams(location.search).get('p');
if (!P[key]) key = 'dar';
var prod = P[key];
"""

# ---------------- podarunok (lead magnet)
sparkles = "".join(f'<span class="spk" aria-hidden="true" style="position: absolute; left: {x}%; top: {y}%; animation: tw 2.2s ease-in-out {d}s infinite">{star(s, c)}</span>' for x, y, d, s, c in [(6, 14, 0, 16, "#F2B92A"), (90, 10, .5, 20, "#FFFFFF"), (70, 78, 1, 14, "#F7941D"), (14, 82, .3, 18, "#FFFFFF"), (48, 6, .8, 12, "#F2B92A")])
lead_form = f'''<form id="leadform" novalidate style="display: flex; flex-direction: column; gap: 14px; background: #FFFFFF; border-radius: 28px; padding: 28px; box-shadow: 0 24px 50px rgba(42,22,38,0.12)">
<div style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 22px; line-height: 1.2">Куди надіслати медитацію?</div>
<a class="btn" data-tg-gift href="https://t.me/Tatyanatosenko" style="background: #2A1626; color: #FFFFFF; text-decoration: none; border-radius: 999px; padding: 14px 24px; font-weight: 700; min-height: 54px; box-sizing: border-box; display: flex; align-items: center; justify-content: center">Отримати в Telegram</a>
<div style="display: flex; align-items: center; gap: 12px; color: #6E5A69; font-size: 14px"><span style="flex: 1; height: 1px; background: rgba(42,22,38,0.15)"></span>або на email<span style="flex: 1; height: 1px; background: rgba(42,22,38,0.15)"></span></div>
<label {LBL}>Ім’я<input id="lname" type="text" autocomplete="given-name" placeholder="Як до вас звертатися" {FIELD}></label>
<label {LBL}>Email<input id="lemail" type="email" autocomplete="email" placeholder="name@mail.com" {FIELD}><span id="lerr" role="alert" style="font-weight: 600; font-size: 14px; color: #B3261E"></span></label>
<label style="display: flex; gap: 10px; align-items: flex-start; font-size: 14px; color: #5A4756"><input id="lok" type="checkbox" style="width: 20px; height: 20px; margin-top: 2px; accent-color: #6A3FD0"><span>Погоджуюся отримувати листи й можу відписатися будь-коли. <a href="oferta.html#dani" style="color: #6A3FD0">Конфіденційність</a></span></label>
<button type="submit" style="font: inherit; font-weight: 700; min-height: 56px; border-radius: 999px; border: none; background: #D62F73; color: #FFFFFF; cursor: pointer">Надіслати медитацію</button>
</form>
<div id="leaddone" hidden class="rise" role="status" style="background: #FFFFFF; border-radius: 28px; padding: 32px; display: flex; flex-direction: column; gap: 14px; box-shadow: 0 24px 50px rgba(42,22,38,0.12)">
<span class="bob" style="align-self: flex-start">{fairy(100)}</span>
<div style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 24px; line-height: 1.2">Медитація вже летить до вас</div>
<p style="margin: 0; color: #5A4756">Перевірте пошту за кілька хвилин. Якщо листа немає — зазирніть у «Промоакції» чи «Спам».</p>
<p style="margin: 0; font-weight: 600">Поки чекаєте — дізнайтеся, яка гілка ваша:</p>
{btn("Пройти тест за 1 хвилину", "test.html", "#6A3FD0")}
</div>'''
LEAD_JS = """
var f = document.getElementById('leadform');
f.addEventListener('submit', function (e) {
e.preventDefault();
var em = document.getElementById('lemail').value.trim(), err = document.getElementById('lerr');
if (!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(em)) { err.textContent = 'Перевірте email: схоже, в адресі помилка.'; return; }
if (!document.getElementById('lok').checked) { err.textContent = 'Поставте позначку згоди, щоб ми могли надіслати лист.'; return; }
err.textContent = '';
var go = function () { f.hidden = true; document.getElementById('leaddone').hidden = false; };
var sb = f.querySelector('button[type=submit]');
if (window.TT && TT.on) {
sb.disabled = true;
TT.lead({name: document.getElementById('lname').value.trim(), email: em}).then(go).catch(function (x) { sb.disabled = false; err.textContent = x.message; });
} else go();
});
"""
body = f'''<section style="position: relative; background: #6A3FD0; color: #FFFFFF">
{sparkles}
<div class="w two" style="position: relative; padding-top: 72px; padding-bottom: 88px">
<div style="display: flex; flex-direction: column; gap: 22px">
<span class="rise" style="display: inline-flex; align-self: flex-start; align-items: center; gap: 10px; background: rgba(255,255,255,0.14); border-radius: 999px; padding: 8px 16px; font-size: 15px; font-weight: 600">{star(14, "#F2B92A")}Подарунок від Тетяни</span>
<h1 class="rise d1" {H1}>Квантова медитація на активацію жіночності</h1>
<p class="rise d2" style="margin: 0; font-size: 19px; color: #E7DEFF; max-width: 30em">Авторська практика Тетяни Тосенко, з якої починають її учениці. Залиште контакт — і медитація прийде вам за кілька хвилин.</p>
<ul class="rise d3" style="margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 10px">
<li style="display: flex; gap: 10px; align-items: center">{star(14, "#F2B92A")}Можна слухати будь-коли</li>
<li style="display: flex; gap: 10px; align-items: center">{star(14, "#F2B92A")}Аудіо, яке зберігається у вас</li>
<li style="display: flex; gap: 10px; align-items: center">{star(14, "#F2B92A")}Безкоштовно, без підписок</li>
</ul>
</div>
<div style="position: relative; color: #2A1626">
<span class="bob" style="position: absolute; right: -10px; top: -70px; z-index: 2">{fairy(96)}</span>
{lead_form}
</div>
</div>
</section>
<section class="w two" style="padding-top: 88px; padding-bottom: 88px">
<img src="img/mrii.jpg" alt="Тетяна Тосенко" style="display: block; width: 100%; max-width: 440px; aspect-ratio: 4 / 5; object-fit: cover; object-position: 50% 45%; border-radius: 32px; justify-self: center">
<div style="display: flex; flex-direction: column; gap: 18px">
<h2 {H2}>Хто веде практику</h2>
<p style="margin: 0; color: #5A4756">Тетяна Тосенко — 20 років практики й 2 роки авторських програм. Її курси допомагають жінкам працювати з енергією, грошима та призначенням.</p>
<a href="pro-mene.html" style="font-weight: 700; color: #6A3FD0">Більше про Тетяну</a>
</div>
</section>'''
page("podarunok", "Подарок: медитация «Активация любви» — Татьяна Тосенко", "Безкоштовна авторська медитація на активацію жіночності.", body, js=LEAD_JS)

# ---------------- test
TEST_CSS = """.qopt{font:inherit;text-align:left;cursor:pointer;border-radius:18px;padding:16px 20px;min-height:58px;border:1.5px solid rgba(42,22,38,.15);background:#FFFFFF;color:#2A1626;font-weight:600;transition:background .2s ease,border-color .2s ease,translate .2s ease}.qopt:hover{border-color:#6A3FD0;translate:0 -2px}
.bar{height:8px;border-radius:8px;background:rgba(42,22,38,.08);overflow:hidden}.bar i{display:block;height:100%;background:#6A3FD0;border-radius:8px;transition:width .4s ease}"""
TEST_JS = """
var QS = [
{q: 'Що зараз найбільше хочеться змінити?', a: [['money', 'Гроші та відчуття достатку'], ['energy', 'Повернути енергію й радість'], ['purpose', 'Зрозуміти своє призначення'], ['all', 'Усе й одразу']]},
{q: 'Скільки часу на день готові приділяти собі?', a: [['15', '10–15 хвилин'], ['30', 'Близько пів години'], ['60', 'Годину й більше']]},
{q: 'Чи займалися вже практиками?', a: [['new', 'Ні, буде вперше'], ['some', 'Трохи пробувала'], ['pro', 'Так, давно']]}
];
var R = {
money: ['Жіноча магія достатку', 'Почніть з експрес-курсу на 21 день: новий рівень мислення й життя в достатку. 377 ₴, доступ одразу.', 'dostatok.html', '#F7941D', '#2A1626'],
energy: ['Таємниця щасливої жінки', 'Экспресс-курс о женской силе и кармических задачах. 550 ₴.', 'tayemnytsia.html', '#D62F73', '#FFFFFF'],
purpose: ['Розкриття дару', '13 эфиров с практиками духовного целительства и книга в подарок. 5 500 ₴ вместо 20 000 ₴.', 'rozkryttia-daru.html', '#6A3FD0', '#FFFFFF'],
all: ['Пространство Кундалини', 'Практики кундалини-йоги в Telegram. 30 дней за 2 799 ₴.', 'checkout.html?p=kundalini', '#F2B92A', '#2A1626']
};
var step = 0, ans = [];
var qt = document.getElementById('qtitle'), qo = document.getElementById('qopts'), qn = document.getElementById('qnum'), bar = document.getElementById('qbar');
function render() {
var s = QS[step];
qn.textContent = 'Питання ' + (step + 1) + ' з ' + QS.length;
bar.style.width = ((step) / QS.length * 100) + '%';
qt.textContent = s.q;
qo.innerHTML = '';
s.a.forEach(function (o) {
var b = document.createElement('button');
b.type = 'button'; b.className = 'qopt'; b.textContent = o[1];
b.addEventListener('click', function () { ans.push(o[0]); step++; if (step < QS.length) { render(); } else { finish(); } });
qo.appendChild(b);
});
document.getElementById('qback').hidden = step === 0;
}
document.getElementById('qback').addEventListener('click', function () { if (step > 0) { step--; ans.pop(); render(); } });
function finish() {
bar.style.width = '100%';
var key = ans[0];
if (key === 'all' && ans[2] === 'new') key = 'money';
var r = R[key];
document.getElementById('qbox').hidden = true;
var box = document.getElementById('qres');
box.hidden = false;
var card = document.getElementById('qcard');
card.style.background = r[3]; card.style.color = r[4];
document.getElementById('rtitle').textContent = r[0];
document.getElementById('rtext').textContent = r[1];
var a = document.getElementById('rlink'); a.href = r[2]; a.style.background = r[4]; a.style.color = r[3];
document.getElementById('rtime').textContent = ans[1] === '15' ? 'Навіть 10–15 хвилин на день достатньо, щоб пройти курс у своєму темпі.' : 'Ваш темп дозволяє пройти курс повністю й робити всі практики.';
}
render();
""" + LEAD_JS
body = f'''<section class="w" style="padding-top: 40px; padding-bottom: 96px; max-width: 860px">
<div id="qbox" style="display: flex; flex-direction: column; gap: 22px">
<div style="display: flex; justify-content: space-between; align-items: center; gap: 12px"><span id="qnum" style="font-weight: 600; color: #6A3FD0">Питання 1 з 3</span><button id="qback" type="button" hidden style="font: inherit; font-weight: 600; background: none; border: none; cursor: pointer; text-decoration: underline; min-height: 44px">Назад</button></div>
<div class="bar"><i id="qbar" style="width: 0%"></i></div>
<h1 id="qtitle" class="rise" {H2}>Що зараз найбільше хочеться змінити?</h1>
<div id="qopts" style="display: flex; flex-direction: column; gap: 10px"></div>
<p style="margin: 0; display: flex; align-items: center; gap: 12px; color: #5A4756"><span class="bob">{fairy(64)}</span>Три питання — і фея підкаже, з якого курсу почати.</p>
</div>
<div id="qres" hidden style="display: flex; flex-direction: column; gap: 28px">
<div id="qcard" class="rise" style="position: relative; overflow: hidden; border-radius: 32px; padding: 40px; display: flex; flex-direction: column; gap: 14px">
<span class="bob" style="position: absolute; right: 18px; top: 12px">{fairy(96)}</span>
<span style="font-weight: 600">Ваша гілка</span>
<span id="rtitle" style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: clamp(28px, 3.4vw, 42px); line-height: 1.08; letter-spacing: -0.02em; max-width: 12em"></span>
<span id="rtext" style="font-size: 17px; max-width: 30em"></span>
<span id="rtime" style="font-size: 15px; opacity: .85; max-width: 30em"></span>
<a id="rlink" class="btn" href="#" style="align-self: flex-start; text-decoration: none; border-radius: 999px; padding: 16px 26px; font-weight: 700; min-height: 54px; box-sizing: border-box; display: inline-flex; align-items: center">Відкрити курс</a>
</div>
<div class="two" style="align-items: start">
<div style="display: flex; flex-direction: column; gap: 12px"><h2 {H2}>І ще подарунок</h2><p style="margin: 0; color: #5A4756">Квантова медитація на активацію жіночності — безкоштовно. Скажіть, куди її надіслати.</p></div>
<div>{lead_form}</div>
</div>
</div>
</section>'''
page("test", "Яка гілка ваша? Тест — Тетяна Тосенко", "Три питання, щоб підібрати курс Тетяни Тосенко.", body, TEST_CSS, TEST_JS)

# ---------------- checkout
CHK_CSS = """.chk{display:grid;grid-template-columns:minmax(0,6fr) minmax(0,5fr);gap:40px;align-items:start}
@media (max-width:960px){.chk{grid-template-columns:1fr}.sum{order:-1}}"""
CHK_JS = PRODUCTS_JS + """
document.title = 'Оформлення: ' + prod.name + ' — Тетяна Тосенко';
document.getElementById('cname').textContent = prod.name;
document.getElementById('cnote').textContent = prod.note;
document.getElementById('cold').textContent = prod.old;
document.getElementById('cbar').style.background = prod.color;
document.getElementById('back').href = key === 'kundalini' ? 'index.html#kundalini' : key === 'kvant' || key === 'epoha' ? 'index.html#mini' : key === 'dar' ? 'rozkryttia-daru.html' : key.indexOf('skarb') === 0 ? 'skarbnytsia.html' : key + '.html';
var bump = document.getElementById('bump');
function total() {
var t = fmt(prod);
document.getElementById('cprice').textContent = t;
document.getElementById('paybtn').textContent = 'Оплатити ' + t + (bump.checked ? ' + [ціна]' : '');
document.getElementById('bumprow').hidden = !bump.checked;
}
bump.addEventListener('change', total);
total();
document.getElementById('chkform').addEventListener('submit', function (e) {
e.preventDefault();
var err = document.getElementById('cerr'), em = document.getElementById('cemail').value.trim(), nm = document.getElementById('cnm').value.trim();
if (!nm) { err.textContent = 'Вкажіть ім’я — так ми звернемося до вас у листі.'; return; }
if (!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(em)) { err.textContent = 'Перевірте email: на нього прийде доступ до курсу.'; return; }
if (!document.getElementById('cok').checked) { err.textContent = 'Поставте позначку згоди з офертою, щоб перейти до оплати.'; return; }
err.textContent = '';
var b = document.getElementById('paybtn'); b.disabled = true; b.textContent = 'Переходимо до оплати…';
if (window.TT && TT.on) {
TT.pay({product: key, name: nm, email: em, phone: document.getElementById('cph').value.trim(), bump: bump.checked}).catch(function (x) { b.disabled = false; total(); err.textContent = x.message; });
} else setTimeout(function () { location.href = 'dyakuyu.html?p=' + key; }, 900);
});
"""
body = f'''<section class="w" style="padding-top: 24px; padding-bottom: 96px; display: flex; flex-direction: column; gap: 28px">
<a id="back" href="index.html" style="font-weight: 600; align-self: flex-start; min-height: 44px; display: inline-flex; align-items: center">Назад до курсу</a>
<div class="chk">
<form id="chkform" novalidate style="display: flex; flex-direction: column; gap: 16px">
<h1 {H2}>Оформлення замовлення</h1>
<p style="margin: 0; color: #5A4756">Доступ прийде на email і в Telegram протягом приблизно 10 хвилин після оплати.</p>
<label {LBL}>Ім’я<input id="cnm" type="text" autocomplete="name" placeholder="Як до вас звертатися" {FIELD}></label>
<label {LBL}>Email<input id="cemail" type="email" autocomplete="email" placeholder="name@mail.com" {FIELD}><span style="font-weight: 400; font-size: 14px; color: #6E5A69">Сюди прийде чек і вхід до кабінету</span></label>
<label {LBL}>Телефон або Telegram<input id="cph" type="text" autocomplete="tel" placeholder="+380… або @нік" {FIELD}><span style="font-weight: 400; font-size: 14px; color: #6E5A69">Необов’язково — для швидкої допомоги з доступом</span></label>
<label hidden style="display: none; gap: 14px; align-items: flex-start; background: #FFF6DC; border: 1.5px dashed #F2B92A; border-radius: 18px; padding: 18px; cursor: pointer">
<input id="bump" type="checkbox" style="width: 22px; height: 22px; margin-top: 3px; accent-color: #D62F73">
<span style="display: flex; flex-direction: column; gap: 4px"><strong>Додати медитацію «Активація жіночності» за [ціна]</strong><span style="color: #5A4756; font-size: 15px">Авторська квантова практика Тетяни — пропозиція лише на цій сторінці.</span></span>
</label>
<label style="display: flex; gap: 10px; align-items: flex-start; font-size: 15px; color: #5A4756"><input id="cok" type="checkbox" style="width: 20px; height: 20px; margin-top: 2px; accent-color: #6A3FD0"><span>Я приймаю <a href="oferta.html" target="_blank" style="color: #6A3FD0">оферту</a>, <a href="oferta.html#oplata" target="_blank" style="color: #6A3FD0">умови повернення</a> та <a href="oferta.html#dani" target="_blank" style="color: #6A3FD0">політику конфіденційності</a></span></label>
<span id="cerr" role="alert" style="font-weight: 600; color: #B3261E"></span>
<button id="paybtn" type="submit" style="font: inherit; font-weight: 700; font-size: 18px; min-height: 60px; border-radius: 999px; border: none; background: #D62F73; color: #FFFFFF; cursor: pointer">Оплатити</button>
<p style="margin: 0; display: flex; align-items: center; gap: 10px; font-size: 14px; color: #6E5A69"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="4" y="10" width="16" height="11" rx="2"></rect><path d="M8 10V7a4 4 0 0 1 8 0v3"></path></svg>Безпечна оплата через WayForPay. Дані картки ми не бачимо й не зберігаємо.</p>
</form>
<aside class="sum" style="position: relative; background: #FFFFFF; border-radius: 28px; overflow: hidden; box-shadow: 0 24px 50px rgba(42,22,38,0.1)">
<div id="cbar" style="height: 10px"></div>
<div style="padding: 28px; display: flex; flex-direction: column; gap: 14px">
<span style="font-weight: 600; color: #6E5A69">Ваше замовлення</span>
<span id="cname" style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 22px; line-height: 1.2"></span>
<span id="cnote" style="color: #5A4756"></span>
<div id="bumprow" hidden style="display: flex; justify-content: space-between; border-top: 1px solid rgba(42,22,38,0.1); padding-top: 12px"><span>Медитація «Активація жіночності»</span><strong>[ціна]</strong></div>
<div style="display: flex; justify-content: space-between; align-items: baseline; border-top: 1px solid rgba(42,22,38,0.1); padding-top: 14px"><span style="font-weight: 600">До сплати</span><span><s id="cold" style="color: #9A8794; margin-right: 10px"></s><span id="cprice" style="font-family: Unbounded, sans-serif; font-size: 30px; font-weight: 500"></span></span></div>
<ul style="margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 8px; font-size: 15px; color: #5A4756">
<li style="display: flex; gap: 10px; align-items: center">{star(12, "#F2B92A")}Одноразовий платіж, без підписок</li>
<li style="display: flex; gap: 10px; align-items: center">{star(12, "#F2B92A")}Навчання в особистому кабінеті</li>
<li style="display: flex; gap: 10px; align-items: center">{star(12, "#F2B92A")}Питання — в Telegram, відповідаємо протягом дня</li>
</ul>
</div>
</aside>
</div>
</section>'''
page("checkout", "Оформлення замовлення — Тетяна Тосенко", "Оформлення замовлення курсу Тетяни Тосенко.", body, CHK_CSS, CHK_JS)

# ---------------- thank you
TY_CSS = """@keyframes fall{0%{translate:0 -40px;rotate:0deg;opacity:1}100%{translate:0 110vh;rotate:540deg;opacity:.9}}
.conf{position:absolute;top:0;width:10px;height:14px;border-radius:3px;animation:fall 4.5s cubic-bezier(.2,.6,.4,1) forwards;pointer-events:none}
.steps3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
@media (max-width:960px){.steps3{grid-template-columns:1fr}}"""
conf = "".join(f'<span class="conf" aria-hidden="true" style="left: {x}%; background: {c}; animation-delay: {d}s"></span>' for x, c, d in [(5, "#F7941D", 0), (14, "#D62F73", .3), (23, "#6A3FD0", .1), (31, "#F2B92A", .5), (42, "#D62F73", .2), (50, "#F7941D", .6), (58, "#6A3FD0", .15), (66, "#F2B92A", .35), (74, "#D62F73", .05), (82, "#F7941D", .45), (90, "#6A3FD0", .25), (96, "#F2B92A", .55)])
TY_JS = PRODUCTS_JS + """
document.getElementById('tname').textContent = prod.name;
document.querySelectorAll('a[href="kabinet.html"]').forEach(function (l) { var t = l.previousElementSibling; if (t && t.tagName === 'SPAN') t.textContent = 'Входите по той почте, которую указали при оплате: курс открыт именно на ней.'; });
if (key === 'kundalini' || key === 'test1') document.getElementById('tname').parentNode.textContent = 'Добро пожаловать в Пространство Кундалини! Ссылка на закрытую группу уже ждет вас в письме на почте и в личном кабинете. Если вы оплачивали из нашего бота, она придет и туда.';
var nx = prod.next ? P[prod.next] : null;
if (!nx) { document.getElementById('upsell').hidden = true; } else {
document.getElementById('uname').textContent = nx.name;
document.getElementById('unote').textContent = nx.note;
document.getElementById('uprice').textContent = fmt(nx);
document.getElementById('ubtn').href = 'checkout.html?p=' + prod.next;
var left = 15 * 60, t = document.getElementById('utimer');
var iv = setInterval(function () {
left--; if (left <= 0) { clearInterval(iv); document.getElementById('upsell').hidden = true; return; }
t.textContent = String(Math.floor(left / 60)).padStart(2, '0') + ':' + String(left % 60).padStart(2, '0');
}, 1000);
}
"""
body = f'''<section style="position: relative; background: #F3EEFC">
{conf}
<div class="w" style="position: relative; padding-top: 56px; padding-bottom: 72px; display: flex; flex-direction: column; align-items: center; text-align: center; gap: 18px">
<span class="bob">{fairy(130)}</span>
<h1 class="rise" {H1}>Дякуємо, оплата пройшла</h1>
<p class="rise d1" style="margin: 0; font-size: 19px; color: #5A4756; max-width: 32em">Ви придбали <strong id="tname"></strong>. Доступ уже відкрито — ось що далі.</p>
</div>
</section>
<section class="w" style="padding-top: 56px; padding-bottom: 56px">
<ol class="steps3" style="margin: 0; padding: 0; list-style: none">
<li style="background: #FFFFFF; border-radius: 24px; padding: 24px; display: flex; flex-direction: column; gap: 10px"><span style="font-family: Unbounded, sans-serif; font-size: 28px; color: #D62F73">1</span><strong>Перевірте пошту</strong><span style="color: #5A4756; font-size: 15px">Там чек і посилання для входу без пароля.</span></li>
<li style="background: #FFFFFF; border-radius: 24px; padding: 24px; display: flex; flex-direction: column; gap: 10px"><span style="font-family: Unbounded, sans-serif; font-size: 28px; color: #6A3FD0">2</span><strong>Приєднайтеся в Telegram</strong><span style="color: #5A4756; font-size: 15px">Бот надішле доступ і нагадування про уроки.</span><a href="https://t.me/Tatyanatosenko" style="font-weight: 700; color: #6A3FD0">Відкрити бота</a></li>
<li style="background: #FFFFFF; border-radius: 24px; padding: 24px; display: flex; flex-direction: column; gap: 10px"><span style="font-family: Unbounded, sans-serif; font-size: 28px; color: #B35A00">3</span><strong>Почніть перший урок</strong><span style="color: #5A4756; font-size: 15px">Усе вже чекає в особистому кабінеті.</span><a href="kabinet.html" style="font-weight: 700; color: #B35A00">Перейти до кабінету</a></li>
</ol>
</section>
<section id="upsell" class="w" style="padding-bottom: 96px">
<div style="position: relative; overflow: hidden; background: #2A1626; color: #FFFFFF; border-radius: 32px; padding: 36px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 24px">
<span aria-hidden="true" class="bob" style="position: absolute; right: -50px; top: -50px; width: 180px; height: 180px; border-radius: 50%; background: #6A3FD0"></span>
<div style="position: relative; display: flex; flex-direction: column; gap: 8px; max-width: 34em">
<span style="font-weight: 600; color: #F2B92A">Пропозиція лише для вас · ще <span id="utimer">15:00</span></span>
<span id="uname" style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: clamp(22px, 2.6vw, 30px); line-height: 1.15"></span>
<span id="unote" style="color: #CDBFCA"></span>
</div>
<div style="position: relative; display: flex; flex-direction: column; align-items: flex-start; gap: 10px">
<span id="uprice" style="font-family: Unbounded, sans-serif; font-size: 34px; font-weight: 500"></span>
<a id="ubtn" class="btn" href="#" style="background: #F2B92A; color: #2A1626; text-decoration: none; border-radius: 999px; padding: 16px 26px; font-weight: 700; min-height: 54px; display: inline-flex; align-items: center">Додати до навчання</a>
</div>
</div>
</section>'''
page("dyakuyu", "Дякуємо за покупку — Тетяна Тосенко", "Оплата пройшла, доступ відкрито.", body, TY_CSS, TY_JS)

# ---------------- pro-mene
body = f'''<section class="w two" style="padding-top: 32px; padding-bottom: 96px">
<div style="display: flex; flex-direction: column; gap: 22px">
<span class="rise" style="display: inline-flex; align-self: flex-start; align-items: center; gap: 10px; background: #FFFFFF; border-radius: 999px; padding: 8px 16px; font-size: 15px; font-weight: 600">{star(14, "#D62F73")}Кундалини-йога и тета-хилинг</span>
<h1 class="rise d1" {H1}>Тетяна Тосенко</h1>
<p class="rise d2" style="margin: 0; font-size: 20px; color: #2A1626; max-width: 30em">{ABOUT1}</p>
<p class="rise d2" style="margin: 0; font-size: 17px; color: #5A4756; max-width: 30em">{ABOUT2}</p>
<div class="rise d3" style="display: flex; flex-wrap: wrap; gap: 14px; align-items: center">{btn("Записатися на сесію", "zapys.html")}<a href="tel:+380992798041" style="font-weight: 600; padding: 12px 0">+380 99 279 80 41</a></div>
</div>
<div class="ord" style="position: relative; max-width: 460px; width: 100%; justify-self: center">
<span aria-hidden="true" class="bob" style="position: absolute; right: -36px; top: -36px; width: 170px; height: 170px; border-radius: 50%; background: #F6D3E3"></span>
<img src="img/namaste.jpg" alt="Тетяна Тосенко медитує" style="position: relative; display: block; width: 100%; aspect-ratio: 4 / 5; object-fit: cover; object-position: 50% 30%; border-radius: 999px 999px 32px 32px">
<span class="bob" style="position: absolute; left: -14px; top: 30%; animation-duration: 3s">{fairy(90)}</span>
</div>
</section>
<section style="background: #F3EEFC; padding-top: 88px; padding-bottom: 88px">
<div class="w two" style="align-items: start">
<h2 {H2}>Як я працюю</h2>
<div style="display: flex; flex-direction: column; gap: 16px; color: #5A4756; font-size: 17px">
<p style="margin: 0">{FORMATS}</p>
<p style="margin: 0">На сесії ми разом знаходимо глибинні переконання, що заважають, і замінюємо їх на ті, що підтримують. Саме тут відбувається робота з підсвідомістю.</p>
<p style="margin: 0; display: flex; gap: 12px; align-items: flex-start">{star(18, "#6A3FD0")}<span><strong style="color: #2A1626">Сертифікат ThetaHealing® You and the Creator</strong><br>ThetaHealing® Institute of Knowledge (THInK)</span></p>
</div>
</div>
</section>
<section class="w" style="padding-top: 88px; padding-bottom: 96px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 24px">
<h2 {H2}>Ви готові зробити крок до нової якості життя?</h2>
<div style="display: flex; flex-wrap: wrap; gap: 14px">{btn("Підібрати курс", "test.html")}{btn("Отримати медитацію", "podarunok.html", "#2A1626")}</div>
</section>'''
page("pro-mene", "Про мене — Тетяна Тосенко", "Тетяна Тосенко — майстер-практик ThetaHealing®, духовний наставник, авторка курсів і медитацій для жінок.", body)

# ---------------- vidguky
FILTER_CSS = """.chip{font:inherit;font-weight:600;cursor:pointer;border-radius:999px;padding:10px 18px;min-height:44px;border:1.5px solid rgba(42,22,38,.15);background:#FFFFFF}.chip[aria-pressed=true]{background:#2A1626;color:#FFFFFF;border-color:#2A1626}
.rev{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
@media (max-width:960px){.rev{grid-template-columns:1fr}}"""
REVIEWS = [('Анна', 'Лондон, 29 років', '#D62F73', 'Дякую, Танюшо, за крутий інтенсив. Ти розкрила багато таємниць, як бути щасливою і королевою. Мені прийшло багато інсайтів: у багатьох випадках з чоловіком я поводилася неправильно. Щоб чоловік цінував, ти повинна бути для нього не мамою. Медитація твоя масштабувала мої бажання. Це було на найвищому рівні. Дякую, що ти в мене є!'), ('Анастасія', 'Франкфурт, 26 років', '#6A3FD0', 'Дякую, Танюшо! За допомогою твоїх медитацій мені вдається здійснити стрибок усередину себе. У співпраці з тобою ціную природність, сміливість, глибину, щирість і творчий підхід. Ти вмієш відчути переживання кожного й дати підтримку. Дякую тобі за цей чудовий вечір, який ми провели в жіночому колі!'), ('Софія', 'Київ, 34 роки', '#F7941D', 'Танюшо! Ти знаєш, мені вже достатньо кількох хвилин, і я змінюю свій стан, свої емоції, ставлення, а відповідно — і все інше навколо мене. Настільки круто практикувати ТЕТА, що я часто думаю, чому не зустріла тебе раніше! Хочу знову до тебе на сесію, бо щоразу після неї в мене стрибок у всіх сферах, наче в тебе ключі від нового рівня життя!')]
cards = ""
for nm, city, c, t in REVIEWS:
    cards += f'''<figure class="rcard" data-c="all" style="margin: 0; background: #FFFFFF; border-radius: 24px; padding: 26px; display: flex; flex-direction: column; gap: 16px; border-top: 6px solid {c}">
<blockquote style="margin: 0; color: #3E2A3A; line-height: 1.6">{t}</blockquote>
<figcaption style="display: flex; align-items: center; gap: 12px; margin-top: auto"><span aria-hidden="true" style="width: 40px; height: 40px; border-radius: 50%; background: {c}; color: #FFFFFF; display: flex; align-items: center; justify-content: center; font-weight: 700">{nm[0]}</span><span style="display: flex; flex-direction: column"><strong>{nm}</strong><span style="font-size: 14px; color: #6E5A69">{city}</span></span></figcaption>
</figure>'''
for i in range(3):
    cards += '''<article class="rcard" data-c="all" style="background: #FFFFFF; border-radius: 24px; padding: 24px; display: flex; flex-direction: column; gap: 12px; border: 2px dashed rgba(106,63,208,0.3); color: #6A3FD0; font-weight: 600; justify-content: center; text-align: center; min-height: 200px">[Місце для нового відгуку: скриншот або відео]</article>'''
REV_JS = """
document.querySelectorAll('.chip').forEach(function (c) {
c.addEventListener('click', function () {
document.querySelectorAll('.chip').forEach(function (o) { o.setAttribute('aria-pressed', o === c ? 'true' : 'false'); });
var f = c.dataset.f;
document.querySelectorAll('.rcard').forEach(function (r) { r.hidden = f !== 'all' && r.dataset.c !== f; });
});
});
"""
body = f'''<section class="w" style="padding-top: 32px; padding-bottom: 96px; display: flex; flex-direction: column; gap: 28px">
<h1 class="rise" {H1}>Відгуки учениць</h1>
<p class="rise d1" style="margin: 0; font-size: 19px; color: #5A4756; max-width: 32em">Слова женщин, которые прошли тета-сессии, медитации и курсы Татьяны.</p>
<div class="rev">{cards}</div>
<div style="display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 20px; background: #F3EEFC; border-radius: 28px; padding: 28px 32px">
<div style="display: flex; align-items: center; gap: 16px"><span class="bob">{fairy(70)}</span><span style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 22px">Готові почати свою історію?</span></div>
{btn("Підібрати курс", "test.html")}
</div>
</section>'''
page("vidguky", "Відгуки учениць — Тетяна Тосенко", "Відгуки учениць про курси Тетяни Тосенко.", body, FILTER_CSS, REV_JS)

# ---------------- kabinet (student area)
ICON = {
 "courses": '<path d="M4 5h11a3 3 0 0 1 3 3v11H7a3 3 0 0 1-3-3z"></path><path d="M18 8h2v11"></path>',
 "med": '<circle cx="12" cy="12" r="8"></circle><path d="M12 8v4l3 2"></path>',
 "cal": '<rect x="4" y="5" width="16" height="15" rx="2"></rect><path d="M4 10h16M9 3v4M15 3v4"></path>',
 "user": '<circle cx="12" cy="8" r="4"></circle><path d="M4 20c1.5-4 4.5-6 8-6s6.5 2 8 6"></path>',
 "shop": '<path d="M5 8h14l-1 12H6z"></path><path d="M9 8V6a3 3 0 0 1 6 0v2"></path>',
 "lock": '<rect x="5" y="10" width="14" height="10" rx="2"></rect><path d="M8 10V7a4 4 0 0 1 8 0v3"></path>',
 "play": '<path d="M8 5l11 7-11 7z"></path>',
 "check": '<path d="M5 12l5 5 9-10"></path>',
}
def ic(k, s=20):
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[k]}</svg>'
CAB_CSS = """.kprof{padding:22px 24px;display:flex;flex-direction:column;gap:16px;scroll-margin-top:130px}.kph{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:8px}
.kacc{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}.kitem{display:flex;flex-direction:column;gap:10px;padding:18px;border-radius:18px;background:#FBF7F4}
.kitem .kt{display:flex;align-items:center;gap:10px;font-weight:700}.kitem .ks{font-size:14px;color:#5A4756}.kok{font-size:13px;font-weight:700;color:#2F7A4B;background:#E6F4EA;border-radius:999px;padding:4px 10px}
.kform{display:flex;gap:8px;flex-wrap:wrap}.kform input{flex:1;min-width:180px;font:inherit;font-size:15px;padding:12px 14px;border-radius:14px;border:1.5px solid rgba(42,22,38,.16);background:#FFFFFF}
.kbtn{font:inherit;font-weight:700;font-size:15px;min-height:46px;padding:0 20px;border-radius:999px;border:none;background:#2A1626;color:#FFFFFF;cursor:pointer;text-decoration:none;display:inline-flex;align-items:center;justify-content:center}.kbtn.l{background:#FFFFFF;color:#2A1626;border:1px solid rgba(42,22,38,.14)}
.kmsg{font-size:14px;font-weight:600;min-height:1em}.knote{padding:14px 16px;border-radius:16px;font-weight:600}
@media (max-width:960px){.kacc{grid-template-columns:1fr}}
.apphead{position:sticky;top:0;z-index:20;background:rgba(251,247,244,.92);backdrop-filter:blur(10px);border-bottom:1px solid rgba(42,22,38,.08)}
.tabs2{display:flex;gap:6px;overflow-x:auto;scrollbar-width:none}.tabs2::-webkit-scrollbar{display:none}
.tab2{display:inline-flex;align-items:center;gap:8px;padding:10px 16px;border-radius:999px;font-weight:600;font-size:15px;text-decoration:none;white-space:nowrap;min-height:44px;box-sizing:border-box;color:#5A4756}.tab2:hover{background:#F3EEFC;color:#2A1626}.tab2[aria-current=page]{background:#2A1626;color:#FFFFFF}
.card2{background:#FFFFFF;border-radius:24px;border:1px solid rgba(42,22,38,.07);box-shadow:0 1px 2px rgba(42,22,38,.04)}
.g12{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:20px}.c8{grid-column:span 8}.c4{grid-column:span 4}.c7{grid-column:span 7}.c5{grid-column:span 5}
.cg3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.pb{height:8px;border-radius:8px;background:rgba(42,22,38,.08);overflow:hidden}.pb i{display:block;height:100%;border-radius:8px}
.lrow{display:grid;grid-template-columns:40px 1fr auto;gap:14px;align-items:center;padding:14px 0;border-bottom:1px solid rgba(42,22,38,.07)}.lrow:last-child{border-bottom:none}
@media (max-width:960px){.c8,.c4,.c7,.c5{grid-column:span 12}.cg3{grid-template-columns:1fr}.hideM{display:none!important}.cont{flex-direction:column;align-items:flex-start!important}.cont img{width:100%!important;height:180px!important}}"""
def ccard(color, tint, title, meta, pct, href, cta):
    return f"""<a href="{href}" class="card2" style="text-decoration: none; padding: 22px; display: flex; flex-direction: column; gap: 14px">
<span style="display: flex; align-items: center; gap: 10px"><span aria-hidden="true" style="width: 10px; height: 10px; border-radius: 50%; background: {color}"></span><span style="font-size: 14px; color: #6E5A69; font-weight: 600">{meta}</span></span>
<span style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 18px; line-height: 1.25">{title}</span>
<span class="pb" style="background: {tint}"><i style="width: {pct}%; background: {color}"></i></span>
<span style="display: flex; justify-content: space-between; font-size: 15px; font-weight: 700"><span>{pct}%</span><span style="color: {'#B35A00' if color == '#F7941D' else color}">{cta}</span></span>
</a>"""
KCSS = """body[data-page=kabinet] footer{display:none}
.khead{display:flex;align-items:center;justify-content:space-between;gap:12px;padding-top:12px;padding-bottom:12px;min-height:64px;box-sizing:border-box}
.kright{display:flex;align-items:center;gap:10px}
.kchip{display:inline-flex;align-items:center;gap:6px;background:#FFF6DC;color:#8A5A00;border-radius:999px;padding:8px 13px;font-size:14px;font-weight:800}
.kadm{font-weight:700;font-size:14px;color:#6A3FD0;text-decoration:none;padding:8px 4px}
.kava{width:40px;height:40px;border-radius:50%;background:#F6D3E3;color:#A82D63;display:flex;align-items:center;justify-content:center;font-weight:800;flex-shrink:0}
.kout{font:inherit;font-weight:600;font-size:14px;border:1px solid rgba(42,22,38,.14);background:#FFFFFF;border-radius:999px;padding:0 14px;min-height:40px;cursor:pointer;color:#2A1626}
@media (max-width:640px){body[data-page=kabinet],body[data-page=urok]{zoom:.88}}
main.kmain{padding-top:40px;padding-bottom:80px;display:flex;flex-direction:column;gap:30px}
.khi h1{margin:0;font-family:Unbounded,sans-serif;font-weight:500;font-size:clamp(26px,3.4vw,38px);letter-spacing:-.03em;line-height:1.1}
.kstats{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px}
.kstats span{display:inline-flex;align-items:center;gap:7px;background:#FFFFFF;border:1px solid rgba(42,22,38,.08);border-radius:999px;padding:7px 13px;font-size:14px;font-weight:700;color:#3E2A3A}
.kstats b{font-size:16px}
.khero{--c:#6A3FD0;position:relative;overflow:hidden;border-radius:32px;padding:34px;min-height:250px;box-sizing:border-box;color:#FFFFFF;background:radial-gradient(120% 140% at 100% 0%,color-mix(in srgb,var(--c) 55%,#FFFFFF) 0%,var(--c) 45%,color-mix(in srgb,var(--c) 55%,#2A1626) 100%);display:grid;grid-template-columns:minmax(0,1fr) auto;gap:28px;align-items:center;box-shadow:0 30px 60px -34px color-mix(in srgb,var(--c) 80%,#000)}
.khero::after{content:"";position:absolute;width:420px;height:420px;border-radius:50%;right:-140px;bottom:-220px;background:rgba(255,255,255,.1);pointer-events:none}
.khero>*{position:relative;z-index:1}
.kh1{display:flex;flex-direction:column;gap:12px;min-width:0}
.keb{font-size:14px;font-weight:800;opacity:.85;letter-spacing:.02em}
.kht{margin:0;font-family:Unbounded,sans-serif;font-weight:500;font-size:clamp(24px,3vw,34px);line-height:1.12;letter-spacing:-.02em;text-wrap:balance}
.khl{font-size:17px;opacity:.92;display:flex;align-items:center;gap:8px}
.kbar{height:8px;border-radius:8px;background:rgba(255,255,255,.25);overflow:hidden;max-width:420px;margin-top:4px}.kbar i{display:block;height:100%;border-radius:8px;background:#FFFFFF;transition:width .8s cubic-bezier(.2,.8,.2,1)}
.kgo{align-self:flex-start;margin-top:8px;display:inline-flex;align-items:center;gap:10px;background:#FFFFFF;color:#2A1626;text-decoration:none;font-weight:800;font-size:16px;border-radius:999px;padding:0 26px 0 20px;min-height:56px;transition:transform .2s,box-shadow .2s}
.kgo:hover{transform:translateY(-2px);box-shadow:0 14px 28px -12px rgba(0,0,0,.4)}
.kgo i{width:32px;height:32px;border-radius:50%;background:var(--c);color:#FFFFFF;display:flex;align-items:center;justify-content:center;padding-left:2px;box-sizing:border-box}
.kgo2{color:#FFFFFF;font-weight:700;text-decoration:underline;text-underline-offset:4px;margin-left:16px}
.kring{position:relative;width:150px;height:150px}
.kring svg{width:150px;height:150px;transform:rotate(-90deg)}
.kring b{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:Unbounded,sans-serif;font-weight:500;font-size:34px;line-height:1}
.kring b small{font-family:Manrope,sans-serif;font-size:13px;font-weight:700;opacity:.8;margin-top:6px}
.kfairy{position:absolute;right:-8px;top:-30px}
.ksec{display:flex;flex-direction:column;gap:14px}
.ksh{display:flex;justify-content:space-between;align-items:baseline;gap:12px}
.ksh h2{margin:0;font-family:Unbounded,sans-serif;font-weight:500;font-size:22px}
.ksh a{font-weight:700;color:#6A3FD0;text-decoration:none;font-size:15px}
.kgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.kcard{--c:#6A3FD0;display:flex;flex-direction:column;border-radius:26px;overflow:hidden;background:#FFFFFF;border:1px solid rgba(42,22,38,.07);text-decoration:none;transition:transform .25s,box-shadow .25s}
.kcard:hover{transform:translateY(-4px);box-shadow:0 22px 40px -26px rgba(42,22,38,.5)}
.kcov{position:relative;height:118px;background:linear-gradient(135deg,var(--c),color-mix(in srgb,var(--c) 50%,#2A1626));color:#FFFFFF;padding:18px 20px;box-sizing:border-box;display:flex;align-items:flex-end;justify-content:space-between;overflow:hidden}
.kcov::before{content:"";position:absolute;width:160px;height:160px;border-radius:50%;right:-40px;top:-70px;background:rgba(255,255,255,.14)}
.kcov b{position:relative;font-family:Unbounded,sans-serif;font-weight:500;font-size:34px;line-height:1}
.kcov small{position:relative;font-size:13px;font-weight:800;background:rgba(255,255,255,.2);border-radius:999px;padding:5px 10px}
.kbody{padding:16px 20px 20px;display:flex;flex-direction:column;gap:10px;flex:1}
.kbody strong{font-family:Unbounded,sans-serif;font-weight:500;font-size:17px;line-height:1.25;color:#2A1626}
.kbody span{font-size:14px;color:#6E5A69;font-weight:600;margin-top:auto}
.kscroll{display:flex;gap:12px;overflow-x:auto;scrollbar-width:none;padding-bottom:4px;margin:0 -4px;padding-left:4px;padding-right:4px}.kscroll::-webkit-scrollbar{display:none}
.kshop{--c:#6A3FD0;flex:0 0 230px;display:flex;flex-direction:column;gap:10px;padding:18px;border-radius:22px;background:#FFFFFF;border:1.5px dashed color-mix(in srgb,var(--c) 35%,transparent);text-decoration:none;transition:transform .25s,background .25s}
.kshop:hover{transform:translateY(-3px);background:color-mix(in srgb,var(--c) 6%,#FFFFFF)}
.kshop i{width:38px;height:38px;border-radius:12px;background:color-mix(in srgb,var(--c) 15%,#FFFFFF);color:var(--c);display:flex;align-items:center;justify-content:center}
.kshop b{font-size:15px;line-height:1.3;color:#2A1626}.kshop span{font-size:13px;color:#6E5A69;font-weight:600}
.ktri{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.ktile{position:relative;overflow:hidden;border-radius:26px;padding:24px;display:flex;flex-direction:column;gap:10px;min-height:190px;box-sizing:border-box;text-decoration:none}
.ktile .kt1{font-size:13px;font-weight:800;opacity:.8;letter-spacing:.02em}
.ktile .kt2{font-family:Unbounded,sans-serif;font-weight:500;font-size:20px;line-height:1.2}
.ktile .kt3{font-size:15px;opacity:.85}
.ktile .kact{margin-top:auto;align-self:flex-start;display:inline-flex;align-items:center;gap:8px;font-weight:800;font-size:15px;border-radius:999px;padding:10px 16px}
.kmoon{background:#2A1626;color:#FFFFFF}
.kmed{background:linear-gradient(135deg,#6A3FD0,#3B1F7A);color:#FFFFFF}.kmed .kact{background:#FFFFFF;color:#3B1F7A}
.ksess{background:#FFFFFF;border:1px solid rgba(42,22,38,.07);color:#2A1626}.ksess .kact{background:#2A1626;color:#FFFFFF}
.kbk{display:flex;align-items:center;gap:8px;font-size:14px;font-weight:700;background:#FFF6DC;color:#8A5A00;border-radius:12px;padding:8px 10px}
.kprof{padding:8px 22px;scroll-margin-top:90px}
.krow{display:flex;align-items:center;gap:14px;padding:14px 0;border-bottom:1px solid rgba(42,22,38,.07);flex-wrap:wrap}.krow:last-child{border-bottom:none}
.krow>i{width:42px;height:42px;border-radius:14px;background:#F3EEFC;color:#6A3FD0;display:flex;align-items:center;justify-content:center;flex-shrink:0}
.krow .kname{flex:1;min-width:140px;display:flex;flex-direction:column}.krow .kname b{font-size:15px}.krow .kname small{font-size:14px;color:#6E5A69}
.kok{font-size:13px;font-weight:800;color:#2F7A4B;background:#E6F4EA;border-radius:999px;padding:6px 12px}
.kform{display:flex;gap:8px;flex-wrap:wrap;width:100%}.kform input{flex:1;min-width:180px;font:inherit;font-size:15px;padding:12px 14px;border-radius:14px;border:1.5px solid rgba(42,22,38,.16);background:#FFFFFF}
.kbtn{font:inherit;font-weight:700;font-size:14px;min-height:42px;padding:0 18px;border-radius:999px;border:none;background:#2A1626;color:#FFFFFF;cursor:pointer;text-decoration:none;display:inline-flex;align-items:center;justify-content:center}.kbtn.l{background:#FFFFFF;color:#2A1626;border:1px solid rgba(42,22,38,.14)}
.kmsg{font-size:14px;font-weight:600;width:100%}.kmsg:empty{display:none}.knote{padding:12px 14px;border-radius:14px;font-weight:700;margin-top:12px}
.kskel{border-radius:32px;min-height:250px;background:linear-gradient(90deg,#F1EBE7 0%,#F8F3F0 50%,#F1EBE7 100%);background-size:200% 100%;animation:kshim 1.3s linear infinite}
@keyframes kshim{from{background-position:200% 0}to{background-position:-200% 0}}
@media (max-width:960px){
.khero{grid-template-columns:1fr;padding:26px 22px 24px;border-radius:28px}
.kring{position:absolute;right:16px;top:18px;width:84px;height:84px}.kring svg{width:84px;height:84px}.kring b{font-size:19px}.kring b small{display:none}
.kfairy{display:none}
.kh1{padding-right:84px}.kgo{width:100%;justify-content:center;box-sizing:border-box}.kgo2{display:none}
.kgrid,.ktri{grid-template-columns:1fr}
.kcov{height:96px}
.ktile{min-height:0}
.kchip span{display:none}
.kout{display:none}
}
.kmini{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.kpill{display:flex;align-items:center;gap:14px;padding:16px 18px;border-radius:22px;text-decoration:none;transition:transform .2s}
.kpill:hover{transform:translateY(-2px)}
.kpill .ki{width:44px;height:44px;border-radius:14px;display:flex;align-items:center;justify-content:center;font-size:22px;flex-shrink:0;background:rgba(255,255,255,.18)}
.kpill b{display:block;font-size:15px}.kpill small{font-size:13px;opacity:.8}
.kpill.kmed{background:linear-gradient(135deg,#6A3FD0,#3B1F7A);color:#FFFFFF}
.kpill.ksess{background:#FFFFFF;border:1px solid rgba(42,22,38,.08);color:#2A1626}.kpill.ksess .ki{background:#F3EEFC}
.kprofw{padding:0;overflow:hidden}.kprofw>summary{cursor:pointer;list-style:none;padding:16px 22px;font-weight:700;color:#6E5A69;display:flex;justify-content:space-between}.kprofw>summary::after{content:"+";font-size:20px;line-height:1}.kprofw[open]>summary::after{content:"−"}.kprofw>summary::-webkit-details-marker{display:none}
@media (max-width:960px){.kmini{grid-template-columns:1fr}}
@media (prefers-reduced-motion:reduce){.kskel{animation:none}}"""
body = f"""<div class="apphead">
<div class="w khead">
<a href="index.html" style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 17px; text-decoration: none; white-space: nowrap">Татьяна Тосенко</a>
<div class="kright">
<span id="kstreak" class="kchip" hidden title="Дней подряд с уроками">🔥 <b>0</b><span>дн. подряд</span></span>
<a id="kadm" class="kadm" href="/admin" hidden>Админка</a>
<span id="kava" class="kava" aria-hidden="true">А</span>
<button type="button" id="kout" class="kout">Выйти</button>
</div>
</div>
</div>
<main class="w kmain">
<div class="khi"><h1><span id="greet">Добрый день</span>, <span id="kname">…</span></h1><div id="kstats" class="kstats"></div></div>
<section id="kcont" class="kskel" aria-busy="true"></section>
<section class="ksec" id="kmine" hidden><div class="ksh"><h2>Мои курсы</h2></div><div id="kcourses" class="kgrid"></div></section>
<section class="ksec" id="kmore" hidden><div class="ksh"><h2>Открыть ещё</h2><a href="index.html#branches">Все курсы</a></div><div id="kshop" class="kscroll"></div></section>
<div class="kmini">
<a class="kpill kmed" href="meditatsiya.html"><span class="ki">🎧</span><span><b>Медитация в подарок</b><small>Слушать с ускорением и перемоткой</small></span></a>
<a class="kpill ksess" href="zapys.html"><span class="ki">🔮</span><span><b>Тета-разбор с Татьяной</b><small id="bklist">Записаться на удобное время</small></span></a>
</div>
<details class="card2 kprofw"><summary>Настройки входа</summary><section id="profile" class="kprof" hidden><div id="kprof"></div></section></details>
</main>"""
CAB_JS = """
var now = new Date(), h = now.getHours();
document.getElementById('greet').textContent = h < 5 ? 'Доброй ночи' : h < 12 ? 'Доброе утро' : h < 18 ? 'Добрый день' : 'Добрый вечер';
document.getElementById('kout').addEventListener('click', function () { if (window.TT && TT.on) TT.signOut(); else location.href = '/'; });
"""
page("kabinet", "Личный кабинет — Татьяна Тосенко", "Личный кабинет ученицы.", body, CAB_CSS + KCSS, CAB_JS, plain=True, robots='<meta name="robots" content="noindex">\n')

# ---------------- registration (refined)
REG_CSS = """.reg2{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:56px;align-items:stretch}
.regpic{position:relative;border-radius:32px;overflow:hidden;min-height:640px}
.regmini{display:none}
.inp{font:inherit;font-size:16px;padding:13px 16px;min-height:50px;box-sizing:border-box;border-radius:14px;border:1.5px solid rgba(42,22,38,.16);background:#FFFFFF;color:#2A1626;width:100%;transition:border-color .2s ease,box-shadow .2s ease}.inp:focus{outline:none;border-color:#6A3FD0;box-shadow:0 0 0 4px rgba(106,63,208,.12)}
.sbtn{font:inherit;font-weight:600;font-size:15px;min-height:50px;border-radius:14px;border:1.5px solid rgba(42,22,38,.14);background:#FFFFFF;color:#2A1626;cursor:pointer;display:flex;align-items:center;justify-content:center;gap:10px;transition:border-color .2s ease,background .2s ease}.sbtn:hover{border-color:#2A1626;background:#FBF7F4}
.lbl{display:flex;flex-direction:column;gap:6px;font-weight:600;font-size:14px}
.err{font-weight:600;font-size:14px;color:#B3261E;min-height:0}
@media (max-width:960px){.reg2{grid-template-columns:1fr;gap:0}.regpic{display:none}.regmini{display:flex}}"""
TG = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><path d="M21 4L3 11l6 2 2 6 3-4 5 4z"></path><path d="M9 13l12-9"></path></svg>'
MAIL = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"></rect><path d="M3 7l9 6 9-6"></path></svg>'
body = f"""<header class="w" style="display: flex; align-items: center; justify-content: space-between; gap: 16px; padding-top: 22px; padding-bottom: 22px">
<a href="index.html" style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 18px; text-decoration: none; white-space: nowrap">Тетяна Тосенко</a>
<a href="index.html#branches" style="font-weight: 600; font-size: 15px; min-height: 44px; display: inline-flex; align-items: center">Усі курси</a>
</header>
<main class="w reg2" style="padding-top: 8px; padding-bottom: 80px">
<div class="regpic">
<img src="img/krislo.jpg" alt="Тетяна Тосенко" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: 55% 30%">
<div style="position: absolute; left: 20px; right: 20px; bottom: 20px; background: rgba(255,255,255,.9); backdrop-filter: blur(8px); border-radius: 22px; padding: 22px 24px; display: flex; flex-direction: column; gap: 10px">
<span class="bob" style="position: absolute; right: 14px; top: -64px">{fairy(84)}</span>
<span style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 20px; line-height: 1.2">Кабінет учениці</span>
<ul style="margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 6px; font-size: 15px; color: #5A4756">
<li style="display: flex; gap: 10px; align-items: center">{star(12, "#D62F73")}Усі курси та медитації в одному місці</li>
<li style="display: flex; gap: 10px; align-items: center">{star(12, "#6A3FD0")}Прогрес і уроки на будь-якому пристрої</li>
<li style="display: flex; gap: 10px; align-items: center">{star(12, "#F2B92A")}Практика дня за фазою місяця</li>
</ul>
</div>
</div>
<div style="display: flex; justify-content: center; align-items: center">
<div style="width: 100%; max-width: 440px; display: flex; flex-direction: column; gap: 22px">
<div class="regmini" style="align-items: center; gap: 14px; background: #FFFFFF; border: 1px solid rgba(42,22,38,.07); border-radius: 20px; padding: 12px 14px">
<img src="img/krislo.jpg" alt="" style="width: 52px; height: 52px; border-radius: 50%; object-fit: cover; object-position: 58% 28%; flex-shrink: 0">
<span style="display: flex; flex-direction: column"><strong style="font-size: 15px">Кабінет учениці</strong><span style="font-size: 14px; color: #6E5A69">Курси, медитації й прогрес в одному місці</span></span>
</div>
<div id="regform" style="display: flex; flex-direction: column; gap: 18px">
<div><h1 style="margin: 0; font-family: Unbounded, sans-serif; font-weight: 500; font-size: 28px; letter-spacing: -0.02em">Вход в кабинет</h1>
<p style="margin: 6px 0 0; color: #5A4756; font-size: 16px">Без пароля: через Telegram или по ссылке на почту. Если вы здесь впервые, аккаунт создастся сам.</p></div>
<button type="button" class="sbtn" data-quick>{TG}Войти через Telegram</button>
<div style="display: flex; align-items: center; gap: 12px; color: #6E5A69; font-size: 14px"><span style="flex: 1; height: 1px; background: rgba(42,22,38,.12)"></span>або email<span style="flex: 1; height: 1px; background: rgba(42,22,38,.12)"></span></div>
<form id="rf" novalidate style="display: flex; flex-direction: column; gap: 14px">
<label class="lbl">Ім’я<input id="rname" class="inp" type="text" autocomplete="given-name" placeholder="Як до вас звертатися"></label>
<label class="lbl">Email<input id="remail" class="inp" type="email" autocomplete="email" placeholder="name@mail.com"></label>
<label style="display: flex; gap: 12px; align-items: flex-start; font-size: 14px; line-height: 1.5; color: #5A4756; cursor: pointer"><input id="rok" type="checkbox" style="width: 20px; height: 20px; margin: 1px 0 0; accent-color: #6A3FD0; flex-shrink: 0"><span>Я приймаю <a href="oferta.html" target="_blank" style="color: #6A3FD0">оферту</a> та <a href="oferta.html#dani" target="_blank" style="color: #6A3FD0">політику конфіденційності</a></span></label>
<span id="rerr" class="err" role="alert"></span>
<button type="submit" style="font: inherit; font-weight: 700; font-size: 16px; min-height: 54px; border-radius: 999px; border: none; background: #2A1626; color: #FFFFFF; cursor: pointer">Получить ссылку для входа</button>
</form>
</div>
<div id="regdone" hidden class="rise" role="status" style="display: flex; flex-direction: column; align-items: flex-start; gap: 16px">
<span class="bob">{fairy(110)}</span>
<h1 style="margin: 0; font-family: Unbounded, sans-serif; font-weight: 500; font-size: 28px; letter-spacing: -0.02em">Проверьте почту<span id="rwho"></span></h1>
<p style="margin: 0; color: #5A4756">Мы отправили ссылку для входа на <strong id="rmail">вашу почту</strong>. Нажмите её, и вы в кабинете. Письма нет? Загляните в «Спам» или «Промоакции».</p>
{btn("Перейти в кабінет", "kabinet.html", "#2A1626")}
</div>
</div>
</div>
</main>"""
REG_JS = """
function done() {
var n = document.getElementById('rname').value.trim();
if (n) document.getElementById('rwho').textContent = ', ' + n;
var em = document.getElementById('remail').value.trim();
if (em) document.getElementById('rmail').textContent = em;
document.getElementById('regform').hidden = true;
document.getElementById('regdone').hidden = false;
window.scrollTo({top: 0, behavior: 'smooth'});
}
if (window.TT && TT.on) {
TT.session().then(function (s) { if (s) location.replace('/' + (new URLSearchParams(location.search).get('next') || 'kabinet')); }).catch(function () {});
}
document.querySelector('[data-quick]').addEventListener('click', function () {
if (window.TT && TT.on) TT.tgLogin(this); else done();
});
document.getElementById('rf').addEventListener('submit', function (e) {
e.preventDefault();
var err = document.getElementById('rerr'), btn = this.querySelector('button[type=submit]');
var em = document.getElementById('remail').value.trim();
if (!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(em)) { err.textContent = 'Перевірте email: схоже, в адресі помилка.'; return; }
if (!document.getElementById('rok').checked) { err.textContent = 'Поставьте отметку согласия.'; return; }
err.textContent = '';
if (window.TT && TT.on) {
btn.disabled = true;
TT.emailLogin(em, document.getElementById('rname').value.trim()).then(done).catch(function (x) { btn.disabled = false; err.textContent = x.message; });
} else done();
});
"""
page("reyestratsiia", "Вход в кабинет — Татьяна Тосенко", "Вход в личный кабинет ученицы.", body, REG_CSS, REG_JS, plain=True, robots='<meta name="robots" content="noindex">\n')
print("ok")

# ---------------- zapys
ZCSS = '.zgrid{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,4fr);gap:32px;align-items:start}.zgrid>*{min-width:0}\n.step{background:#FFFFFF;border-radius:28px;padding:28px;display:flex;flex-direction:column;gap:18px;min-width:0}.step>legend{float:left;width:100%}.step>legend+*{clear:both}\n.sth{display:flex;align-items:center;gap:12px;font-family:Unbounded,sans-serif;font-weight:500;font-size:20px;margin:0}.sth i{font-style:normal;width:32px;height:32px;border-radius:50%;background:#F3EEFC;color:#6A3FD0;display:inline-flex;align-items:center;justify-content:center;font-size:15px}\n.svs{display:grid;grid-template-columns:1fr 1fr;gap:12px}.sv input,.chip input{position:absolute;opacity:0;pointer-events:none}\n.svc{display:grid;grid-template-columns:1fr auto;gap:4px 12px;border:1.5px solid rgba(42,22,38,.12);border-radius:20px;padding:16px 18px;cursor:pointer;transition:border-color .2s,background .2s;height:100%;box-sizing:border-box}\n.svp{font-weight:700;text-align:right}.svd{grid-column:1/-1;font-size:14px;color:#5A4756}.svm{grid-column:1/-1;font-size:13px;color:#6A3FD0;font-weight:600}\n.sv input:checked+.svc{border-color:#6A3FD0;background:#F8F5FE;box-shadow:0 0 0 3px rgba(106,63,208,.12)}.sv input:focus-visible+.svc,.chip input:focus-visible+span{outline:2px solid #6A3FD0;outline-offset:2px}\n.days{display:flex;gap:8px;overflow-x:auto;padding-bottom:6px;scrollbar-width:none}.chip{position:relative;flex-shrink:0}\n.chip span{display:flex;flex-direction:column;align-items:center;justify-content:center;min-width:62px;min-height:68px;border-radius:18px;border:1.5px solid rgba(42,22,38,.12);cursor:pointer;font-size:13px;color:#5A4756;transition:all .2s}.chip b{font-size:19px;color:#2A1626}\n.chip input:checked+span{background:#2A1626;border-color:#2A1626;color:#FFFFFF}.chip input:checked+span b{color:#FFFFFF}.chip input:disabled+span{opacity:.35;cursor:not-allowed;text-decoration:line-through}\n.times{display:flex;flex-wrap:wrap;gap:8px}.times .chip span{min-height:46px;min-width:84px;flex-direction:row;font-size:15px;font-weight:600;color:#2A1626}\n.sum{position:sticky;top:96px;background:#2A1626;color:#FFFFFF;border-radius:28px;padding:26px;display:flex;flex-direction:column;gap:14px}\n.sum dl{margin:0;display:grid;grid-template-columns:auto 1fr;gap:8px 14px;font-size:15px}.sum dt{color:rgba(255,255,255,.65)}.sum dd{margin:0;text-align:right;font-weight:600}\n@media (max-width:960px){.zgrid{grid-template-columns:1fr}.svs{grid-template-columns:1fr}.sum{position:static}.step{padding:20px;border-radius:22px}}'
ZJS = '\nvar TG = \'https://t.me/Tatyanatosenko\';\nvar MON = [\'січ\',\'лют\',\'бер\',\'квіт\',\'трав\',\'черв\',\'лип\',\'серп\',\'вер\',\'жовт\',\'лист\',\'груд\'], WD = [\'нд\',\'пн\',\'вт\',\'ср\',\'чт\',\'пт\',\'сб\'];\nvar MONG = [\'січня\',\'лютого\',\'березня\',\'квітня\',\'травня\',\'червня\',\'липня\',\'серпня\',\'вересня\',\'жовтня\',\'листопада\',\'грудня\'];\nvar SL = [\'10:00\',\'12:00\',\'15:00\',\'18:00\',\'20:00\'];\nvar q = new URLSearchParams(location.search).get(\'s\');\nif (q) { var r = document.querySelector(\'input[name=sv][value="\' + q + \'"]\'); if (r) r.checked = true; }\nvar days = document.getElementById(\'days\'), times = document.getElementById(\'times\'), now = new Date();\nfunction busy(i, t) { return ((i * 7 + t.length * 3 + parseInt(t)) % 5) === 0; }\nfor (var i = 1; i <= 14; i++) {\nvar d = new Date(now); d.setDate(now.getDate() + i);\nvar off = d.getDay() === 0;\nvar l = document.createElement(\'label\'); l.className = \'chip\';\nl.innerHTML = \'<input type="radio" name="day" value="\' + i + \'"\' + (off ? \' disabled\' : \'\') + \'><span>\' + WD[d.getDay()] + \'<b>\' + d.getDate() + \'</b>\' + MON[d.getMonth()] + \'</span>\';\nl.querySelector(\'input\').dataset.label = d.getDate() + \' \' + MONG[d.getMonth()] + \', \' + WD[d.getDay()];\ndays.appendChild(l);\n}\nfunction drawTimes(di) {\ntimes.innerHTML = \'\';\nSL.forEach(function (t) {\nvar l = document.createElement(\'label\'); l.className = \'chip\';\nl.innerHTML = \'<input type="radio" name="tm" value="\' + t + \'"\' + (di && busy(+di, t) ? \' disabled\' : \'\') + \'><span>\' + t + \'</span>\';\ntimes.appendChild(l);\n});\n}\ndrawTimes(0);\nfunction v(n) { var e = document.querySelector(\'input[name=\' + n + \']:checked\'); return e; }\nfunction upd() {\nvar s = v(\'sv\'), d = v(\'day\'), t = v(\'tm\');\ndocument.getElementById(\'s1\').textContent = s ? s.dataset.name : \'—\';\ndocument.getElementById(\'s4\').textContent = s ? s.dataset.price : \'—\';\ndocument.getElementById(\'s2\').textContent = d ? d.dataset.label : \'оберіть день\';\ndocument.getElementById(\'s3\').textContent = t ? t.value : \'оберіть час\';\n}\ndocument.getElementById(\'zf\').addEventListener(\'change\', function (e) {\nif (e.target.name === \'day\') { var keep = v(\'tm\'); drawTimes(e.target.value); if (keep) { var k = times.querySelector(\'input[value="\' + keep.value + \'"]\'); if (k && !k.disabled) k.checked = true; } }\nupd();\n});\nupd();\ndocument.getElementById(\'zf\').addEventListener(\'submit\', function (e) {\ne.preventDefault();\nvar err = document.getElementById(\'zerr\'), s = v(\'sv\'), d = v(\'day\'), t = v(\'tm\');\nvar nm = document.getElementById(\'zn\').value.trim(), ct = document.getElementById(\'zc\').value.trim();\nif (!d) { err.textContent = \'Оберіть день запису.\'; return; }\nif (!t) { err.textContent = \'Оберіть зручний час.\'; return; }\nif (!nm) { err.textContent = \'Вкажіть, як до вас звертатися.\'; return; }\nif (ct.length < 4) { err.textContent = \'Вкажіть Telegram або телефон, щоб Тетяна могла підтвердити запис.\'; return; }\nif (!document.getElementById(\'zok\').checked) { err.textContent = \'Поставте позначку згоди.\'; return; }\nerr.textContent = \'\';\nvar b = {s: s.dataset.name, p: s.dataset.price, d: d.dataset.label, t: t.value, n: nm, c: ct};\nif (!(window.TT && TT.on)) { try { var l = JSON.parse(localStorage.getItem(\'tt_book\') || \'[]\'); l.push(b); localStorage.setItem(\'tt_book\', JSON.stringify(l)); } catch (x) {} }\nvar msg = \'Вітаю, Тетяно! Мене звати \' + nm + \'. Записалася на сайті: \' + b.s + \' (\' + b.p + \'), \' + b.d + \' о \' + b.t + \' за Києвом. Мій контакт: \' + ct + \'.\';\nvar qq = document.getElementById(\'zq\').value.trim(); if (qq) msg += \' Запит: \' + qq;\ndocument.getElementById(\'ztg\').href = TG + \'?text=\' + encodeURIComponent(msg);\ndocument.getElementById(\'zsum\').textContent = b.s + \', \' + b.d + \' о \' + b.t + \' (за Києвом)\';\nvar fin = function () {\ndocument.getElementById(\'zf\').hidden = true;\ndocument.getElementById(\'zdone\').hidden = false;\nwindow.scrollTo({top: 0, behavior: \'smooth\'});\n};\nif (window.TT && TT.on) {\nvar sbt = this.querySelector(\'button[type=submit]\'); sbt.disabled = true;\nTT.booking({service: b.s, price: b.p, day: b.d, time: b.t, name: nm, contact: ct, note: qq}).then(fin).catch(function (x) { sbt.disabled = false; err.textContent = x.message; });\n} else fin();\n});\n'
body = f'<section class="w" style="padding-top: 16px; padding-bottom: 96px; display: flex; flex-direction: column; gap: 28px">\n<div style="display: flex; align-items: center; gap: 18px">\n<span class="bob" style="flex-shrink: 0">{fairy(76)}</span>\n<div><h1 {H2}>Запис на сесію</h1><p style="margin: 8px 0 0; color: #5A4756">Онлайн, у Zoom або Telegram. Тетяна підтвердить запис особисто.</p></div>\n</div>\n<form id="zf" class="zgrid" novalidate>\n<div style="display: flex; flex-direction: column; gap: 16px">\n<div class="step" role="group"><div class="sth"><i>1</i>Що обираєте</div><div class="svs"><label class="sv"><input type="radio" name="sv" value="razbor" data-name="Тета-разбор" data-price="5 000 ₴" checked><span class="svc"><strong>Тета-разбор</strong><span class="svp">5 000 ₴</span><span class="svd">Находим убеждения, которые мешают, и меняем их на новые. Работа с вашим запросом.</span></span></label><label class="sv"><input type="radio" name="sv" value="matrix" data-name="Разбор матрицы судьбы" data-price="3 500 ₴"><span class="svc"><strong>Разбор матрицы судьбы</strong><span class="svp">3 500 ₴</span><span class="svd">Таланты, предназначение и повторяющиеся сценарии по дате рождения.</span></span></label><label class="sv"><input type="radio" name="sv" value="neuro" data-name="Нейрографика под запрос" data-price="2 000 ₴"><span class="svc"><strong>Нейрографика под запрос</strong><span class="svp">2 000 ₴</span><span class="svd">Рисуем ваш запрос и мягко перестраиваем его в нужную сторону.</span></span></label></div></div>\n<div class="step" role="group"><div class="sth"><i>2</i>Дата й час (за Києвом)</div>\n<div class="days" id="days" role="radiogroup" aria-label="Дата"></div>\n<div class="times" id="times" role="radiogroup" aria-label="Час"></div>\n</div>\n<div class="step" role="group"><div class="sth"><i>3</i>Як з вами зв’язатися</div>\n<label class="lbl">Ім’я<input id="zn" class="inp" autocomplete="given-name" placeholder="Як до вас звертатися"></label>\n<label class="lbl">Telegram або телефон<input id="zc" class="inp" autocomplete="tel" placeholder="@нік або +380…"></label>\n<label class="lbl">З чим хочете попрацювати <span style="font-weight: 400; color: #6E5A69">(необов’язково)</span><textarea id="zq" class="inp" rows="3" style="resize: vertical; min-height: 90px" placeholder="Кілька слів про ваш запит"></textarea></label>\n<label style="display: flex; gap: 12px; align-items: flex-start; font-size: 14px; color: #5A4756; cursor: pointer"><input id="zok" type="checkbox" style="width: 20px; height: 20px; margin: 1px 0 0; accent-color: #6A3FD0; flex-shrink: 0"><span>Погоджуюся з <a href="oferta.html#dani" target="_blank" style="color: #6A3FD0">політикою конфіденційності</a></span></label>\n</div>\n</div>\n<aside class="sum" aria-live="polite">\n<span style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 20px">Ваш запис</span>\n<dl><dt>Послуга</dt><dd id="s1">—</dd><dt>Дата</dt><dd id="s2">оберіть день</dd><dt>Час</dt><dd id="s3">оберіть час</dd></dl>\n<div style="height: 1px; background: rgba(255,255,255,.15)"></div>\n<div style="display: flex; justify-content: space-between; align-items: baseline"><span style="color: rgba(255,255,255,.65)">До сплати</span><span id="s4" style="font-family: Unbounded, sans-serif; font-size: 28px; color: #F2B92A">—</span></div>\n<span id="zerr" role="alert" style="color: #FFB4C8; font-weight: 600; font-size: 14px"></span>\n<button type="submit" style="font: inherit; font-weight: 700; font-size: 16px; min-height: 56px; border-radius: 999px; border: none; background: #D62F73; color: #FFFFFF; cursor: pointer">Записатися</button>\n<span style="font-size: 13px; color: rgba(255,255,255,.65)">Оплата після підтвердження. Перенести можна за 24 години.</span>\n</aside>\n</form>\n<div id="zdone" hidden class="rise step" role="status" style="max-width: 640px; align-self: center; align-items: flex-start">\n<span class="bob">{fairy(100)}</span>\n<h2 {H2}>Ви записані!</h2>\n<p id="zsum" style="margin: 0; font-size: 18px"></p>\n<p style="margin: 0; color: #5A4756">Тетяна напише вам для підтвердження. Щоб усе відбулося швидше, надішліть їй повідомлення в Telegram — текст уже готовий.</p>\n<div style="display: flex; flex-wrap: wrap; gap: 12px">\n<a id="ztg" href="https://t.me/Tatyanatosenko" target="_blank" rel="noopener" class="btn" style="background: #229ED9; color: #FFFFFF; text-decoration: none; border-radius: 999px; padding: 16px 26px; font-weight: 700; min-height: 54px; box-sizing: border-box; display: inline-flex; align-items: center; gap: 10px"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><path d="M21 4L3 11l6 2 2 6 3-4 5 4z"></path><path d="M9 13l12-9"></path></svg>Написати Тетяні</a>\n{btn("Мої записи в кабінеті", "kabinet.html#mybook", "#2A1626")}\n</div>\n</div>\n</section>'
page("zapys", "Запис на тета-сесію — Тетяна Тосенко", "Оберіть діагностику або тета-сесію з Тетяною Тосенко та зручний час.", body, REG_CSS + ZCSS, ZJS)

# ---------------- lesson page (filled by the site script)
UROK_CSS = CAB_CSS + """body[data-page=urok] footer{display:none}
#ubox{--c:#6A3FD0}
.lessontop{display:flex;align-items:center;gap:18px;padding-top:10px;padding-bottom:10px;min-height:64px;box-sizing:border-box}
@media (max-width:640px){body[data-page=urok]{zoom:.88}}
.uback{display:inline-flex;align-items:center;gap:6px;font-weight:600;font-size:15px;text-decoration:none;color:#5A4756;white-space:nowrap;min-height:44px;padding-right:6px}
.uback:hover{color:#2A1626}
.ucourse{flex:1;min-width:0;display:flex;flex-direction:column;gap:7px}
.ucourse b{font-family:Unbounded,sans-serif;font-weight:500;font-size:15px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.uprog{display:block;height:6px;border-radius:6px;background:rgba(42,22,38,.08);overflow:hidden;max-width:420px}.uprog i{display:block;height:100%;width:0;border-radius:6px;transition:width .7s cubic-bezier(.2,.8,.2,1)}
.upct{font-weight:700;font-size:14px;color:#6E5A69;white-space:nowrap;font-variant-numeric:tabular-nums}
.ulistbtn{display:none;font:inherit;font-weight:700;font-size:14px;align-items:center;gap:8px;border:1px solid rgba(42,22,38,.14);background:#FFFFFF;border-radius:999px;padding:0 14px;min-height:44px;cursor:pointer;color:#2A1626}
.ugrid{display:grid;grid-template-columns:minmax(0,1fr) 360px;gap:36px;align-items:start}
.umain{display:flex;flex-direction:column;gap:24px;min-width:0}
.uhead{display:flex;flex-direction:column;gap:12px}
.ueyebrow{display:inline-flex;align-items:center;gap:9px;font-size:14px;font-weight:700;color:#6E5A69}
.ueyebrow i{width:9px;height:9px;border-radius:50%;flex-shrink:0}
.utitle{margin:0;font-family:Unbounded,sans-serif;font-weight:500;font-size:clamp(26px,3.1vw,40px);line-height:1.12;letter-spacing:-.025em;text-wrap:balance}
.uchips{display:flex;flex-wrap:wrap;gap:8px}
.uchips span{display:inline-flex;align-items:center;gap:6px;font-size:13px;font-weight:700;color:#5A4756;background:#FFFFFF;border:1px solid rgba(42,22,38,.08);border-radius:999px;padding:6px 12px}
.uchips .ok{background:#E6F4EA;border-color:transparent;color:#2F7A4B}
.uplayer{position:relative;aspect-ratio:16/9;border-radius:24px;overflow:hidden;background:#1B0F19;box-shadow:0 28px 60px -30px rgba(42,22,38,.55)}
.uplayer img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .8s cubic-bezier(.2,.8,.2,1),opacity .3s}
.uplayer:hover img{transform:scale(1.03)}
.ustart{position:absolute;inset:0;border:0;padding:0;cursor:pointer;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;background:radial-gradient(circle at 50% 50%,rgba(27,15,25,.05),rgba(27,15,25,.5));color:#FFFFFF;font:inherit}
.uplay{width:88px;height:88px;border-radius:50%;background:#FFFFFF;color:#2A1626;display:flex;align-items:center;justify-content:center;padding-left:5px;box-sizing:border-box;box-shadow:0 0 0 12px rgba(255,255,255,.18),0 14px 34px rgba(0,0,0,.3);transition:transform .3s cubic-bezier(.2,.8,.2,1),box-shadow .3s}
.ustart:hover .uplay,.ustart:focus-visible .uplay{transform:scale(1.07);box-shadow:0 0 0 18px rgba(255,255,255,.16),0 18px 40px rgba(0,0,0,.35)}
.uhint{font-weight:700;font-size:15px;text-shadow:0 1px 10px rgba(0,0,0,.45)}
.uplayer iframe,.uplayer video{position:absolute;inset:0;width:100%;height:100%;border:0;background:#000}
.uaudio{--p:0%;position:relative;overflow:hidden;border-radius:24px;padding:22px 24px;color:#FFFFFF;background:linear-gradient(135deg,#2A1626 0%,#3A1D35 55%,#2A1626 100%);display:flex;flex-direction:column;gap:16px;box-shadow:0 28px 60px -32px rgba(42,22,38,.6)}
.uaudio::before{content:"";position:absolute;width:280px;height:280px;border-radius:50%;right:-90px;top:-120px;background:var(--c);opacity:.35;filter:blur(40px);pointer-events:none}
.uaudio.big{padding:30px 30px 24px}
.uatop{display:flex;align-items:center;gap:14px;position:relative}
.uatop span:last-child{display:flex;flex-direction:column}
.uatop b{font-size:16px}.uatop small{color:#CDBFCA;font-size:13px}
.uaico{width:44px;height:44px;border-radius:14px;background:rgba(255,255,255,.1);display:flex;align-items:center;justify-content:center;flex-shrink:0}
.uawave{display:flex;align-items:center;gap:3px;height:64px;position:relative}
.uaudio.big .uawave{height:96px}
.uawave i{flex:1;min-width:2px;border-radius:3px;background:rgba(255,255,255,.18);transition:background .3s}
.uawave i.on{background:var(--c)}
.uaudio.playing .uawave i{animation:uwave 1.6s ease-in-out infinite}
.uaudio.playing .uawave i:nth-child(3n){animation-delay:-.4s}.uaudio.playing .uawave i:nth-child(3n+1){animation-delay:-.9s}
@keyframes uwave{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.72)}}
.uaseek{-webkit-appearance:none;appearance:none;width:100%;height:6px;border-radius:6px;margin:0;background:linear-gradient(90deg,#FFFFFF var(--p),rgba(255,255,255,.18) var(--p));cursor:pointer;position:relative}
.uaseek::-webkit-slider-thumb{-webkit-appearance:none;width:16px;height:16px;border-radius:50%;background:#FFFFFF;box-shadow:0 2px 8px rgba(0,0,0,.4)}
.uaseek::-moz-range-thumb{width:16px;height:16px;border:0;border-radius:50%;background:#FFFFFF}
.uactrl{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:12px;position:relative}
.uatime{font-size:13px;color:#CDBFCA;font-variant-numeric:tabular-nums}
.uabtns{display:flex;align-items:center;gap:10px}
.uactrl button{font:inherit;border:0;background:none;color:#FFFFFF;cursor:pointer;display:flex;align-items:center;justify-content:center;width:44px;height:44px;border-radius:50%}
.uactrl button:hover{background:rgba(255,255,255,.1)}
.uactrl .uapp{width:60px;height:60px;background:#FFFFFF;color:#2A1626}.uactrl .uapp:hover{background:#FFFFFF;transform:scale(1.05)}
.uarate{justify-self:end;font-weight:700!important;font-size:14px!important;width:auto!important;padding:0 12px;border-radius:999px!important;border:1px solid rgba(255,255,255,.2)!important}
.ulead{margin:0;font-size:19px;line-height:1.6;color:#3E2A3A;max-width:44em}
.utext{font-size:17.5px;line-height:1.75;color:#3E2A3A;max-width:44em}
.utext p{margin:0 0 1em}.utext p:last-child{margin-bottom:0}
.utext h3{font-family:Unbounded,sans-serif;font-weight:500;font-size:20px;margin:1.4em 0 .5em;color:#2A1626}
.utext ul{margin:0 0 1em;padding-left:1.2em}.utext li{margin:.35em 0}.utext li::marker{color:var(--c)}
.utext a{color:#6A3FD0;font-weight:700;word-break:break-all}
.uh2{margin:0 0 4px;font-family:Unbounded,sans-serif;font-weight:500;font-size:18px}
.umats{display:flex;flex-direction:column;gap:10px}
.umat{display:flex;align-items:center;gap:16px;padding:16px 18px;border-radius:20px;background:#FFFFFF;border:1px solid rgba(42,22,38,.08);text-decoration:none;transition:transform .25s,box-shadow .25s,border-color .25s}
.umat:hover{transform:translateY(-2px);box-shadow:0 14px 30px -18px rgba(42,22,38,.4);border-color:color-mix(in srgb,var(--c) 40%,transparent)}
.umico{width:48px;height:48px;border-radius:14px;flex-shrink:0;display:flex;align-items:center;justify-content:center;color:var(--c);background:color-mix(in srgb,var(--c) 13%,#FFFFFF)}
.umtx{flex:1;min-width:0;display:flex;flex-direction:column}.umtx b{font-size:16px}.umtx small{font-size:14px;color:#6E5A69}
.umgo{display:inline-flex;align-items:center;gap:6px;font-weight:700;font-size:15px;color:#6A3FD0;white-space:nowrap}
.umats.hero .umat{padding:28px;gap:22px;border-radius:24px;background:linear-gradient(135deg,color-mix(in srgb,var(--c) 14%,#FFFFFF),#FFFFFF 70%);border:1px solid color-mix(in srgb,var(--c) 25%,transparent)}
.umats.hero .umico{width:84px;height:104px;border-radius:12px 22px 22px 12px;background:var(--c);color:#FFFFFF;box-shadow:inset 6px 0 0 rgba(0,0,0,.12),0 16px 30px -14px color-mix(in srgb,var(--c) 70%,transparent)}
.umats.hero .umtx b{font-family:Unbounded,sans-serif;font-weight:500;font-size:20px;line-height:1.25}
.umats.hero .umgo{background:#2A1626;color:#FFFFFF;border-radius:999px;padding:12px 18px}
.udone{display:flex;flex-wrap:wrap;align-items:center;gap:14px;padding-top:6px}
.udnote{font-size:14px;color:#6E5A69}
.ubtn{font:inherit;font-weight:700;font-size:16px;display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:54px;padding:0 26px;border-radius:999px;border:none;cursor:pointer;background:#2A1626;color:#FFFFFF;text-decoration:none;transition:transform .2s,box-shadow .2s,background .2s}
.ubtn:hover{transform:translateY(-2px);box-shadow:0 12px 24px -10px rgba(42,22,38,.45)}
.ubtn.isdone{background:#E6F4EA;color:#2F7A4B}.ubtn.isdone:hover{box-shadow:none}
.ubtn.ghost{background:#FFFFFF;color:#2A1626;border:1px solid rgba(42,22,38,.14)}
.ubtn:disabled{opacity:.6;cursor:wait}
.ubtns{display:flex;flex-wrap:wrap;gap:10px}
.unav{display:grid;grid-template-columns:1fr 1fr;gap:14px;padding-top:8px;border-top:1px solid rgba(42,22,38,.08);margin-top:6px;padding-top:24px}
.ucard{display:flex;flex-direction:column;gap:6px;padding:18px 20px;border-radius:20px;background:#FFFFFF;border:1px solid rgba(42,22,38,.08);text-decoration:none;transition:transform .25s,box-shadow .25s,border-color .25s;min-width:0}
.ucard:hover{transform:translateY(-2px);box-shadow:0 14px 30px -18px rgba(42,22,38,.4)}
.ucard small{display:inline-flex;align-items:center;gap:4px;font-size:13px;font-weight:700;color:#6E5A69}
.ucard b{font-size:16px;line-height:1.35;overflow:hidden;text-overflow:ellipsis;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.ucard.next{text-align:right;align-items:flex-end;background:#2A1626;border-color:#2A1626}.ucard.next b{color:#FFFFFF}.ucard.next small{color:#CDBFCA}
.ucard.pulse{animation:upulse 1.4s ease 2}
@keyframes upulse{0%,100%{box-shadow:0 0 0 0 color-mix(in srgb,var(--c) 0%,transparent)}50%{box-shadow:0 0 0 8px color-mix(in srgb,var(--c) 35%,transparent)}}
.uside{position:sticky;top:96px;background:#FFFFFF;border:1px solid rgba(42,22,38,.07);border-radius:24px;overflow:hidden;display:flex;flex-direction:column;max-height:calc(100vh - 120px)}
.usidehead{display:flex;align-items:center;gap:14px;padding:20px 20px 16px;border-bottom:1px solid rgba(42,22,38,.07);background:linear-gradient(180deg,color-mix(in srgb,var(--c) 9%,#FFFFFF),#FFFFFF)}
.usidehead>div{flex:1;min-width:0;display:flex;flex-direction:column;gap:4px}
.usidehead b{font-family:Unbounded,sans-serif;font-weight:500;font-size:16px;line-height:1.25}
.usidehead small{font-size:13px;color:#6E5A69;font-weight:600}
.uring{flex-shrink:0}
.uclose{display:none;font:inherit;border:0;background:#FBF7F4;border-radius:50%;width:40px;height:40px;align-items:center;justify-content:center;cursor:pointer;color:#2A1626;flex-shrink:0}
.utrial{margin:14px 14px 0;padding:14px 16px;border-radius:16px;background:#FFF6DC;display:flex;flex-direction:column;gap:4px;font-size:14px;color:#5A4756}
.utrial b{color:#2A1626}.utrial a{font-weight:700;color:#6A3FD0}
.ulist{list-style:none;margin:0;padding:8px;overflow-y:auto;scrollbar-width:thin}
.uitem{display:flex;align-items:flex-start;gap:12px;padding:10px 12px;border-radius:14px;text-decoration:none;position:relative;transition:background .2s}
.uitem:hover{background:#FBF7F4}
.uitem.on{background:color-mix(in srgb,var(--c) 11%,#FFFFFF)}
.uitem.on::before{content:"";position:absolute;left:0;top:12px;bottom:12px;width:3px;border-radius:3px;background:var(--c)}
.unum{width:28px;height:28px;border-radius:50%;flex-shrink:0;display:flex;align-items:center;justify-content:center;font-size:13px;font-weight:700;background:#FBF7F4;color:#6E5A69;font-variant-numeric:tabular-nums}
.uitem.on .unum{background:var(--c);color:#FFFFFF}
.uitem.done .unum{background:#E6F4EA;color:#2F7A4B}
.utx{display:flex;flex-direction:column;gap:2px;min-width:0;padding-top:3px}
.utx span{font-size:15px;line-height:1.35;font-weight:600}
.uitem.on .utx span{font-weight:700}
.utx small{display:inline-flex;align-items:center;gap:5px;font-size:12.5px;color:#8A7884}
.ushade{position:fixed;inset:0;background:rgba(27,15,25,.45);z-index:40;backdrop-filter:blur(2px)}
.ulock{max-width:640px;margin:24px auto;padding:36px;display:flex;flex-direction:column;gap:16px}
.ulock p{margin:0;color:#5A4756;font-size:17px}
.ulockrow{display:flex;gap:12px;align-items:flex-start;padding:16px;border-radius:16px;background:#F3EEFC;color:#4A2F8A;font-weight:600}
.ulockrow svg{flex-shrink:0;margin-top:2px}
.ufinish{display:flex;align-items:center;gap:20px;padding:24px;border-radius:24px;background:linear-gradient(135deg,#F3EEFC,#FFF6DC);animation:upop .6s cubic-bezier(.2,.8,.2,1)}
.ufinish b{font-family:Unbounded,sans-serif;font-weight:500;font-size:22px}.ufinish p{margin:6px 0 14px;color:#5A4756}
@keyframes upop{from{opacity:0;transform:translateY(12px) scale(.98)}to{opacity:1;transform:none}}
.uskel{display:flex;flex-direction:column;gap:18px}
.uskel i{display:block;border-radius:16px;background:linear-gradient(90deg,#F1EBE7 0%,#F8F3F0 50%,#F1EBE7 100%);background-size:200% 100%;animation:ushim 1.3s linear infinite}
@keyframes ushim{from{background-position:200% 0}to{background-position:-200% 0}}
@media (max-width:960px){
.ugrid{grid-template-columns:1fr}
.ulistbtn{display:inline-flex}
.upct{display:none}
.uback{font-size:14px;padding:0 10px 0 6px;border-radius:999px;background:#FFFFFF;border:1px solid rgba(42,22,38,.1);min-height:40px}
.uside{position:fixed;left:0;right:0;bottom:0;top:auto;z-index:50;max-height:82vh;border-radius:24px 24px 0 0;transform:translateY(105%);transition:transform .35s cubic-bezier(.2,.8,.2,1);box-shadow:0 -20px 50px rgba(27,15,25,.25)}
.uside.open{transform:none}
.uclose{display:flex}
.uplayer,.uaudio{border-radius:18px;margin-left:-4px;margin-right:-4px}
.uplay{width:70px;height:70px}
.unav{grid-template-columns:1fr}
.ucard.prev{order:2}
.udone .ubtn{flex:1}
.umats.hero .umat{flex-direction:column;align-items:flex-start;padding:22px}
.ufinish{flex-direction:column;align-items:flex-start}
.ulock{padding:24px}
}
@media (prefers-reduced-motion:reduce){.uaudio.playing .uawave i,.ucard.pulse,.uskel i{animation:none}.uside{transition:none}}"""
body = f"""<div class="apphead">
<div class="w lessontop" id="lessontop">
<a class="uback" href="kabinet.html"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg><span>Кабинет</span></a>
<div class="ucourse"><b>Татьяна Тосенко</b></div>
</div>
</div>
<main id="ubox" class="w" style="padding-top: 32px; padding-bottom: 80px">
<div class="ugrid" aria-busy="true"><div class="uskel"><i style="height: 18px; width: 140px"></i><i style="height: 44px; width: 70%"></i><i style="aspect-ratio: 16 / 9"></i><i style="height: 18px; width: 90%"></i><i style="height: 18px; width: 60%"></i></div><div class="uskel hideM"><i style="height: 420px"></i></div></div>
</main>
<template id="ufairy">{fairy(96)}</template>"""
page("urok", "Урок — Татьяна Тосенко", "Урок курса в личном кабинете.", body, UROK_CSS, "", plain=True, robots='<meta name="robots" content="noindex">\n')

# ---------------- admin (filled by the site script)
ADM_CSS = CAB_CSS + """.atbl{width:100%;border-collapse:collapse;background:#FFFFFF;border-radius:18px;overflow:hidden;font-size:14px}
.atbl th,.atbl td{padding:10px 12px;text-align:left;border-bottom:1px solid rgba(42,22,38,.07);vertical-align:top}
.atbl th{background:#F3EEFC;font-weight:700}
.ainp{font:inherit;font-size:15px;padding:10px 12px;border-radius:12px;border:1.5px solid rgba(42,22,38,.16);background:#FFFFFF;width:100%;box-sizing:border-box}
.abtn{font:inherit;font-weight:700;min-height:44px;padding:0 20px;border-radius:999px;border:none;background:#2A1626;color:#FFFFFF;cursor:pointer;justify-self:start}
[data-atab]{font:inherit;border:none;background:none;cursor:pointer}
[data-atab][aria-current=page]{background:#2A1626;color:#FFFFFF}
body[data-page=admin] footer{display:none}
body[data-page=admin] .tabs2{display:flex;flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;gap:4px}
body[data-page=admin] .tabs2::-webkit-scrollbar{display:none}
body[data-page=admin] .tabs2 button{flex:none;white-space:nowrap}
.abrand{display:flex;align-items:center;gap:10px;text-decoration:none;font-family:Unbounded,sans-serif;font-weight:500;font-size:17px;white-space:nowrap}
.abrand i{font-style:normal;font-family:Manrope,sans-serif;font-weight:700;font-size:12px;background:#F3EEFC;color:#6A3FD0;border-radius:999px;padding:4px 10px}
.alinks{display:flex;gap:18px;align-items:center;font-weight:600;font-size:15px}
.alinks button{font:inherit;background:none;border:none;padding:0;cursor:pointer;color:#6E5A69;text-decoration:underline;text-underline-offset:3px}
.atbl select{font:inherit;font-size:14px;padding:8px 10px;border-radius:10px;border:1.5px solid rgba(42,22,38,.16);background:#FFFFFF;color:#2A1626}
.atbl tbody tr:hover{background:#FCFAFE}
.ahead{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:14px}
.ahead .ainp{max-width:280px}
.ahelp{margin:0 0 14px;color:#6E5A69;font-size:14px;max-width:60em}
.alink{font-weight:700;color:#6A3FD0;font-size:15px;text-decoration:none}
.alist{list-style:none;margin:0 0 12px;padding:0;display:flex;flex-direction:column;gap:8px}
.aedit{padding:0;overflow:hidden}
.aedit>summary{display:flex;align-items:center;gap:14px;padding:14px 16px;cursor:pointer;list-style:none}
.aedit>summary::-webkit-details-marker{display:none}
.aedit[open]>summary{border-bottom:1px solid rgba(42,22,38,.07);background:#FCFAFE}
.anum{width:32px;height:32px;border-radius:50%;background:#F3EEFC;color:#6A3FD0;font-weight:700;font-size:14px;display:flex;align-items:center;justify-content:center;flex-shrink:0}
.aname{flex:1;min-width:0;display:flex;flex-direction:column}.aname b{font-size:15px}.aname small{font-size:13px;color:#6E5A69}.aname em{font-style:normal;color:#2F7A4B;font-weight:700}
.amove{display:flex;gap:4px}.amove button{font:inherit;width:34px;height:34px;border-radius:10px;border:1px solid rgba(42,22,38,.12);background:#FFFFFF;cursor:pointer}.amove button:disabled{opacity:.3;cursor:default}
.anew>summary{font-weight:700;color:#6A3FD0}.aplus{width:32px;height:32px;border-radius:50%;background:#6A3FD0;color:#FFFFFF;display:flex;align-items:center;justify-content:center;font-size:20px}
.aform{display:grid;gap:12px;padding:16px}
.aform label{display:flex;flex-direction:column;gap:6px;font-size:14px;font-weight:700}.aform label small{font-weight:500;color:#6E5A69}.aform label>span small{margin-left:4px}
.aform .acheck{flex-direction:row;align-items:center;gap:8px;font-weight:600}
.a2{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.avid{font-weight:600!important;color:#2F7A4B!important}
.arow{display:flex;gap:16px;align-items:center;flex-wrap:wrap}
.adel{font:inherit;background:none;border:none;color:#B3261E;font-weight:600;cursor:pointer}
.amsg{font-size:14px;font-weight:600}
@media (max-width:640px){.a2{grid-template-columns:1fr}.amove button{width:40px;height:40px}}
@media (max-width:640px){
.atbl,.atbl tbody,.atbl tr,.atbl td{display:block;width:100%;box-sizing:border-box}
.atbl thead{display:none}
.atbl{background:none;border-radius:0}
.atbl tr{background:#FFFFFF;border:1px solid rgba(42,22,38,.08);border-radius:16px;margin-bottom:10px;padding:6px 0}
.atbl td{display:flex;justify-content:space-between;gap:14px;border:none;padding:7px 14px;text-align:right}
.atbl td::before{content:attr(data-l);color:#6E5A69;font-weight:600;text-align:left;flex:none}
.ahead .ainp{max-width:none}
}"""
tabs_a = "".join(f'<button type="button" class="tab2" data-atab="{k}">{t}</button>' for k, t in [("stats", "Статистика"), ("leads", "Подарок"), ("bookings", "Записи"), ("orders", "Оплаты"), ("students", "Ученицы"), ("lessons", "Уроки")])
body = f"""<div class="apphead">
<div class="w" style="display: flex; align-items: center; justify-content: space-between; gap: 16px; padding-top: 14px; padding-bottom: 10px">
<a href="index.html" class="abrand">Тосенко <i>админка</i></a>
<div class="alinks"><a href="index.html">На сайт</a><button type="button" id="aout">Выйти</button></div>
</div>
<nav class="w tabs2" aria-label="Разделы" style="padding-bottom: 10px">{tabs_a}</nav>
</div>
<main id="abox" class="w" style="padding-top: 24px; padding-bottom: 72px"><p style="color: #6E5A69">Проверяем доступ…</p></main>"""
page("admin", "Админка — Тетяна Тосенко", "Управление школой.", body, ADM_CSS, "", plain=True, robots='<meta name="robots" content="noindex, nofollow">\n')
print("ok")

# ---------- Meditation player
MED_CSS = """
.med{max-width:560px;margin:0 auto;padding:8px 20px 72px;display:flex;flex-direction:column;gap:22px}
.mcard{position:relative;overflow:hidden;border-radius:36px;background:#2A1626;color:#FFFFFF;padding:28px 24px 26px;display:flex;flex-direction:column;gap:20px;box-shadow:0 40px 80px -40px rgba(42,22,38,.7)}
.mcard::before{content:'';position:absolute;inset:-30% -30% auto auto;width:80%;aspect-ratio:1;border-radius:50%;background:radial-gradient(circle,rgba(214,47,115,.55),rgba(214,47,115,0) 65%);pointer-events:none}
.mtop{position:relative;display:flex;align-items:center;gap:16px}
.mphoto{width:84px;height:84px;border-radius:50%;object-fit:cover;object-position:50% 30%;border:3px solid rgba(255,255,255,.18);flex:none}
.mtop h1{margin:0;font-family:Unbounded,sans-serif;font-weight:500;font-size:24px;line-height:1.15}
.mtop p{margin:6px 0 0;color:#E9DDE6;font-size:15px}
.mbar{position:relative;display:flex;flex-direction:column;gap:6px}
.mrange{-webkit-appearance:none;appearance:none;width:100%;height:28px;background:transparent;margin:0;cursor:pointer;--p:0%}
.mrange::-webkit-slider-runnable-track{height:6px;border-radius:6px;background:linear-gradient(90deg,#F2B92A var(--p),rgba(255,255,255,.18) var(--p))}
.mrange::-moz-range-track{height:6px;border-radius:6px;background:rgba(255,255,255,.18)}
.mrange::-moz-range-progress{height:6px;border-radius:6px;background:#F2B92A}
.mrange::-webkit-slider-thumb{-webkit-appearance:none;width:20px;height:20px;border-radius:50%;background:#FFFFFF;margin-top:-7px;box-shadow:0 2px 8px rgba(0,0,0,.3)}
.mrange::-moz-range-thumb{width:20px;height:20px;border:none;border-radius:50%;background:#FFFFFF}
.mtimes{display:flex;justify-content:space-between;font-size:14px;color:#CDBBC8;font-variant-numeric:tabular-nums}
.mctl{position:relative;display:flex;align-items:center;justify-content:center;gap:22px}
.mskip{width:58px;height:58px;border-radius:50%;border:1px solid rgba(255,255,255,.2);background:rgba(255,255,255,.06);color:#FFFFFF;font:inherit;font-weight:800;font-size:14px;cursor:pointer;display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1}
.mskip svg{width:20px;height:20px;margin-bottom:2px}
.mplay{width:84px;height:84px;border-radius:50%;border:none;background:#F2B92A;color:#2A1626;cursor:pointer;display:flex;align-items:center;justify-content:center;box-shadow:0 18px 40px -14px rgba(242,185,42,.8);transition:transform .15s}
.mplay:active{transform:scale(.94)}
.mplay svg{width:34px;height:34px}
.mspeed{position:relative;display:flex;justify-content:center;gap:6px;flex-wrap:wrap}
.mspeed button{font:inherit;font-weight:700;font-size:14px;min-width:54px;min-height:38px;border-radius:999px;border:1px solid rgba(255,255,255,.2);background:transparent;color:#E9DDE6;cursor:pointer}
.mspeed button[aria-pressed=true]{background:#FFFFFF;color:#2A1626;border-color:#FFFFFF}
.mcard button:focus-visible,.mrange:focus-visible{outline:3px solid #F2B92A;outline-offset:3px}
.mtip{margin:0;color:#5A4756;font-size:16px;line-height:1.55;text-align:center}
.mnext{background:#FFFFFF;border-radius:28px;padding:22px;display:flex;flex-direction:column;gap:12px;text-align:center;align-items:center}
.mnext strong{font-family:Unbounded,sans-serif;font-weight:500;font-size:19px}
.mnext a{text-decoration:none;font-weight:700;border-radius:999px;padding:14px 24px;background:#2A1626;color:#FFFFFF;min-height:50px;box-sizing:border-box;display:inline-flex;align-items:center}
"""
MED_JS = """
(function () {
  var a = document.getElementById('maudio'), play = document.getElementById('mplay'), r = document.getElementById('mrange');
  var cur = document.getElementById('mcur'), dur = document.getElementById('mdur'), KEY = 'tt_med_pos';
  var ICON_PLAY = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.5v13a1 1 0 0 0 1.5.86l10.5-6.5a1 1 0 0 0 0-1.72L9.5 4.64A1 1 0 0 0 8 5.5z"/></svg>';
  var ICON_PAUSE = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="6" y="5" width="4" height="14" rx="1.2"/><rect x="14" y="5" width="4" height="14" rx="1.2"/></svg>';
  function t(s) { s = Math.max(0, Math.floor(s || 0)); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); }
  function paint() {
    var d = a.duration || 0, p = d ? a.currentTime / d * 100 : 0;
    r.value = p; r.style.setProperty('--p', p + '%'); cur.textContent = t(a.currentTime); if (d) dur.textContent = t(d);
  }
  function state() { var on = !a.paused; play.innerHTML = on ? ICON_PAUSE : ICON_PLAY; play.setAttribute('aria-label', on ? 'Пауза' : 'Слушать'); }
  play.addEventListener('click', function () { if (a.paused) a.play(); else a.pause(); });
  a.addEventListener('play', state); a.addEventListener('pause', state);
  a.addEventListener('timeupdate', function () { paint(); try { if (a.currentTime > 5 && a.currentTime < a.duration - 5) localStorage.setItem(KEY, a.currentTime); } catch (e) {} });
  a.addEventListener('ended', function () { try { localStorage.removeItem(KEY); } catch (e) {} });
  a.addEventListener('loadedmetadata', function () { try { var p = +localStorage.getItem(KEY); if (p > 0 && p < a.duration) a.currentTime = p; } catch (e) {} paint(); });
  r.addEventListener('input', function () { if (a.duration) a.currentTime = r.value / 100 * a.duration; paint(); });
  document.querySelectorAll('[data-skip]').forEach(function (b) { b.addEventListener('click', function () { a.currentTime = Math.min(Math.max(0, a.currentTime + +b.dataset.skip), a.duration || 0); paint(); }); });
  var sp = document.querySelectorAll('[data-rate]');
  function rate(v) { a.playbackRate = v; sp.forEach(function (b) { b.setAttribute('aria-pressed', +b.dataset.rate === v ? 'true' : 'false'); }); try { localStorage.setItem('tt_med_rate', v); } catch (e) {} }
  sp.forEach(function (b) { b.addEventListener('click', function () { rate(+b.dataset.rate); }); });
  try { var sr = +localStorage.getItem('tt_med_rate'); if (sr) rate(sr); } catch (e) {}
  if ('mediaSession' in navigator) {
    navigator.mediaSession.metadata = new MediaMetadata({ title: 'Медитация «Активация любви»', artist: 'Татьяна Тосенко', artwork: [{ src: 'img/namaste.jpg', sizes: '512x512', type: 'image/jpeg' }] });
    navigator.mediaSession.setActionHandler('seekbackward', function () { a.currentTime = Math.max(0, a.currentTime - 15); });
    navigator.mediaSession.setActionHandler('seekforward', function () { a.currentTime = Math.min(a.duration, a.currentTime + 15); });
  }
  state(); paint();
})();
"""
BACK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 3-6.7"/><path d="M3 4v5h5"/></svg>'
FWD = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12a9 9 0 1 1-3-6.7"/><path d="M21 4v5h-5"/></svg>'
body = f'''<main class="med">
<section class="mcard" aria-label="Плеер медитации">
<div class="mtop"><img class="mphoto" src="img/namaste.jpg" alt=""><div><h1>Активация любви</h1><p>Медитация для девушек · 11 минут</p></div></div>
<audio id="maudio" src="f/aktivatsiya-lyubvi.mp3" preload="metadata"></audio>
<div class="mbar"><input id="mrange" class="mrange" type="range" min="0" max="100" step="0.1" value="0" aria-label="Перемотка"><div class="mtimes"><span id="mcur">0:00</span><span id="mdur">10:46</span></div></div>
<div class="mctl"><button type="button" class="mskip" data-skip="-15" aria-label="Назад на 15 секунд">{BACK}15</button><button type="button" class="mplay" id="mplay" aria-label="Слушать"></button><button type="button" class="mskip" data-skip="15" aria-label="Вперёд на 15 секунд">{FWD}15</button></div>
<div class="mspeed" role="group" aria-label="Скорость">{"".join(f'<button type="button" data-rate="{v}" aria-pressed="{"true" if v == 1 else "false"}">{str(v).replace(".", ",")}×</button>' for v in (0.75, 1, 1.25, 1.5, 2))}</div>
</section>
<p class="mtip">Слушайте в тишине, когда никто не отвлекает. Лучше в наушниках. Если остановитесь, плеер запомнит место.</p>
<div class="mnext"><strong>Хотите идти глубже?</strong><span style="color: #5A4756">Курсы и личные тета-разборы с Татьяной</span><a href="index.html#branches">Смотреть курсы</a></div>
</main>'''
page("meditatsiya", "Медитация «Активация любви» — Татьяна Тосенко", "Бесплатная медитация Татьяны Тосенко для девушек.", body, MED_CSS, MED_JS, robots='<meta name="robots" content="noindex">\n')

# ---------- Offer (RU + UA)
OF_UA = [
("1. Загальні умови", [
"1.1. Виконавець надає Замовнику обмежений доступ до Інформаційної послуги, розміщеної на Сайті (передає запис вебінару або надає доступ до закритої зони сайту), за умови 100% передоплати цієї послуги.",
"1.2. Види та способи оплати кожного виду Інформаційної послуги зазначені на Сайті Виконавця.",
"1.3. За бажанням Замовник може скористатися послугою «Розстрочка оплати Інформаційних послуг». Інформація про неї, за її наявності, вказана на сторінках сайту, також її можна дізнатися в соціальних мережах, посилання на які є на сайті. У такому разі прийняття Оферти відбувається з моменту сплати першого платежу."]),
("2. Умови надання Інформаційної послуги", [
"2.1. Участь Замовника підтверджується заповненням відповідної заявки та внесенням оплати одним зі способів, вказаних на Сайті. Посилання на участь у вебінарі, медитації, тета-сесії, індивідуальний коучинг тощо надаються Замовнику через особистий кабінет на Сайті, Telegram або електронну пошту, вказану під час заповнення заявки.",
"2.2. Якщо протягом 10 (десяти) робочих днів Замовник з тієї чи іншої причини не отримав доступу до Інформаційної послуги, йому необхідно звернутися до служби підтримки Виконавця за контактами, вказаними на сайті tosenko.com.",
"2.3. Виконавець зобов'язується надати Замовнику Інформаційну послугу шляхом організації та проведення вебінару у строк, зазначений на Сайті, або шляхом надання доступу до закритої зони Сайту протягом 10 (десяти) робочих днів з моменту надходження коштів на рахунок Виконавця.",
"2.4. Виконавець залишає за собою право анулювати участь Замовника в будь-якому заході та/або вебінарі без повернення внесеної плати у разі порушення правил поведінки. Порушеннями є: розпалювання міжнаціональних конфліктів, образи учасників і ведучого, відхилення від теми, реклама, нецензурні висловлювання, публікація наданих матеріалів (вебінарів, відео, текстів) у будь-яких виданнях, блогах, на особистих сайтах і сторінках у соціальних мережах.",
"2.5. Виконавець залишає за собою право анулювати участь Замовника у разі встановлення факту поширення ним інформації та матеріалів, отриманих у зв'язку з участю, третім особам за плату або безкоштовно. Матеріали можна використовувати лише в особистих цілях."]),
("3. Ціна послуг і умови оплати", [
"3.1. Вартість кожного виду Інформаційної послуги встановлюється на Сайті Виконавця.",
"3.2. Послуги надаються на умовах 100% передоплати.",
"3.3. Замовник здійснює акцепт Оферти та укладає Договір шляхом попередньої оплати послуг.",
"3.4. Платежі здійснюються одним зі способів, запропонованих Замовнику, зокрема після натискання кнопки «Придбати»: оплата банківською карткою, Apple Pay і Google Pay через платіжний сервіс WayForPay; оплата через інтернет-банкінг; оплата на рахунок Виконавця; інші способи за попереднім погодженням з Виконавцем.",
"3.5. У разі неуспішної оплати кошти повертаються автоматично на рахунок Замовника."]),
]
OF_RU = [
("1. Общие условия", [
"1.1. Исполнитель предоставляет Заказчику ограниченный доступ к Информационной услуге, размещённой на Сайте (передаёт запись вебинара или открывает доступ к закрытой зоне сайта), при условии 100% предоплаты этой услуги.",
"1.2. Виды и способы оплаты каждого вида Информационной услуги указаны на Сайте Исполнителя.",
"1.3. По желанию Заказчик может воспользоваться услугой «Рассрочка оплаты Информационных услуг». Информация о ней, при её наличии, указана на страницах сайта, а также её можно узнать в социальных сетях, ссылки на которые есть на сайте. В этом случае принятие Оферты происходит с момента оплаты первого платежа."]),
("2. Условия предоставления Информационной услуги", [
"2.1. Участие Заказчика подтверждается заполнением соответствующей заявки и внесением оплаты одним из способов, указанных на Сайте. Ссылки на участие в вебинаре, медитации, тета-сессии, индивидуальный коучинг и т. п. предоставляются Заказчику через личный кабинет на Сайте, Telegram или электронную почту, указанную при заполнении заявки.",
"2.2. Если в течение 10 (десяти) рабочих дней Заказчик по той или иной причине не получил доступ к Информационной услуге, ему необходимо обратиться в службу поддержки Исполнителя по контактам, указанным на сайте tosenko.com.",
"2.3. Исполнитель обязуется предоставить Заказчику Информационную услугу путём организации и проведения вебинара в срок, указанный на Сайте, или путём предоставления доступа к закрытой зоне Сайта в течение 10 (десяти) рабочих дней с момента поступления средств на счёт Исполнителя.",
"2.4. Исполнитель оставляет за собой право аннулировать участие Заказчика в любом мероприятии и/или вебинаре без возврата внесённой платы в случае нарушения правил поведения. Нарушениями являются: разжигание межнациональных конфликтов, оскорбления участников и ведущего, отклонение от темы, реклама, нецензурные высказывания, публикация предоставленных материалов (вебинаров, видео, текстов) в любых изданиях, блогах, на личных сайтах и страницах в социальных сетях.",
"2.5. Исполнитель оставляет за собой право аннулировать участие Заказчика в случае установления факта распространения им информации и материалов, полученных в связи с участием, третьим лицам за плату или бесплатно. Материалы можно использовать только в личных целях."]),
("3. Цена услуг и условия оплаты", [
"3.1. Стоимость каждого вида Информационной услуги устанавливается на Сайте Исполнителя.",
"3.2. Услуги предоставляются на условиях 100% предоплаты.",
"3.3. Заказчик осуществляет акцепт Оферты и заключает Договор путём предварительной оплаты услуг.",
"3.4. Платежи осуществляются одним из способов, предложенных Заказчику, в том числе после нажатия кнопки «Купить»: оплата банковской картой, Apple Pay и Google Pay через платёжный сервис WayForPay; оплата через интернет-банкинг; оплата на счёт Исполнителя; другие способы по предварительному согласованию с Исполнителем.",
"3.5. В случае неуспешной оплаты средства возвращаются автоматически на счёт Заказчика."]),
]
DATA_UA = "Сайт збирає лише ті дані, які ви самі вказуєте: ім'я, email, телефон або Telegram. Вони потрібні, щоб надіслати подарунок, відкрити доступ до курсу в кабінеті, підтвердити запис і зв'язатися з вами. Дані не передаються третім особам, окрім платіжного сервісу WayForPay для проведення оплати. Щоб видалити свої дані, напишіть Виконавцю за контактами нижче."
DATA_RU = "Сайт собирает только те данные, которые вы сами указываете: имя, email, телефон или Telegram. Они нужны, чтобы отправить подарок, открыть доступ к курсу в кабинете, подтвердить запись и связаться с вами. Данные не передаются третьим лицам, кроме платёжного сервиса WayForPay для проведения оплаты. Чтобы удалить свои данные, напишите Исполнителю по контактам ниже."
def ofblock(lang, title, secs, data_h, data, contacts_h, who):
    h = f'<div class="oflang" data-lang="{lang}"{" hidden" if lang == "uk" else ""} lang="{lang}"><h1>{title}</h1>'
    for i, (t, ps) in enumerate(secs):
        h += f'<section{" id=\"oplata\"" if i == 2 and lang == "ru" else ""}><h2>{t}</h2>' + "".join(f"<p>{p}</p>" for p in ps) + "</section>"
    h += f'<section{" id=\"dani\"" if lang == "ru" else ""}><h2>{data_h}</h2><p>{data}</p></section>'
    h += f'<section class="ofwho"><h2>{contacts_h}</h2>{who}</section></div>'
    return h
WHO_UA = '<p>ФОП Тосенко Тетяна Володимирівна<br>РНОКПП 2856412040<br>м. Чернігів, вул. Стрілецька, 90, кв. 13<br>Телефон: <a href="tel:+380992798041">+380 99 279 80 41</a><br>Email: <a href="mailto:tosenko2424@gmail.com">tosenko2424@gmail.com</a><br>Telegram: <a href="https://t.me/Tatyanatosenko">@Tatyanatosenko</a></p>'
WHO_RU = WHO_UA.replace('ФОП Тосенко Тетяна Володимирівна', 'ФЛП Тосенко Татьяна Владимировна').replace('м. Чернігів, вул. Стрілецька, 90, кв. 13', 'г. Чернигов, ул. Стрелецкая, 90, кв. 13')
OF_CSS = """
.of{max-width:760px;margin:0 auto;padding:8px 24px 80px}
.ofsw{display:inline-flex;gap:4px;background:#FFFFFF;border-radius:999px;padding:4px;border:1px solid rgba(42,22,38,.1);margin-bottom:22px}
.ofsw button{font:inherit;font-weight:700;font-size:14px;border:none;border-radius:999px;padding:8px 16px;background:transparent;color:#5A4756;cursor:pointer;min-height:38px}
.ofsw button[aria-pressed=true]{background:#2A1626;color:#FFFFFF}
.of h1{font-family:Unbounded,sans-serif;font-weight:500;font-size:clamp(26px,4vw,38px);line-height:1.15;margin:0 0 8px}
.of h2{font-family:Unbounded,sans-serif;font-weight:500;font-size:19px;margin:34px 0 10px;scroll-margin-top:24px}
.of p{margin:0 0 12px;line-height:1.65;color:#3A2836}
.of section{scroll-margin-top:24px}
.ofwho{background:#FFFFFF;border-radius:24px;padding:4px 24px 14px;margin-top:34px}
.ofwho a{color:#6A3FD0}
"""
OF_JS = """
(function () {
  var b = document.querySelectorAll('[data-sw]'), l = document.querySelectorAll('.oflang');
  function go(v) { l.forEach(function (x) { x.hidden = x.dataset.lang !== v; }); b.forEach(function (x) { x.setAttribute('aria-pressed', x.dataset.sw === v ? 'true' : 'false'); }); }
  b.forEach(function (x) { x.addEventListener('click', function () { go(x.dataset.sw); }); });
  if (/^\\/ua(\\/|$)/.test(location.pathname) || location.hash === '#uk') go('uk');
})();
"""
body = ('<main class="of"><div class="ofsw" role="group" aria-label="Язык / Мова"><button type="button" data-sw="ru" aria-pressed="true">Русский</button><button type="button" data-sw="uk" aria-pressed="false">Українська</button></div>'
        + ofblock("ru", "Публичная оферта", OF_RU, "Персональные данные", DATA_RU, "Исполнитель", WHO_RU)
        + ofblock("uk", "Публічна оферта", OF_UA, "Персональні дані", DATA_UA, "Виконавець", WHO_UA)
        + '</main>')
page("oferta", "Публичная оферта — Татьяна Тосенко", "Публичная оферта, условия оплаты и персональные данные.", body, OF_CSS, OF_JS)
