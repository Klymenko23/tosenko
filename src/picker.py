G = "#F2B92A"
PACKS = [
    {"id": "a", "tier": "Базовий", "name": "Жінка-магніт", "price": "666 ₴", "old": "3 500 ₴", "disc": "−81%", "lvl": 1,
     "note": "Щоб спробувати практики й відчути свою жіночу енергію.", "cta": "Купити Базовий"},
    {"id": "b", "tier": "Розширений", "name": "Нова гілка ймовірності 2027", "price": "998 ₴", "old": "8 500 ₴", "disc": "−88%", "lvl": 2,
     "note": "Для тих, хто хоче працювати з родом, грошима та маніфестацією.", "cta": "Купити Розширений"},
    {"id": "c", "tier": "VIP", "name": "Я — Творець", "price": "3 740 ₴", "old": "24 000 ₴", "disc": "−84%", "lvl": 3,
     "note": "Усе, що є в Скарбниці, разом із курсом «Розкриття дару».", "cta": "Купити VIP"},
]
ITEMS = [(1, "12-денний курс"), (1, "Щоденник бажань"), (1, "Курс про жіночу енергію"), (1, "10 квантових медитацій"),
         (2, "3 вебінари про рід і чакри"), (2, "Модуль маніфестації"), (2, "Кундаліні-йога та грошове мислення"),
         (3, "Курс «Розкриття дару», 13 занять"), (3, "Матриця долі та призначення"), (3, "Інтуїція, підсвідомість, зцілення")]
TIER = {1: "Базовий", 2: "Розширений", 3: "VIP"}
COUNT = {1: 4, 2: 7, 3: 10}

def word(n):
    return "матеріали" if n in (2, 3, 4) else "матеріалів"

CSS = """.tabs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.ptab{font:inherit;text-align:left;cursor:pointer;border-radius:24px;padding:20px 22px;display:flex;flex-direction:column;gap:6px;transition:background .25s ease,color .25s ease,box-shadow .25s ease}.ptab:hover{box-shadow:0 10px 24px rgba(42,22,38,.12)}
.stair{display:flex;align-items:flex-end;gap:4px;height:26px}.stair i{display:block;width:12px;border-radius:3px}
.panel{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,6fr);gap:20px;align-items:start}
@media (max-width:960px){.tabs,.panel{grid-template-columns:1fr}}"""

def stair(lvl, on, off):
    return '<span class="stair" aria-hidden="true">' + "".join(
        f'<i style="height: {8 + 9*k}px; background: {on if k < lvl else off}"></i>' for k in range(3)) + "</span>"

def tab_static(p, sel):
    s = p["id"] == sel
    return (f'<button type="button" class="ptab" data-id="{p["id"]}" aria-pressed="{"true" if s else "false"}" '
            f'style="border: 2px solid {G if s else "rgba(42,22,38,0.12)"}; background: {"#2A1626" if s else "#FFFFFF"}; color: {"#FFFFFF" if s else "#2A1626"}">'
            f'{stair(p["lvl"], G, "rgba(127,127,127,0.3)")}'
            f'<span style="font-size: 15px; font-weight: 600; opacity: .8">{p["tier"]} · {COUNT[p["lvl"]]} {word(COUNT[p["lvl"]])}</span>'
            f'<span style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 20px; line-height: 1.2">{p["name"]}</span>'
            f'<span style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 26px">{p["price"]}</span></button>')

def item_row(label, lvl, inc_html, txt_style, tag_html):
    return f'<li style="display: grid; grid-template-columns: 28px 1fr auto; gap: 10px; align-items: center; padding: 12px 0; border-bottom: 1px solid rgba(42,22,38,0.08)">{inc_html}<span style="{txt_style}">{label}</span>{tag_html}</li>'

