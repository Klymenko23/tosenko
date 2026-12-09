import os as _os
BASE = _os.path.dirname(_os.path.abspath(__file__)) + "/"
import os, sys
sys.path.insert(0, BASE)
from fairy import fairy, star, ANIM_CSS
import picker
OUT = BASE + "project/"
IMG = {"arm": "/_blob/c8f99ef3b9506ae9f7ab3da698595ae7", "self": "/_blob/12b8f4feb3269ffba4c73ac2a1201c44",
       "dream": "/_blob/f8f3fc00579fa5a01ba6aef0ed5436d9", "lap": "/_blob/e72e26598a09e66c1da7f272bc821811"}

HEAD = """<!doctype html>
<html lang="uk">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@400;500;600&family=Manrope:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#FBF7F4}}
a{{color:#2A1626}}a:focus-visible{{outline:2px solid #6A3FD0;outline-offset:3px}}
.w{{max-width:1240px;margin:0 auto;padding:0 40px;box-sizing:border-box}}
.hero{{display:grid;grid-template-columns:minmax(0,6fr) minmax(0,5fr);gap:64px;align-items:center}}
.ph{{aspect-ratio:4/5}}
.facts{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0 32px}}
.three{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}}
.two{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 56px}}
.pk{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;align-items:stretch}}
.steps{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:32px}}
{anim}
{pcss}
.btn{{transition:translate .25s ease,box-shadow .25s ease}}.btn:hover{{translate:0 -3px;box-shadow:0 12px 24px rgba(42,22,38,.18)}}
@media (max-width:960px){{.login{{display:none}}.hero,.three,.two,.pk{{grid-template-columns:1fr}}.hero{{gap:32px}}.ph{{aspect-ratio:4/3}}.facts,.steps{{grid-template-columns:1fr 1fr;gap:16px 24px}}.w{{padding:0 20px}}.ord{{order:-1}}}}
</style>
</helmet>
<div style="font-family: Manrope, system-ui, sans-serif; color: #2A1626; background: #FBF7F4; font-size: 17px; line-height: 1.6; overflow: hidden">
{top}
<header class="w" style="display: flex; align-items: center; justify-content: space-between; gap: 16px; padding-top: 24px; padding-bottom: 24px">
<a href="EcoHub.dc.html" style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 18px; text-decoration: none; white-space: nowrap">Тетяна Тосенко</a>
<div style="display: flex; align-items: center; gap: 18px"><a class="login" href="EcoHub.dc.html#branches" style="font-weight: 600; font-size: 15px">Усі курси</a><a class="login" href="Cabinet.dc.html" style="font-weight: 600; font-size: 15px">Увійти</a></div>
</header>
"""

TAIL = """
<footer style="border-top: 1px solid rgba(42,22,38,0.1)">
<div class="w" style="padding-top: 28px; padding-bottom: 36px; display: flex; flex-wrap: wrap; justify-content: space-between; gap: 16px; font-size: 14px; color: #6E5A69">
<span>ФОП Тосенко Тетяна Володимирівна, РНОКПП 2856412040</span>
<nav style="display: flex; flex-wrap: wrap; gap: 20px"><a href="oferta.html" style="color: #6E5A69">Оферта</a><a href="oferta.html#oplata" style="color: #6E5A69">Повернення</a><a href="oferta.html#dani" style="color: #6E5A69">Конфіденційність</a><a href="https://t.me/" style="color: #6E5A69">Допомога в Telegram</a></nav>
<span style="flex-basis: 100%">Матеріали не є медичною допомогою. Конкретні результати не гарантуються.</span>
</div>
</footer>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":{h}}}}}'>
{script}
</script>
</body>
</html>
"""
STATIC = "class Component extends DCLogic {\nrenderVals() {\nreturn {};\n}\n}"
TIMER = """class Component extends DCLogic {
componentDidMount() {
this.timer = setInterval(() => this.forceUpdate(), 1000);
}
componentWillUnmount() {
clearInterval(this.timer);
}
renderVals() {
const now = new Date();
const end = new Date(now);
end.setHours(24, 0, 0, 0);
const left = Math.max(0, Math.floor((end - now) / 1000));
const pad = (n) => String(n).padStart(2, '0');
return { hh: pad(Math.floor(left / 3600)), mm: pad(Math.floor((left % 3600) / 60)), ss: pad(left % 60) };
}
}"""