def static(sel="b"):
    p = next(x for x in PACKS if x["id"] == sel)
    tabs = "\n".join(tab_static(x, sel) for x in PACKS)
    rows = []
    for i, (lvl, label) in enumerate(ITEMS):
        inc = lvl <= p["lvl"]
        rows.append(item_row(label, lvl,
            f'<span class="ic" data-i="{i}" aria-hidden="true" style="width: 26px; height: 26px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 14px; background: {G if inc else "rgba(42,22,38,0.08)"}; color: {"#2A1626" if inc else "#9A8794"}">{"✓" if inc else "—"}</span>',
            f'font-weight: {600 if inc else 400}; color: {"#2A1626" if inc else "#9A8794"}',
            f'<span style="font-size: 13px; font-weight: 600; color: #8A5A00; background: #FFF6DC; border-radius: 999px; padding: 3px 10px">{TIER[lvl]}</span>').replace("<li ", f'<li data-lvl="{lvl}" '))
    return f'''<section id="packs" class="w" style="padding-bottom: 96px; display: flex; flex-direction: column; gap: 24px">
<p style="margin: 0; font-size: 18px; max-width: 40em"><strong>Три пакети — як три сходинки.</strong> Кожен наступний містить усе з попереднього й додає нове. Натисніть на пакет, щоб побачити, що в нього входить.</p>
<div class="tabs">
{tabs}
</div>
<div class="panel">
<div style="background: #2A1626; color: #FFFFFF; border-radius: 28px; padding: 32px; display: flex; flex-direction: column; gap: 14px">
<span id="pk-tier" style="font-weight: 600; color: {G}">{p["tier"]}</span>
<span id="pk-name" style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 28px; line-height: 1.15">{p["name"]}</span>
<span style="display: flex; align-items: baseline; gap: 12px; flex-wrap: wrap"><span id="pk-price" style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 48px; letter-spacing: -0.03em">{p["price"]}</span><s id="pk-old" style="color: #CDBFCA">{p["old"]}</s><span id="pk-disc" style="background: {G}; color: #2A1626; border-radius: 999px; padding: 4px 12px; font-weight: 700; font-size: 15px">{p["disc"]}</span></span>
<span id="pk-note" style="color: #E9DDE6">{p["note"]}</span>
<span id="pk-count" style="font-weight: 600">{COUNT[p["lvl"]]} з 10 матеріалів Скарбниці</span>
<a id="pk-cta" class="btn" href="checkout.html?p=skarb-{sel}" style="background: {G}; color: #2A1626; text-decoration: none; border-radius: 999px; padding: 18px 30px; font-weight: 700; min-height: 56px; box-sizing: border-box; display: inline-flex; align-items: center; justify-content: center">{p["cta"]}</a>
</div>
<div style="background: #FFFFFF; border-radius: 28px; padding: 20px 28px">
<ul id="pk-list" style="margin: 0; padding: 0; list-style: none; font-size: 16px">
{chr(10).join(rows)}
</ul>
</div>
</div>
</section>'''

JS = """
var PK = { %s };
var IT = [%s];
document.querySelectorAll('.ptab').forEach(function (b) {
b.addEventListener('click', function () {
var p = PK[b.dataset.id];
document.querySelectorAll('.ptab').forEach(function (o) {
var on = o === b;
o.setAttribute('aria-pressed', on ? 'true' : 'false');
o.style.background = on ? '#2A1626' : '#FFFFFF';
o.style.color = on ? '#FFFFFF' : '#2A1626';
o.style.borderColor = on ? '#F2B92A' : 'rgba(42,22,38,0.12)';
});
document.getElementById('pk-cta').href = 'checkout.html?p=skarb-' + b.dataset.id.replace('c','c');
['tier', 'name', 'price', 'old', 'disc', 'note', 'cta'].forEach(function (k) { document.getElementById('pk-' + k).textContent = p[k]; });
document.getElementById('pk-count').textContent = p.count + ' з 10 матеріалів Скарбниці';
document.querySelectorAll('#pk-list li').forEach(function (li) {
var inc = Number(li.dataset.lvl) <= p.lvl;
var ic = li.querySelector('.ic'), tx = li.children[1];
ic.textContent = inc ? '✓' : '—';
ic.style.background = inc ? '#F2B92A' : 'rgba(42,22,38,0.08)';
ic.style.color = inc ? '#2A1626' : '#9A8794';
tx.style.fontWeight = inc ? '600' : '400';
tx.style.color = inc ? '#2A1626' : '#9A8794';
});
});
});
""" % (", ".join(f'{p["id"]}: {{tier: "{p["tier"]}", name: "{p["name"]}", price: "{p["price"]}", old: "{p["old"]}", disc: "{p["disc"]}", note: "{p["note"]}", cta: "{p["cta"]}", lvl: {p["lvl"]}, count: {COUNT[p["lvl"]]}}}' for p in PACKS), "")