H1 = 'style="margin: 0; font-family: Unbounded, sans-serif; font-weight: 500; font-size: clamp(38px, 5vw, 70px); line-height: 1.03; letter-spacing: -0.035em"'
H2 = 'style="margin: 0; font-family: Unbounded, sans-serif; font-weight: 500; font-size: clamp(28px, 3.4vw, 44px); line-height: 1.08; letter-spacing: -0.03em"'

def btn(text, href, bg, fg):
    return f'<a class="btn" href="{href}" style="background: {bg}; color: {fg}; text-decoration: none; border-radius: 999px; padding: 18px 30px; font-weight: 700; min-height: 56px; box-sizing: border-box; display: inline-flex; align-items: center; justify-content: center">{text}</a>'

def hero(kicker, title, lead, actions, img, pos, color, blob_side="right", sticker="", sfg="#2A1626", spos="right: 18px; bottom: 24px"):
    side = "right: -36px; top: -36px" if blob_side == "right" else "left: -36px; bottom: -36px"
    return f"""
<section class="w hero" style="padding-top: 24px; padding-bottom: 88px">
<div style="display: flex; flex-direction: column; gap: 24px">
<span class="rise" style="display: inline-flex; align-self: flex-start; align-items: center; gap: 10px; background: #FFFFFF; border-radius: 999px; padding: 8px 16px; font-size: 15px; font-weight: 600"><span aria-hidden="true" style="width: 10px; height: 10px; border-radius: 50%; background: {color}"></span>{kicker}</span>
<h1 class="rise d1" {H1}>{title}</h1>
<p class="rise d2" style="margin: 0; font-size: 19px; color: #5A4756; max-width: 30em">{lead}</p>
<div class="rise d3" style="display: flex; flex-direction: column; gap: 14px">{actions}{"" if "isobilie" in actions or "#buy" in actions else '<a href="Register.dc.html" style="font-weight: 600; align-self: flex-start">Навчатися в особистому кабінеті — реєстрація</a>'}</div>
</div>
<div class="ord" style="position: relative">
<span aria-hidden="true" class="bob" style="position: absolute; {side}; width: 180px; height: 180px; border-radius: 50%; background: {color}"></span>
<span aria-hidden="true" style="position: absolute; left: -18px; top: 30%; z-index: 2; animation: tw 2s ease-in-out infinite">{star(22, "#F2B92A")}</span>
<span aria-hidden="true" style="position: absolute; right: 12%; bottom: -14px; z-index: 2; animation: tw 2.4s ease-in-out .7s infinite">{star(16, color)}</span>
<img class="ph" src="{IMG[img]}" alt="Тетяна Тосенко" style="position: relative; display: block; width: 100%; object-fit: cover; object-position: {pos}; border-radius: 32px">
<span class="bob" style="position: absolute; left: 14px; top: 14px; z-index: 3; animation-duration: 3.2s">{fairy(84)}</span>
{('<span aria-hidden="true" style="position: absolute; ' + spos + '; z-index: 3; width: 104px; height: 104px; border-radius: 50%; background: ' + color + '; color: ' + sfg + '; display: flex; align-items: center; justify-content: center; text-align: center; font-family: Unbounded, sans-serif; font-weight: 600; font-size: 17px; line-height: 1.1; box-shadow: 0 12px 26px rgba(42,22,38,.2)"><span class="spin" style="position: absolute; inset: 7px; border-radius: 50%; border: 2px dashed ' + sfg + '"></span>' + sticker + '</span>') if sticker else ''}
</div>
</section>"""

def facts(items, bg="#FFFFFF"):
    cells = "".join(f'<div style="border-top: 2px solid #2A1626; padding-top: 14px"><dt style="font-size: 15px; color: #5A4756">{k}</dt><dd style="margin: 2px 0 0; font-size: 20px; font-weight: 700">{v}</dd></div>' for k, v in items)
    return f'<section class="w" style="padding-bottom: 88px"><dl class="facts" style="margin: 0">{cells}</dl></section>'

def nextband(label, title, href, bg, fg, note):
    return f"""
<a href="{href}" style="display: block; background: {bg}; color: {fg}; text-decoration: none">
<div class="w" style="padding-top: 56px; padding-bottom: 56px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 24px">
<div><div style="font-weight: 600">{label}</div><div style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: clamp(26px, 3vw, 40px); line-height: 1.1; letter-spacing: -0.02em">{title}</div><div style="margin-top: 6px">{note}</div></div>
<span style="display: flex; align-items: center; gap: 14px"><span class="bob" aria-hidden="true">{star(26, fg)}</span><span style="background: {fg}; color: {bg}; border-radius: 999px; padding: 14px 24px; font-weight: 700">Відкрити курс</span></span>
</div>
</a>"""

def write(name, title, body, h, script=STATIC, top=""):
    open(OUT + name, "w").write(HEAD.format(title=title, top=top, anim=ANIM_CSS, pcss=picker.CSS) + body + TAIL.format(h=h, script=script))

# ---------- Abundance (orange)
O, OT = "#F7941D", "#B35A00"
body = hero("Експрес-курс · 21 день".replace(" · ", ", "), "Жіноча магія достатку",
    "Як за 21 день вийти на новий рівень мислення й прийти до гармонійного життя в достатку. Легкий старт, щоб познайомитися з підходом Тетяни.",
    f'<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 18px">{btn("Купить за 377 ₴", "#buy", O, "#2A1626")}<span style="color: #5A4756">21 день практик в Telegram-боте</span></div>',
    "self", "55% 38%", O, sticker="21<br>день", spos="right: 18px; top: 18px")