# ---- design-canvas version
def dc():
    tabs = f'''<sc-for list="{{{{tabs}}}}" as="t" hint-placeholder-count="3">
<button type="button" class="ptab" onClick="{{{{t.pick}}}}" aria-pressed="{{{{t.pressed}}}}" style="border: 2px solid {{{{t.border}}}}; background: {{{{t.bg}}}}; color: {{{{t.fg}}}}">
<span class="stair" aria-hidden="true"><i style="height: 8px; background: {G}"></i><i style="height: 17px; background: {{{{t.s2}}}}"></i><i style="height: 26px; background: {{{{t.s3}}}}"></i></span>
<span style="font-size: 15px; font-weight: 600; opacity: .8">{{{{t.meta}}}}</span>
<span style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 20px; line-height: 1.2">{{{{t.name}}}}</span>
<span style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 26px">{{{{t.price}}}}</span>
</button>
</sc-for>'''
    rows = f'''<sc-for list="{{{{items}}}}" as="it" hint-placeholder-count="10">
<li style="display: grid; grid-template-columns: 28px 1fr auto; gap: 10px; align-items: center; padding: 12px 0; border-bottom: 1px solid rgba(42,22,38,0.08)"><span aria-hidden="true" style="width: 26px; height: 26px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 14px; background: {{{{it.ibg}}}}; color: {{{{it.ifg}}}}">{{{{it.icon}}}}</span><span style="font-weight: {{{{it.w}}}}; color: {{{{it.c}}}}">{{{{it.label}}}}</span><span style="font-size: 13px; font-weight: 600; color: #8A5A00; background: #FFF6DC; border-radius: 999px; padding: 3px 10px">{{{{it.tier}}}}</span></li>
</sc-for>'''
    s = static("b")
    import re
    s = re.sub(r'<div class="tabs">.*?</div>\n<div class="panel">', f'<div class="tabs">\n{tabs}\n</div>\n<div class="panel">', s, flags=re.S)
    s = re.sub(r'<ul id="pk-list"([^>]*)>.*?</ul>', lambda m: f'<ul id="pk-list"{m.group(1)}>\n{rows}\n</ul>', s, flags=re.S)
    p = PACKS[1]
    for k in ["tier", "name", "price", "old", "disc", "note", "cta"]:
        s = s.replace(f'id="pk-{k}"', f'data-k="{k}"', 1)
        s = re.sub(r'(data-k="' + k + r'"[^>]*>)' + re.escape(p[k]) + "<", r"\1{{sel." + k + "}}<", s, count=1)
    s = s.replace(f'>{COUNT[2]} з 10 матеріалів Скарбниці<', '>{{sel.count}} з 10 матеріалів Скарбниці<')
    return s

DC_SCRIPT = """class Component extends DCLogic {
constructor(props) {
super(props);
this.state = { sel: 'b' };
}
renderVals() {
const P = %s;
const IT = %s;
const sel = P.find((p) => p.id === this.state.sel);
return {
sel: sel,
tabs: P.map((p) => {
const on = p.id === sel.id;
return { name: p.name, price: p.price, meta: p.tier + ' · ' + p.count + ' ' + p.word, pressed: on ? 'true' : 'false', bg: on ? '#2A1626' : '#FFFFFF', fg: on ? '#FFFFFF' : '#2A1626', border: on ? '#F2B92A' : 'rgba(42,22,38,0.12)', s2: p.lvl >= 2 ? '#F2B92A' : 'rgba(127,127,127,0.3)', s3: p.lvl >= 3 ? '#F2B92A' : 'rgba(127,127,127,0.3)', pick: () => this.setState({ sel: p.id }) };
}),
items: IT.map((it) => {
const inc = it[0] <= sel.lvl;
return { label: it[1], tier: it[2], icon: inc ? '✓' : '—', ibg: inc ? '#F2B92A' : 'rgba(42,22,38,0.08)', ifg: inc ? '#2A1626' : '#9A8794', w: inc ? 600 : 400, c: inc ? '#2A1626' : '#9A8794' };
})
};
}
}""" % ("[" + ", ".join(f"{{ id: '{p['id']}', tier: '{p['tier']}', name: '{p['name']}', price: '{p['price']}', old: '{p['old']}', disc: '{p['disc']}', note: '{p['note']}', cta: '{p['cta']}', lvl: {p['lvl']}, count: {COUNT[p['lvl']]}, word: '{word(COUNT[p['lvl']])}' }}" for p in PACKS) + "]",
       "[" + ", ".join(f"[{l}, '{t}', '{TIER[l]}']" for l, t in ITEMS) + "]")