body += facts([("Длительность", "21 день"), ("Формат", "Telegram-бот"), ("Каждое утро", "в 06:00"), ("Цена", "377 ₴")])
body += f"""

<section class="w" style="padding-top: 80px; padding-bottom: 8px">
<div style="max-width: 40em; display: flex; flex-direction: column; gap: 18px; font-size: 19px; line-height: 1.6">
<h2 {H2}>21 день, 21 утренняя настройка</h2>
<p style="margin: 0">Каждое утро в 06:00 я присылаю вам новый авторский подкаст, чтобы вы могли настроиться на энергию дня.</p>
<p style="margin: 0; color: #5A4756">Вас ждут медитации и глубокая работа с подсознанием. Через родовые практики и активацию чакр мы обратимся к темам денег, женственности, отношений и партнёрства. Отдельные настройки посвящены новым бизнес-проектам, смелости проявляться, свободе воли и силе духа.</p>
<p style="margin: 0; color: #5A4756">За 21 день вы начнёте формировать новую привычку: каждое утро слышать свои желания и выбирать один шаг к тому, что для вас важно.</p>
</div>
</section>
<section class="w" style="padding-top: 72px; padding-bottom: 8px; display: flex; flex-direction: column; gap: 24px">
<h2 {H2}>Этот курс для вас, если</h2>
<ul class="fcheck" style="margin: 0; padding: 0; list-style: none; display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 12px">
<li>Привыкли ставить себя на последнее место</li>
<li>Сложно назвать цену своей работы</li>
<li>В отношениях повторяются семейные сценарии</li>
<li>Легче говорить о планах семьи, чем о своих мечтах</li>
</ul>
</section>
<section id="program" style="background: #FFF1E2; margin-top: 72px; padding-top: 80px; padding-bottom: 80px; scroll-margin-top: 90px">
<div class="w" style="display: flex; flex-direction: column; gap: 28px">
<h2 {H2}>Три модуля курса</h2>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 16px">
<div style="background: #FFFFFF; border-radius: 28px; padding: 28px; display: flex; flex-direction: column; gap: 12px"><span style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 15px; color: #B35A00">Модуль 1</span><strong style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 21px; line-height: 1.2">Мой род и мои сценарии</strong><ul style="margin: 0; padding-left: 18px; color: #5A4756; line-height: 1.55"><li>Семейные установки о деньгах, труде и роли женщины</li><li>Практики благодарности роду</li><li>Какие традиции стоит сохранить</li></ul></div><div style="background: #FFFFFF; border-radius: 28px; padding: 28px; display: flex; flex-direction: column; gap: 12px"><span style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 15px; color: #B35A00">Модуль 2</span><strong style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 21px; line-height: 1.2">Моя ценность и желания</strong><ul style="margin: 0; padding-left: 18px; color: #5A4756; line-height: 1.55"><li>Медитации и работа с чакрами</li><li>Как замечать соглашения из страха обидеть</li><li>Как говорить о важном для себя</li></ul></div><div style="background: #FFFFFF; border-radius: 28px; padding: 28px; display: flex; flex-direction: column; gap: 12px"><span style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 15px; color: #B35A00">Модуль 3</span><strong style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 21px; line-height: 1.2">Мои отношения с деньгами</strong><ul style="margin: 0; padding-left: 18px; color: #5A4756; line-height: 1.55"><li>Убеждения о том, как просить, принимать и тратить</li><li>Представление о карме</li><li>Четыре шага работы с желанием</li></ul></div>
</div>
</div>
</section>

<section class="w" style="padding-top: 80px; padding-bottom: 8px; display: flex; flex-direction: column; gap: 18px">
<h2 {H2}>Частые вопросы</h2>
<details class="fq"><summary>Где получить материалы?</summary><p>В закрытом Telegram-канале. Для участия достаточно телефона.</p></details>
<details class="fq"><summary>Нужно ли быть онлайн в определённое время?</summary><p>Нет. Слушаете, когда удобно, записи остаются доступны.</p></details>
<details class="fq"><summary>Можно ли задавать вопросы?</summary><p>Да, по практикам и о своём опыте во время курса.</p></details>
</section>
<section id="buy" class="w" style="padding-top: 80px; padding-bottom: 80px; scroll-margin-top: 90px">
<div style="background: {O}; color: #2A1626; border-radius: 36px; padding: clamp(28px, 5vw, 48px); display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 24px">
<div style="display: flex; flex-direction: column; gap: 8px"><span style="font-weight: 700">21 утренняя настройка в Telegram</span><div style="display: flex; align-items: baseline; gap: 14px"><span style="font-family: Unbounded, sans-serif; font-size: 48px; font-weight: 500; letter-spacing: -0.03em">377 ₴</span><s style="opacity: .6">150 €</s></div><span style="opacity: .8">Оплата картой через WayForPay, доступ сразу после оплаты</span></div>
{btn("Оплатить 377 ₴", "https://secure.wayforpay.com/button/b5d8bd38e54b7", "#2A1626", "#FFFFFF")}
</div>
</section>"""
body += nextband("Наступна гілка", "Таємниця щасливої жінки", "EcoExpress.dc.html", "#D62F73", "#FFFFFF", "Экспресс-курс, 550 ₴")
write("EcoAbundance.dc.html", "Жіноча магія достатку", body, 2150)

# ---------- Express (rose)
R = "#D62F73"
timer = f"""<div style="background: #FFFFFF; border-radius: 24px; padding: 20px 22px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 16px; max-width: 560px">
<div><div style="font-size: 15px; color: #5A4756">Экспресс-курс в записи</div><div style="font-family: Unbounded, sans-serif; font-size: 34px; font-weight: 500; letter-spacing: -0.01em">550 ₴</div></div>
{btn("Купить курс", "checkout.html?p=tayemnytsia", R, "#FFFFFF")}
</div>"""
body = hero("Експрес-курс", "Таємниця щасливої жінки",
    "Як розпакувати свою жіночу суперсилу, отримати мислення багатства й жити в достатку — розуміючи свої кармічні задачі та не зраджуючи собі.",
    timer, "dream", "50% 45%", R, "left", sticker="550 ₴", sfg="#FFFFFF")
body += facts([("Формат", "експрес-курс у записі"), ("Старт", "сразу после оплаты"), ("Цена", "550 ₴"), ("Доступ", "в личном кабинете")])
body += f"""
<section id="join" style="background: {R}; color: #FFFFFF; padding-top: 88px; padding-bottom: 88px">
<div class="w" style="display: flex; flex-direction: column; gap: 36px">
<h2 {H2}>Бонус к курсу</h2>
<ul class="three" style="margin: 0; padding: 0; list-style: none">
<li style="background: rgba(255,255,255,0.12); border-radius: 24px; padding: 28px; display: flex; flex-direction: column; gap: 8px"><strong style="font-size: 19px">Квантова медитація</strong><span style="color: #FFE3EE">Авторська практика для активації жіночності та суперсили.</span></li>
</ul>
<div style="display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 20px; background: #FFFFFF; color: #2A1626; border-radius: 24px; padding: 24px 28px">
<div><span style="font-family: Unbounded, sans-serif; font-size: 40px; font-weight: 500">550 ₴</span></div>
{btn("Оплатить участие", "checkout.html?p=tayemnytsia", R, "#FFFFFF")}
</div>
</div>
</section>"""
body += nextband("Наступна гілка", "Целитель. Раскрытие дара", "EcoGift.dc.html", "#6A3FD0", "#FFFFFF", "13 эфиров, 5 500 ₴")
write("EcoExpress.dc.html", "Таємниця щасливої жінки", body, 2100, TIMER)

# ---------- Gift (violet)
V = "#6A3FD0"
BUY = "checkout.html?p=dar"
skills = [
 ("Маятник и свечная магия", "Вы познакомитесь с маятником, научитесь формулировать вопросы для практики и работать со свечой под своё намерение."),
 ("Матрица судьбы", "Разберём, как в этой системе читают таланты, способности и повторяющиеся жизненные сценарии."),
 ("Тета-состояние и манифестация", "Поговорим о том, как работает мозг, какие ритмы его активности выделяют и что в медитативной практике называют тета-состоянием. На практике вы научитесь формулировать намерение и удерживать на нём внимание."),
 ("Глубинные убеждения и внутренние программы", "Разберём, как находить убеждение, которое снова и снова влияет на ваши решения, и как менять привычную реакцию. Поработаем с гневом, страхом и ненавистью, в том числе с понятием эгрегора в духовной традиции."),
 ("Энергетическое очищение", "Познакомимся с авторскими практиками очищения торсионных полей. Разберём, что в духовных традициях называют сущностями и заблудшими душами и как работать с этими образами в практике очищения себя и своего пространства."),
 ("Квантовые поля, пароли и трансформационные коды", "Я объясню, какой смысл вкладываю в эти понятия и как использую их в медитациях. Отдельную практику посвятим выбору новой ветки реальности. Вы определите, какой сценарий хотите изменить, и выберете первый шаг в этом направлении."),
]
lis = "".join(f'<li style="display: flex; flex-direction: column; gap: 8px; padding: 22px 0; border-bottom: 1px solid rgba(255,255,255,0.2)"><strong style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 19px; line-height: 1.25">{t}</strong><span style="color: #E7DEFF; font-size: 17px; line-height: 1.55">{d}</span></li>' for t, d in skills)
price = '<span style="display: inline-flex; align-items: baseline; gap: 10px; color: #5A4756"><b style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 26px; color: #2A1626">5 500 ₴</b><s>20 000 ₴</s></span>'
body = f"""
<section class="w hero" style="padding-top: 24px; padding-bottom: 88px">
<div style="display: flex; flex-direction: column; gap: 24px">
<span style="display: inline-flex; align-self: flex-start; align-items: center; gap: 10px; background: #FFFFFF; border-radius: 999px; padding: 8px 16px; font-size: 15px; font-weight: 600"><span aria-hidden="true" style="width: 10px; height: 10px; border-radius: 50%; background: {V}"></span>Авторский курс Татьяны Тосенко</span>
<h1 {H1}>Целитель. Раскрытие дара</h1>
<p style="margin: 0; font-size: 19px; color: #5A4756; max-width: 30em">13 эфиров с практиками духовного целительства. Вы научитесь работать с маятником, исследовать глубинные убеждения и манифестировать в тета-состоянии.</p>
<p style="margin: 0; display: inline-flex; align-self: flex-start; gap: 10px; align-items: center; background: #F3EEFC; color: #4B2A9E; border-radius: 16px; padding: 12px 16px; font-weight: 600">🎁 Книга «Раскрытие дара» в подарок каждому участнику</p>
<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 14px 18px">{btn("Купить курс", BUY, V, "#FFFFFF")}<a href="#program" style="font-weight: 700; color: {V}; text-underline-offset: 4px">Посмотреть программу</a></div>
{price}
</div>
<div class="ord" style="position: relative; aspect-ratio: 1; max-width: 460px; width: 100%; margin: 0 auto">
<span aria-hidden="true" class="spin" style="position: absolute; inset: -5%; border-radius: 50%; border: 1.5px dashed rgba(42,22,38,0.25); animation-duration: 40s"></span>
<span aria-hidden="true" style="position: absolute; inset: 0; border-radius: 50%; background: {V}"></span>
<span aria-hidden="true" style="position: absolute; width: 34%; height: 34%; right: -4%; top: -2%; border-radius: 50%; background: #F7941D" class="bob"></span>
<span aria-hidden="true" style="position: absolute; width: 16%; height: 16%; left: 4%; bottom: 6%; border-radius: 50%; background: #D62F73; animation-delay: -2s" class="bob"></span>
<span class="bob" style="position: absolute; left: -6%; top: 2%; animation-duration: 3s">{fairy(96)}</span>
<div style="position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; color: #FFFFFF; text-align: center">
<span style="font-family: Unbounded, sans-serif; font-size: clamp(72px, 9vw, 120px); font-weight: 500; line-height: 1; letter-spacing: -0.05em">13</span><span style="font-size: 18px">эфиров с практиками</span>
</div>
</div>
</section>
<section class="w" style="padding-top: 8px; padding-bottom: 88px">
<div style="max-width: 40em; display: flex; flex-direction: column; gap: 18px; font-size: 19px; line-height: 1.6">
<p style="margin: 0">Если вы чувствуете в себе дар и хотите понять, с чего начать практику духовного целительства, я приглашаю вас на курс «Целитель. Раскрытие дара».</p>
<p style="margin: 0; color: #5A4756">В 13 эфирах я поделюсь знаниями и практиками, которые использую сама. Мы начнём с того, как замечать своё состояние и понимать, какое убеждение стоит за привычной реакцией. Затем перейдём к инструментам духовного целительства. Вы сможете применять их для себя, поддерживать близких и сделать первые шаги в самостоятельной практике.</p>
</div>
</section>
<section id="program" style="background: {V}; color: #FFFFFF; padding-top: 88px; padding-bottom: 88px; scroll-margin-top: 90px">
<div class="w two">
<div style="display: flex; flex-direction: column; gap: 18px; padding-bottom: 24px"><h2 {H2}>Что вы освоите за 13 эфиров</h2><p style="margin: 0; color: #E7DEFF; max-width: 24em">Все эфиры в записи: смотрите в своём темпе и возвращайтесь к любой теме.</p></div>
<ul style="margin: 0; padding: 0; list-style: none">{lis}</ul>
</div>
</section>
<section class="w" style="padding-top: 88px; padding-bottom: 88px; display: flex; flex-direction: column; gap: 28px">
<h2 {H2}>Кому подойдёт курс</h2>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 16px">
<div style="background: #FFFFFF; border-radius: 28px; padding: 28px; display: flex; flex-direction: column; gap: 12px"><strong style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 20px">Если вы новичок</strong><p style="margin: 0; color: #5A4756; line-height: 1.6">Курс даст вам основу для самостоятельной практики духовного целительства. Можно прийти без подготовки, познакомиться с разными методами и понять, с каких практик хочется начать.</p></div>
<div style="background: #F3EEFC; border-radius: 28px; padding: 28px; display: flex; flex-direction: column; gap: 12px"><strong style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 20px">Если вы уже практикуете</strong><p style="margin: 0; color: #5A4756; line-height: 1.6">Вы сможете пополнить свой запас духовных знаний, добавить новые инструменты в работу и глубже изучить темы, с которыми к вам обращаются люди.</p></div>
</div>
</section>
<section style="background: #FFFFFF">
<div class="w" style="padding-top: 88px; padding-bottom: 88px; display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 40px; align-items: center">
<div style="justify-self: center; width: 220px; aspect-ratio: 3 / 4; border-radius: 10px 22px 22px 10px; background: linear-gradient(135deg, #7B52E0, #4B2A9E); color: #FFFFFF; padding: 26px 22px; box-sizing: border-box; display: flex; flex-direction: column; justify-content: space-between; box-shadow: 0 30px 60px -20px rgba(75,42,158,.55); rotate: -4deg"><span style="font-size: 12px; opacity: .8">Татьяна Тосенко</span><span style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 24px; line-height: 1.1">Раскрытие дара</span><span style="font-size: 12px; opacity: .8">Рабочая тетрадь · 13 эфиров</span></div>
<div style="display: flex; flex-direction: column; gap: 18px">
<h2 {H2}>Подарок участникам</h2>
<p style="margin: 0; font-size: 18px; line-height: 1.6; color: #5A4756">Каждый участник получит мою книгу «Раскрытие дара». К ней можно возвращаться после эфиров и перечитывать нужные темы, когда начнёте практиковать самостоятельно.</p>
<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 14px 18px">{btn("Купить курс", BUY, V, "#FFFFFF")}{price}</div>
</div>
</div>
</section>"""
write("EcoGift.dc.html", "Целитель. Раскрытие дара", body, 1950)

# ---------- Treasury (gold)
G = "#F2B92A"
def pack(tier, name, price, old, items, featured=False):
    bg = "#2A1626" if featured else "#FFFFFF"
    fg = "#FFFFFF" if featured else "#2A1626"
    mut = "#CDBFCA" if featured else "#6E5A69"
    lis = "".join(f'<li style="display: grid; grid-template-columns: 22px 1fr; gap: 6px"><span aria-hidden="true" style="color: {G if featured else OT}; font-weight: 700">{"+" if i.startswith("Всё") else "✓"}</span><span>{i}</span></li>' for i in items)
    badge = f'<span style="position: absolute; top: -14px; left: 28px; background: {G}; color: #2A1626; border-radius: 999px; padding: 6px 14px; font-size: 14px; font-weight: 700">Найповніший</span>' if featured else ""
    b = btn("Купити VIP" if featured else "Купити", "#", G if featured else "#2A1626", "#2A1626" if featured else "#FFFFFF")
    return f"""<article style="position: relative; background: {bg}; color: {fg}; border-radius: 28px; padding: 32px 28px; display: flex; flex-direction: column; gap: 18px">{badge}
<div><div style="font-size: 15px; color: {mut}; font-weight: 600">{tier}</div><h3 style="margin: 4px 0 0; font-family: Unbounded, sans-serif; font-weight: 500; font-size: 24px; line-height: 1.15; letter-spacing: -0.02em">{name}</h3></div>
<div><span style="font-family: Unbounded, sans-serif; font-size: 40px; font-weight: 500; letter-spacing: -0.03em">{price}</span> <s style="color: {mut}">{old}</s></div>
<ul style="margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 10px; font-size: 16px; flex-grow: 1">{lis}</ul>
{b}
</article>"""
body = f"""
<section class="w" style="padding-top: 24px; padding-bottom: 56px; display: flex; flex-direction: column; gap: 24px">
<span style="display: inline-flex; align-self: flex-start; align-items: center; gap: 10px; background: #FFFFFF; border-radius: 999px; padding: 8px 16px; font-size: 15px; font-weight: 600"><span aria-hidden="true" style="width: 10px; height: 10px; border-radius: 50%; background: {G}"></span>Усі практики на 5 років</span>
<h1 {H1} >Скарбниця жіночої сили</h1>
<p style="margin: 0; font-size: 19px; color: #5A4756; max-width: 32em">Медитації, курси та практики в закритому Telegram-каналі. Три пакети: кожен наступний містить усе з попереднього. Один платіж.</p>
</section>
{picker.dc()}
<section style="background: #FFF6DC; padding-top: 88px; padding-bottom: 88px">
<div class="w" style="display: flex; flex-direction: column; gap: 36px">
<h2 {H2}>Як отримати доступ</h2>
<ol class="steps" style="margin: 0; padding: 0; list-style: none">
<li style="display: flex; flex-direction: column; gap: 6px"><span style="font-family: Unbounded, sans-serif; font-size: 36px; font-weight: 500; color: #8A5A00">1</span><strong>Оберіть пакет</strong><span style="color: #5A4756; font-size: 16px">Базовий, Розширений або VIP.</span></li>
<li style="display: flex; flex-direction: column; gap: 6px"><span style="font-family: Unbounded, sans-serif; font-size: 36px; font-weight: 500; color: #8A5A00">2</span><strong>Оплатіть через WayForPay</strong><span style="color: #5A4756; font-size: 16px">Перевірте email: запрошення прийде на нього.</span></li>
<li style="display: flex; flex-direction: column; gap: 6px"><span style="font-family: Unbounded, sans-serif; font-size: 36px; font-weight: 500; color: #8A5A00">3</span><strong>Отримайте лист</strong><span style="color: #5A4756; font-size: 16px">Приблизно за 10 хвилин — посилання в закритий канал.</span></li>
<li style="display: flex; flex-direction: column; gap: 6px"><span style="font-family: Unbounded, sans-serif; font-size: 36px; font-weight: 500; color: #8A5A00">4</span><strong>Займайтеся 5 років</strong><span style="color: #5A4756; font-size: 16px">У своєму темпі. Особистий супровід не входить.</span></li>
</ol>
</div>
</section>"""
body += nextband("Не готові до пакета?", "Почніть із «Жіночої магії достатку»", "EcoAbundance.dc.html", "#F7941D", "#2A1626", "21 день за 11 $")
top = '<div style="background: #2A1626; color: #FFFFFF; text-align: center; font-size: 15px; font-weight: 600; padding: 10px 16px">Чорна п’ятниця: 27–29 листопада, знижки до 88%</div>'
write("EcoTreasury.dc.html", "Скарбниця жіночої сили", body, 2050, picker.DC_SCRIPT, top)
print("ok")
