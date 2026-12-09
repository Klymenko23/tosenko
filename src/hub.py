import os as _os
BASE = _os.path.dirname(_os.path.abspath(__file__)) + "/"
import sys
sys.path.insert(0, BASE)
from fairy import fairy, star, ANIM_CSS
IMG = {"selfc": "/_blob/5e1fc0a7d3b94c2e8f6a1b2c3d4e5f60", "nam": "/_blob/7a3b1c9e0d2f4e6a8b5c7d9e1f3a5b70", "arm": "/_blob/c8f99ef3b9506ae9f7ab3da698595ae7", "self": "/_blob/12b8f4feb3269ffba4c73ac2a1201c44",
       "dream": "/_blob/f8f3fc00579fa5a01ba6aef0ed5436d9", "lap": "/_blob/e72e26598a09e66c1da7f272bc821811"}
H2 = 'style="margin: 0; font-family: Unbounded, sans-serif; font-weight: 500; font-size: clamp(30px, 3.6vw, 48px); line-height: 1.08; letter-spacing: -0.03em"'

ticker_items = ["21 день до мислення достатку", "кундалини-йога в Telegram", "13 эфиров «Раскрытия дара»", "тета-разбор онлайн", "21 утренняя настройка", "навчайтеся в особистому кабінеті"]
tick = "".join(f'<span style="display: inline-flex; align-items: center; gap: 28px; padding-right: 28px">{t}{star(12, "#D62F73")}</span>' for t in ticker_items)

sparks = "".join(f'<span class="trail" style="animation-delay: {0.18*i:.2f}s">{star(10 - i, ["#F2B92A", "#D62F73", "#6A3FD0", "#F7941D"][i % 4])}</span>' for i in range(1, 5))

stars_bg = "".join(f'<span aria-hidden="true" class="tw2" style="position: absolute; left: {x}%; top: {y}%; animation-delay: {d}s">{star(s, c)}</span>'
                   for x, y, d, s, c in [(4, 10, 0, 12, "#F2B92A"), (44, 8, .6, 10, "#D62F73"), (38, 70, 1.1, 14, "#6A3FD0"), (92, 52, .3, 12, "#F7941D"), (60, 92, .9, 10, "#F2B92A"), (8, 86, 1.4, 12, "#D62F73")])

html = f'''<!doctype html>
<html lang="uk">
<head>
<meta charset="utf-8">
<title>Тетяна Тосенко — курси та практики</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@400;500;600&family=Manrope:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#FBF7F4}}
a,button{{color:#2A1626}}a:focus-visible,button:focus-visible{{outline:2px solid #6A3FD0;outline-offset:3px}}
.w{{max-width:1240px;margin:0 auto;padding:0 40px;box-sizing:border-box}}
.nav{{display:flex;gap:30px}}
.hero{{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:40px;align-items:center;position:relative}}
.arch{{position:relative;width:100%;max-width:440px;aspect-ratio:3/4;margin:20px auto 40px}}.ring{{animation:spin 60s linear infinite}}
.planet{{position:absolute;border-radius:50%;display:flex;align-items:center;justify-content:center;text-align:center;text-decoration:none;font-family:Unbounded,sans-serif;font-weight:500;line-height:1.1;transition:scale .3s ease;animation:bob 5s ease-in-out infinite}}.planet:hover{{scale:1.1}}
.flyer{{position:absolute;left:0;top:0;offset-path:path("M -140 -30 C 180 -60, 470 40, 650 300 S 940 60, 1320 90");offset-rotate:0deg;animation:fly 13s ease-in-out infinite;pointer-events:none;z-index:3}}
.trail{{position:absolute;left:0;top:0;offset-path:path("M -140 -30 C 180 -60, 470 40, 650 300 S 940 60, 1320 90");offset-rotate:0deg;animation:fly 13s ease-in-out infinite;pointer-events:none;z-index:2}}
@keyframes fly{{0%{{offset-distance:0%;opacity:0}}6%{{opacity:1}}90%{{opacity:1}}100%{{offset-distance:100%;opacity:0}}}}
.tw2{{animation:tw 2.2s ease-in-out infinite}}
.mqbar{{position:relative;margin:28px 0 8px;padding:15px 0;overflow:hidden;white-space:nowrap;font-size:15px;font-weight:600;color:#2A1626;background:linear-gradient(90deg,#FCE3EE,#F3EEFC 50%,#FFF1DC);border-top:1px solid rgba(214,47,115,.18);border-bottom:1px solid rgba(106,63,208,.18)}}.marq{{display:flex;width:max-content;animation:marq 48s linear infinite}}@keyframes marq{{to{{transform:translateX(-50%)}}}}
.bento{{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:20px}}.s7{{grid-column:span 7}}.s5{{grid-column:span 5}}
.card{{border-radius:32px;overflow:hidden;text-decoration:none;display:flex;min-height:420px;transition:translate .35s ease,box-shadow .35s ease}}.card:hover{{translate:0 -8px;box-shadow:0 26px 50px rgba(42,22,38,.18)}}
.gl{{position:relative;min-height:520px;color:#FFFFFF;flex-direction:column;justify-content:flex-end;isolation:isolate;box-shadow:0 30px 60px -36px rgba(42,22,38,.45)}}
.glimg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-1}}
.gl::after{{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(to top,rgba(20,10,20,.45),rgba(20,10,20,0) 55%);pointer-events:none}}
.glchip{{position:absolute;left:16px;top:16px;display:inline-flex;align-items:center;gap:8px;padding:8px 14px;border-radius:999px;font-size:13px;font-weight:600;color:#FFFFFF;background:rgba(255,255,255,.18);-webkit-backdrop-filter:blur(16px) saturate(170%);backdrop-filter:blur(16px) saturate(170%);border:1px solid rgba(255,255,255,.35);box-shadow:inset 0 1px 0 rgba(255,255,255,.45)}}.glchip i{{width:8px;height:8px;border-radius:50%;box-shadow:0 0 10px var(--c)}}
.glbadge{{position:absolute;right:16px;top:16px;padding:10px 16px;border-radius:999px;font-family:Unbounded,sans-serif;font-weight:500;font-size:18px;color:#FFFFFF;background:linear-gradient(135deg,rgba(214,47,115,.75),rgba(214,47,115,.45));-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px);border:1px solid rgba(255,255,255,.45);box-shadow:inset 0 1px 0 rgba(255,255,255,.5),0 10px 30px -10px rgba(214,47,115,.7)}}
.glass{{position:relative;margin:12px;padding:22px 22px 20px;border-radius:24px;display:flex;flex-direction:column;gap:10px;background:linear-gradient(160deg,rgba(255,255,255,.22),rgba(255,255,255,.06) 45%,rgba(40,18,36,.34)),rgba(30,14,28,.2);-webkit-backdrop-filter:blur(22px) saturate(180%);backdrop-filter:blur(22px) saturate(180%);border:1px solid rgba(255,255,255,.38);box-shadow:inset 0 1px 0 rgba(255,255,255,.55),inset 0 -1px 0 rgba(255,255,255,.08),0 20px 40px -24px rgba(20,10,20,.6);transition:translate .4s ease}}
.glass::before{{content:"";position:absolute;left:22px;right:22px;top:0;height:1px;background:linear-gradient(90deg,transparent,var(--c),transparent);opacity:.9}}
.gl:hover .glass{{translate:0 -4px}}
.glt{{font-family:Unbounded,sans-serif;font-weight:500;font-size:clamp(22px,2.1vw,28px);line-height:1.1;letter-spacing:-.02em;text-shadow:0 1px 18px rgba(20,10,20,.25)}}
.gld{{font-size:15px;line-height:1.5;color:rgba(255,255,255,.86)}}
.glp{{font-family:Unbounded,sans-serif;font-size:24px;font-weight:500}}.glp s{{font-family:Manrope,sans-serif;font-size:15px;opacity:.6;margin-left:6px}}
.glpk{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}}.glpk>span{{display:flex;flex-direction:column;gap:2px;padding:10px 12px;border-radius:14px;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.22);font-size:13px;color:rgba(255,255,255,.85)}}.glpk b{{font-size:15px;color:#FFFFFF;white-space:nowrap}}
.glrow{{display:flex;justify-content:flex-end;margin-top:4px}}.glcta{{border-radius:999px;padding:12px 20px;font-weight:700;font-size:15px;box-shadow:inset 0 1px 0 rgba(255,255,255,.45),0 10px 24px -12px var(--c)}}
@supports not ((backdrop-filter:blur(1px)) or (-webkit-backdrop-filter:blur(1px))){{.glass{{background:rgba(40,18,36,.72)}}}}
.cc{{position:relative;background-image:linear-gradient(155deg,rgba(255,255,255,.28),rgba(255,255,255,0) 38%,rgba(42,22,38,.08));border:1px solid rgba(255,255,255,.35);box-shadow:inset 0 1px 0 rgba(255,255,255,.55),0 30px 60px -38px var(--c)}}.cc.col{{flex-direction:column}}
.cbody{{flex:1 1 55%;padding:32px;display:flex;flex-direction:column;gap:12px;min-width:0}}
.cph{{position:relative;flex:1 1 45%;min-width:0;min-height:260px;overflow:hidden;margin:8px;border-radius:26px}}.cc.col .cph{{flex:none;height:220px;margin:8px 8px 0}}
.cph img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.ctl{{font-family:Unbounded,sans-serif;font-weight:500;font-size:clamp(22px,2.2vw,30px);line-height:1.1;letter-spacing:-.02em}}
.cds{{font-size:15px;line-height:1.55}}
.crow{{margin-top:auto;padding-top:8px;display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}}
.cpr{{font-family:Unbounded,sans-serif;font-size:26px;font-weight:500}}.cpr s{{font-family:Manrope,sans-serif;font-size:15px;opacity:.6;margin-left:6px}}
.cbtn{{border-radius:999px;padding:12px 20px;font-weight:700;font-size:15px;transition:translate .3s ease}}.cc:hover .cbtn{{translate:2px 0}}
.cbtn.dark{{background:#2A1626;color:#FFFFFF;box-shadow:inset 0 1px 0 rgba(255,255,255,.18)}}.cbtn.light{{background:rgba(255,255,255,.92);color:#2A1626;box-shadow:inset 0 1px 0 #FFFFFF,0 8px 20px -10px rgba(42,22,38,.4)}}
.cpk{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}}.cpk>span{{display:flex;flex-direction:column;gap:2px;padding:10px 12px;border-radius:16px;background:rgba(255,255,255,.38);border:1px solid rgba(255,255,255,.55);box-shadow:inset 0 1px 0 rgba(255,255,255,.7);font-size:13px}}.cpk b{{font-size:16px;white-space:nowrap}}
.card img{{transition:scale .6s ease}}.card:hover img{{scale:1.06}}
.quiz{{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:48px;align-items:start}}
.plat{{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:56px;align-items:center}}
.cgrid{{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:40px;align-items:center}}
.osys{{position:relative;width:100%;max-width:560px;aspect-ratio:1;margin:0 auto}}
.osys:hover .oring,.osys:hover .oplan{{animation-play-state:paused}}
.oring{{position:absolute;border-radius:50%;border:1.5px dashed rgba(42,22,38,.16);animation:spin 60s linear infinite}}
.oplan{{position:absolute;left:50%;top:0;border-radius:50%;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;text-decoration:none;gap:2px;padding:6px;box-sizing:border-box;animation:unspin 60s linear infinite;transition:scale .3s ease}}.oplan:hover{{scale:1.12}}
.oplan strong{{font-family:Unbounded,sans-serif;font-weight:500;font-size:12px;line-height:1.15}}.oplan span{{font-size:12px;font-weight:700;opacity:.9}}
.ocore svg{{width:78%;height:78%}}.ocore{{position:absolute;inset:33%;border-radius:50%;background:radial-gradient(circle,#FFFFFF 0%,#FCE3EE 55%,rgba(252,227,238,0) 72%);display:flex;align-items:center;justify-content:center;animation:pulse 4s ease-in-out infinite}}
.oplan{{color:#FFFFFF!important;isolation:isolate}}.oplan::before{{content:"";position:absolute;inset:0;border-radius:50%;z-index:1;pointer-events:none;background:radial-gradient(circle at 30% 26%,rgba(255,255,255,.6),rgba(255,255,255,0) 30%),radial-gradient(circle at 34% 30%,rgba(20,8,24,0) 45%,rgba(20,8,24,.5) 100%);box-shadow:inset -8px -10px 18px rgba(20,8,24,.3),inset 4px 5px 10px rgba(255,255,255,.3)}}.oplan strong,.oplan span{{position:relative;z-index:3;text-shadow:0 1px 8px rgba(20,8,24,.55)}}
.pAb{{background:radial-gradient(ellipse 22% 13% at 64% 64%,#B8471A 0 55%,rgba(184,71,26,0) 70%),linear-gradient(168deg,#F7941D 0%,#E57A1C 12%,#FBB866 20%,#EE8420 30%,#D2661B 40%,#F9A445 52%,#E07019 64%,#FBB866 74%,#E8801E 86%,#C85E1C 100%)!important}}
.pTa{{background:radial-gradient(circle at 70% 70%,rgba(110,14,56,.55),rgba(110,14,56,0) 50%),radial-gradient(circle at 38% 38%,#F47AAB,#D62F73 55%,#8E1A4B)!important}}.pTa::after{{content:"";position:absolute;left:-34%;right:-34%;top:41%;height:18%;border-radius:50%;border:2.5px solid rgba(242,185,42,.9);box-shadow:0 0 0 4px rgba(255,255,255,.18),0 0 14px rgba(242,185,42,.5);transform:rotate(-20deg);z-index:2;pointer-events:none}}
.pGi{{background:radial-gradient(circle at 68% 28%,rgba(198,178,255,.9) 0 6%,rgba(198,178,255,0) 26%),radial-gradient(ellipse 60% 18% at 50% 58%,rgba(160,130,255,.55),rgba(160,130,255,0) 70%),conic-gradient(from 30deg,#6A3FD0,#9677F0,#4B22A8,#7F58E2,#5A30C0,#6A3FD0)!important}}
.pTr{{background:radial-gradient(circle at 28% 62%,#B98012 0 7%,rgba(185,128,18,0) 9%),radial-gradient(circle at 64% 28%,#C99020 0 5%,rgba(201,144,32,0) 7%),radial-gradient(circle at 72% 70%,#B98012 0 9%,rgba(185,128,18,0) 11%),radial-gradient(circle at 46% 84%,#D9A21F 0 4%,rgba(217,162,31,0) 6%),radial-gradient(circle at 50% 46%,#E2AA22 0 3%,rgba(226,170,34,0) 5%),radial-gradient(circle at 40% 38%,#FFE08A,#F2B92A 55%,#A9740B)!important}}
.oring{{pointer-events:none}}.oplan{{pointer-events:auto;z-index:2}}.ocore{{pointer-events:none}}@keyframes unspin{{to{{rotate:-360deg}}}}@keyframes pulse{{0%,100%{{scale:1}}50%{{scale:1.08}}}}
@media (prefers-reduced-motion:reduce){{.oring,.oplan,.ocore{{animation:none}}}}
.kund{{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:48px;align-items:center}}.kring{{position:relative;aspect-ratio:1;max-width:340px;width:100%;justify-self:center}}.kring span{{position:absolute;border-radius:50%;border:1.5px solid rgba(242,185,42,.5);animation:kpulse 6s ease-in-out infinite}}.kring span:nth-child(1){{inset:0}}.kring span:nth-child(2){{inset:14%;animation-delay:-2s;border-color:rgba(214,47,115,.6)}}.kring span:nth-child(3){{inset:28%;animation-delay:-4s;background:radial-gradient(circle,#6A3FD0,#3B1F5E);border:none}}.kring b{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:Unbounded,sans-serif;font-weight:500;font-size:54px;line-height:1}}.kring small{{font-family:Manrope,sans-serif;font-size:14px;font-weight:600;margin-top:6px;color:#E9DDE6}}@keyframes kpulse{{50%{{scale:1.04;opacity:.75}}}}@media (prefers-reduced-motion:reduce){{.kring span{{animation:none}}}}@media (max-width:860px){{.kund{{grid-template-columns:1fr}}.kring{{max-width:220px;order:-1}}}}.minis{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}}.mini{{border-radius:32px;padding:32px;display:flex;flex-direction:column;gap:14px}}.mini h3{{margin:0;font-family:Unbounded,sans-serif;font-weight:500;font-size:clamp(22px,2.4vw,28px);line-height:1.15}}.mini p{{margin:0;font-size:17px;line-height:1.55}}.mini .msub{{font-size:15px;color:#5A4756}}.mtag{{align-self:flex-start;background:#FFFFFF;border-radius:999px;padding:7px 14px;font-size:14px;font-weight:700}}.mbuy{{margin-top:auto;padding-top:10px;display:flex;flex-wrap:wrap;align-items:center;gap:14px 18px}}.mbuy a{{text-decoration:none;border-radius:999px;padding:16px 26px;font-weight:700;min-height:52px;box-sizing:border-box;display:inline-flex;align-items:center}}.mbuy b{{font-family:Unbounded,sans-serif;font-weight:500;font-size:24px}}.mbuy s{{opacity:.6}}@media (max-width:860px){{.minis{{grid-template-columns:1fr}}.mini{{padding:24px}}}}.sess{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}}.revs{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;align-items:start}}.mover{{display:none}}.sesc{{transition:translate .3s ease,box-shadow .3s ease}}.sesc:hover{{translate:0 -4px;box-shadow:0 20px 40px -24px rgba(42,22,38,.35)}}.mfairy{{display:none}}
.about{{display:grid;grid-template-columns:minmax(0,6fr) minmax(0,5fr);gap:64px;align-items:center}}
{ANIM_CSS}
@media (max-width:960px){{.nav,.flyer,.trail,.login{{display:none}}.mfairy{{display:block}}.arch{{order:-1}}.qres{{min-height:0!important}}.qwait{{min-height:0!important;flex-direction:row!important;padding:12px 18px!important;border-radius:20px!important;justify-content:flex-start!important;text-align:left!important}}.qwait svg{{width:56px;height:56px}}.dk{{display:none!important}}.arch{{max-width:none!important;width:calc(100% + 16px);margin:4px -8px 20px!important;aspect-ratio:auto;height:min(66vh,560px)}}.arch>.ring,.arch>a{{display:none!important}}.hcta>a:first-child{{display:none!important}}.arch>div{{border-radius:28px!important}}.arch img{{object-position:62% 30%!important}}.arch .bob{{left:auto!important;right:6px;top:10px!important}}.mover{{display:flex;flex-direction:column;gap:10px;position:absolute;left:0;right:0;bottom:0;padding:90px 20px 22px;color:#FFFFFF;background:linear-gradient(to top,rgba(42,22,38,.88) 0%,rgba(42,22,38,.55) 55%,rgba(42,22,38,0) 100%)}}.hero{{gap:16px;padding-bottom:28px!important}}#branches{{padding-top:36px!important}}.hcta{{display:none!important}}.hero>div:not(.arch){{display:none!important}}.arch{{margin-bottom:8px!important}}.mh,#quiz,#platform{{display:none!important}}.bento{{display:flex!important;align-items:stretch;overflow-x:auto;scroll-snap-type:x mandatory;gap:12px;margin:0 -18px;padding:4px 18px 16px;scrollbar-width:none}}.bento::-webkit-scrollbar,.revs::-webkit-scrollbar{{display:none}}.bento>.card{{flex:0 0 86%;scroll-snap-align:center}}.revs{{display:flex!important;overflow-x:auto;scroll-snap-type:x mandatory;gap:12px;margin:0 -18px;padding:4px 18px 16px;scrollbar-width:none}}.revs>*{{flex:0 0 86%;scroll-snap-align:center}}#sessions,#about>div,#reviews{{padding-top:56px!important;padding-bottom:56px!important}}#branches{{padding-bottom:40px!important}}.hero{{padding-bottom:8px!important}}.hero,.about,.quiz,.plat,.cgrid{{grid-template-columns:1fr}}.cgrid{{gap:4px!important}}.sess{{grid-template-columns:1fr;gap:10px}}.sesc{{display:grid!important;grid-template-columns:1fr auto;align-items:baseline;gap:2px 12px;padding:16px 20px!important;min-height:0!important}}.sesc>span:nth-child(2){{font-size:24px!important}}.sesc>p{{grid-column:1/-1;font-size:14px!important}}#about .about>div:first-child{{max-width:240px!important}}.revs{{grid-template-columns:1fr}}.osys{{max-width:none;width:100%;margin:12px auto}}.oplan{{scale:.8}}.osys>.oring:nth-child(2),.osys>.oring:nth-child(4){{inset:23%!important}}.osys>.oring:nth-child(3),.osys>.oring:nth-child(5){{inset:9%!important}}.ocore{{inset:35%!important}}.s7,.s5{{grid-column:span 12}}.card{{min-height:0;flex-direction:column}}.cph{{flex:none!important;height:300px;min-height:0;margin:8px 8px 0!important;order:-1}}.cbody{{padding:20px 20px 22px}}.bento .cds{{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}}.bento .cph{{height:260px!important}}.w{{padding:0 20px}}.planet{{font-size:12px!important}}}}
</style>
</helmet>
<div style="font-family: Manrope, system-ui, sans-serif; color: #2A1626; background: #FBF7F4; font-size: 17px; line-height: 1.6; overflow: hidden">

<header class="w" style="display: flex; align-items: center; justify-content: space-between; gap: 16px; padding-top: 22px; padding-bottom: 22px">
<a href="#top" style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 18px; text-decoration: none; white-space: nowrap">Тетяна Тосенко</a>
<nav class="nav" style="font-size: 15px">
<a href="#branches" style="text-decoration: none">Курси</a>
<a href="#quiz" style="text-decoration: none">Підібрати курс</a>
<a href="#platform" style="text-decoration: none">Платформа</a>
<a href="vidguky.html" style="text-decoration: none">Відгуки</a>
<a href="pro-mene.html" style="text-decoration: none">Про мене</a>
</nav>
<div style="display: flex; align-items: center; gap: 18px">
<a class="login" href="Cabinet.dc.html" style="font-weight: 600; font-size: 15px">Увійти</a>
</div>
</header>

<section id="top" class="w hero" style="padding-top: 24px; padding-bottom: 80px">
<div class="flyer">{fairy(84)}</div>
{sparks}
<div style="display: flex; flex-direction: column; gap: 26px; position: relative">
<span class="rise dk" style="display: inline-flex; align-self: flex-start; align-items: center; gap: 10px; background: #FFFFFF; border-radius: 999px; padding: 8px 16px; font-size: 15px; font-weight: 600">{star(14, "#D62F73")}Кундалини-йога и тета-хилинг</span>
<h1 class="rise d1 dk" style="margin: 0; font-family: Unbounded, sans-serif; font-weight: 500; font-size: clamp(40px, 5.4vw, 76px); line-height: 1.02; letter-spacing: -0.035em">Тетяна Тосенко</h1>
<p class="rise d2 dk" style="margin: 0; font-size: 21px; line-height: 1.45; color: #2A1626; max-width: 26em">Твій духовний наставник. Вилікую душу через підсвідомість і активую ДНК жіночого щастя.</p>
<p class="rise d2 mh" style="margin: 0; font-size: 17px; color: #5A4756; max-width: 30em">Нахожу убеждения, которые мешают в отношениях, деньгах и предназначении, и помогаю заменить их на новые через тета-разборы, кундалини-йогу, медитации и авторские курсы.</p>
<div class="rise d3 hcta" style="display: flex; flex-wrap: wrap; align-items: center; gap: 16px">
<a href="podarunok.html" style="background: #D62F73; color: #FFFFFF; text-decoration: none; border-radius: 999px; padding: 18px 30px; font-weight: 700; min-height: 56px; box-sizing: border-box; display: inline-flex; align-items: center">Отримати медитацію в подарунок</a>
<a href="#branches" style="font-weight: 600; padding: 12px 0">Обрати курс</a>
</div>
</div>

<div class="arch">
{stars_bg}
<div class="ring" aria-hidden="true" style="position: absolute; inset: -14px; border-radius: 999px 999px 40px 40px; border: 1.5px dashed rgba(214,47,115,0.35); animation: none"></div>
<div style="position: absolute; inset: 0; border-radius: 999px 999px 32px 32px; overflow: hidden; background: #F6D3E3; box-shadow: 0 40px 80px -30px rgba(42,22,38,0.35)">
<img src="{IMG["arm"]}" alt="Тетяна Тосенко в кріслі біля вікна" style="width: 100%; height: 100%; object-fit: cover; object-position: 60% 40%">
<div class="mover">
<span style="display: inline-flex; align-self: flex-start; align-items: center; gap: 8px; background: rgba(255,255,255,.18); backdrop-filter: blur(8px); border-radius: 999px; padding: 6px 12px; font-size: 13px; font-weight: 600">{star(12, "#F2B92A")}Майстер-практик ThetaHealing®</span>
<span style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 32px; line-height: 1.05; letter-spacing: -0.03em">Тетяна Тосенко</span>
<span style="font-size: 16px; line-height: 1.4; opacity: .92">Твій духовний наставник. Вилікую душу через підсвідомість і активую ДНК жіночого щастя.</span>
<a href="podarunok.html" style="margin-top: 6px; align-self: stretch; background: #D62F73; color: #FFFFFF; text-decoration: none; border-radius: 999px; padding: 15px 22px; font-weight: 700; min-height: 52px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; white-space: nowrap">Медитація в подарунок</a>
</div>
</div>
<span class="bob" aria-hidden="true" style="position: absolute; left: -48px; top: 30%; z-index: 2">{fairy(92)}</span>
<a href="#branches" style="position: absolute; right: -22px; bottom: 36px; z-index: 2; background: #FFFFFF; border-radius: 18px; padding: 12px 16px; text-decoration: none; color: #2A1626; box-shadow: 0 18px 40px -16px rgba(42,22,38,.35); display: flex; flex-direction: column; gap: 2px"><strong style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 15px">Курсы и практики</strong><span style="font-size: 13px; color: #5A4756">от 7 $, доступ сразу</span></a>
</div>
</section>

<div class="mqbar" aria-label="Коротко про курси">
<div class="marq">{tick}{tick}</div>
</div>

<section id="branches" class="w" style="padding-top: 96px; padding-bottom: 104px; display: flex; flex-direction: column; gap: 32px">
<div class="cgrid">
<div style="display: flex; flex-direction: column; gap: 14px">
<h2 {H2}>Курси Тетяни</h2>
<p style="margin: 0; color: #5A4756; font-size: 18px; max-width: 30em">Чотири гілки одного шляху. Почніть з будь-якої — кожна веде глибше, а всі разом складаються у вашу власну систему.</p>
<p style="margin: 0; color: #6E5A69; font-size: 15px">Натисніть на планету, щоб відкрити курс.</p>
</div>
<div class="osys" aria-label="Курси Тетяни">
<div class="ocore" aria-hidden="true"><span class="bob">{fairy(110)}</span></div>
<div class="oring" style="inset: 20%; animation-duration: 80s; animation-delay: -0s"><a href="EcoAbundance.dc.html" class="oplan pAb" style="width: 96px; height: 96px; margin-left: -48px; margin-top: -48px; background: #F7941D; color: #2A1626; box-shadow: 0 16px 36px rgba(247,148,29,.45); animation-duration: 80s; animation-delay: -0s"><strong>Достаток</strong><span>21 день</span></a></div>
<div class="oring" style="inset: 6%; animation-duration: 80s; animation-delay: -20s"><a href="EcoExpress.dc.html" class="oplan pTa" style="width: 88px; height: 88px; margin-left: -44px; margin-top: -44px; background: #D62F73; color: #FFFFFF; box-shadow: 0 16px 36px rgba(214,47,115,.45); animation-duration: 80s; animation-delay: -20s"><strong>Таємниця</strong><span>550 ₴</span></a></div>
<div class="oring" style="inset: 20%; border-color: transparent; animation-duration: 80s; animation-delay: -40s"><a href="EcoGift.dc.html" class="oplan pGi" style="width: 104px; height: 104px; margin-left: -52px; margin-top: -52px; background: #6A3FD0; color: #FFFFFF; box-shadow: 0 16px 36px rgba(106,63,208,.45); animation-duration: 80s; animation-delay: -40s"><strong>Розкриття дару</strong><span>5 500 ₴</span></a></div>
<div class="oring" style="inset: 6%; border-color: transparent; animation-duration: 80s; animation-delay: -60s"><a href="#kundalini" class="oplan pTr" style="width: 100px; height: 100px; margin-left: -50px; margin-top: -50px; background: #F2B92A; color: #2A1626; box-shadow: 0 16px 36px rgba(242,185,42,.5); animation-duration: 80s; animation-delay: -60s"><strong>Кундалини</strong><span>30 дней</span></a></div>
</div>
</div>
<div class="bento">

<a href="EcoAbundance.dc.html" class="card cc s7" style="--c: #F7941D; background-color: #F7941D; color: #2A1626">
<div class="cbody">
<span class="ctl">Жіноча магія достатку</span>
<span class="cds">21 день практик в Telegram-боте. Новый уровень мышления и жизнь в достатке.</span>
<span class="crow"><span class="cpr">377 ₴</span></span>
</div>
<div class="cph"><img class="zself" src="{IMG["selfc"]}" alt="" style="object-position: 50% 40%"><span class="glchip"><i style="background: #F7941D"></i>Експрес-курс · 21 день</span></div>
</a>

<a href="EcoExpress.dc.html" class="card cc s5 col" style="--c: #D62F73; background-color: #D62F73; color: #FFFFFF">
<div class="cph"><img src="{IMG["dream"]}" alt="" style="object-position: 50% 42%"><span class="glchip"><i style="background: #FFFFFF"></i>Експрес-курс</span><span class="glbadge">550 ₴</span></div>
<div class="cbody">
<span class="ctl">Таємниця щасливої жінки</span>
<span class="cds" style="color: rgba(255,255,255,.85)">О женской силе и кармических задачах.</span>
<span class="crow"><span></span></span>
</div>
</a>

<a href="EcoGift.dc.html" class="card cc s5 col" style="--c: #6A3FD0; background-color: #6A3FD0; color: #FFFFFF">
<div class="cph"><img src="{IMG["nam"]}" alt="" style="object-position: 50% 22%"><span class="glchip"><i style="background: #F2B92A"></i>Флагманський курс</span></div>
<div class="cbody">
<span class="ctl">Розкриття дару</span>
<span class="cds" style="color: #E7DEFF">Маятник, глубинные убеждения, тета-состояние. 13 эфиров, 5 500 ₴ и книга в подарок.</span>
<span class="crow"><span style="font-weight: 600; font-size: 15px">5 500 ₴ <s style="opacity:.6;font-weight:500">20 000 ₴</s></span></span>
</div>
</a>

<a href="#kundalini" class="card cc s7" style="--c: #F2B92A; background-color: #F2B92A; color: #2A1626">
<div class="cph"><img src="{IMG["self"]}" alt="" style="object-position: 50% 30%"><span class="glchip"><i style="background: #2A1626"></i>Подписка · 30 дней</span></div>
<div class="cbody">
<span class="ctl">Пространство Кундалини</span>
<span class="cpk"><span>30 дней<b>2 799 ₴</b></span></span>
<span class="crow"><span style="font-weight: 600; font-size: 15px">Практики кундалини-йоги в Telegram</span></span>
</div>
</a>
</div>
</section>

<section id="mini" class="w" style="padding-top: 96px; padding-bottom: 16px; display: flex; flex-direction: column; gap: 28px">
<div style="display: flex; flex-direction: column; gap: 12px; max-width: 34em"><h2 {H2}>Мини-курсы для лёгкого старта</h2><p style="margin: 0; color: #5A4756">Короткие практики в записи, чтобы познакомиться с подходом Татьяны.</p></div>
<div class="minis">
<article class="mini" style="background: #FCE3EE">
<span class="mtag">10 медитаций и практик</span>
<h3>Сборник авторских тета-медитаций</h3>
<p>Медитации на расширение финансовой ёмкости, раскрытие женской энергии и активацию любви.</p>
<p class="msub">Практики на обновление привычных мыслей и реакций, очищение кармы и освобождение от страхов и ограничений. Отдельная медитация посвящена духовному очищению от негатива, проклятий и влияния заблудших душ. Также в наборе тибетская медитация Тонглен на сострадание и утренняя медитация «Кофе» для бодрости и ясности.</p>
<div class="mbuy"><a href="checkout.html?p=kvant" style="background: #D62F73; color: #FFFFFF">Купить сборник</a><span><b>7 $</b> <s>70 $</s></span></div>
</article>
<article class="mini" style="background: #2A1626; color: #FFFFFF">
<span class="mtag" style="background: rgba(255,255,255,.12); color: #FFFFFF">Практикум в записи · 3 дня</span>
<h3>Женщина новой эпохи</h3>
<p style="color: #E9DDE6">В центре практикума манифестация желаний. Через родовые практики, работу с чакральной системой и лунными ритмами вы учитесь слышать своё тело и замечать, какие семейные установки влияют на ваши отношения с деньгами.</p>
<p class="msub" style="color: #CDBBC8">Когда тело расслаблено, а желания ясны, легче почувствовать свой внутренний магнетизм, увидеть возможности и действовать. Особенно подойдёт тем, кто хочет расширить финансовую ёмкость и осознанно подойти к большой цели: покупке недвижимости, крупной покупке для себя или инвестициям.</p>
<div class="mbuy"><a href="checkout.html?p=epoha" style="background: #F2B92A; color: #2A1626">Купить практикум</a><span><b>430 ₴</b></span></div>
</article>
</div>
</section>

<section id="quiz" style="background: #F3EEFC; padding-top: 96px; padding-bottom: 96px">
<div class="w quiz">
<div style="display: flex; flex-direction: column; gap: 18px">
<h2 {H2}>Яка гілка ваша?</h2>
<p style="margin: 0; color: #5A4756">Оберіть, що зараз найважливіше, — і я підкажу, з якого курсу почати.</p>
<a href="test.html" style="font-weight: 700; color: #6A3FD0">Пройти повний тест і отримати медитацію в подарунок</a>
<div style="display: flex; flex-direction: column; gap: 10px; padding-top: 8px">
<sc-for list="{{{{answers}}}}" as="a" hint-placeholder-count="4">
<button type="button" onClick="{{{{a.pick}}}}" aria-pressed="{{{{a.pressed}}}}" style="text-align: left; font: inherit; font-weight: 600; cursor: pointer; border-radius: 18px; padding: 16px 20px; min-height: 56px; border: 1.5px solid {{{{a.border}}}}; background: {{{{a.bg}}}}; color: {{{{a.fg}}}}; transition: background .2s ease">{{{{a.label}}}}</button>
</sc-for>
</div>
</div>
<div class="qres" style="position: relative; min-height: 360px">
<sc-if value="{{{{noPick}}}}" hint-placeholder-val="{{{{ true }}}}">
<div class="qwait" style="height: 100%; min-height: 360px; border: 2px dashed rgba(106,63,208,0.35); border-radius: 32px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 12px; text-align: center; padding: 32px; color: #5A4756">
<span class="bob">{fairy(110)}</span>
<span>Фея чекає на вашу відповідь</span>
</div>
</sc-if>
<sc-if value="{{{{picked}}}}" hint-placeholder-val="{{{{ false }}}}">
<div class="rise" style="border-radius: 32px; padding: 40px; min-height: 360px; box-sizing: border-box; display: flex; flex-direction: column; gap: 16px; background: {{{{res.bg}}}}; color: {{{{res.fg}}}}; position: relative; overflow: hidden">
<span class="bob" style="position: absolute; right: 18px; top: 10px">{fairy(96)}</span>
<span style="font-weight: 600">Вам підійде</span>
<span style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: clamp(28px, 3vw, 40px); line-height: 1.08; letter-spacing: -0.02em; max-width: 12em">{{{{res.title}}}}</span>
<span style="font-size: 17px; max-width: 26em">{{{{res.text}}}}</span>
<a href="{{{{res.href}}}}" style="margin-top: auto; align-self: flex-start; background: {{{{res.fg}}}}; color: {{{{res.bg}}}}; text-decoration: none; border-radius: 999px; padding: 16px 26px; font-weight: 700; min-height: 54px; box-sizing: border-box; display: inline-flex; align-items: center">Відкрити курс</a>
</div>
</sc-if>
</div>
</div>
</section>

<section id="platform" class="w plat" style="padding-top: 104px; padding-bottom: 104px">
<div style="display: flex; flex-direction: column; gap: 20px">
<h2 {H2}>Навчайтеся просто тут</h2>
<p style="margin: 0; color: #5A4756">Створіть акаунт — і всі придбані курси з’являться в особистому кабінеті. Уроки, медитації та прогрес в одному місці, з телефона й комп’ютера.</p>
<ul style="margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 10px">
<li style="display: flex; gap: 12px; align-items: center">{star(16, "#D62F73")}Продовжуйте з того уроку, де зупинилися</li>
<li style="display: flex; gap: 12px; align-items: center">{star(16, "#6A3FD0")}Бачите прогрес з кожного курсу</li>
<li style="display: flex; gap: 12px; align-items: center">{star(16, "#F7941D")}Нові гілки відкриваються в один клік</li>
</ul>
<div style="display: flex; flex-wrap: wrap; gap: 16px; align-items: center; padding-top: 8px">
<a href="Register.dc.html" style="background: #2A1626; color: #FFFFFF; text-decoration: none; border-radius: 999px; padding: 18px 30px; font-weight: 700; min-height: 56px; box-sizing: border-box; display: inline-flex; align-items: center">Створити акаунт</a>

</div>
</div>
<a href="Cabinet.dc.html" aria-label="Приклад особистого кабінету" style="display: block; text-decoration: none; background: #FFFFFF; border-radius: 32px; padding: 28px; box-shadow: 0 30px 60px rgba(42,22,38,0.12); rotate: -1.5deg">
<div style="display: flex; justify-content: space-between; align-items: center; padding-bottom: 18px"><span style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 20px">Мої курси</span><span style="width: 40px; height: 40px; border-radius: 50%; background: #F6D3E3; display: flex; align-items: center; justify-content: center; font-weight: 700; color: #B8235F">А</span></div>
<div style="display: flex; flex-direction: column; gap: 14px">
<div style="background: #FFF1E2; border-radius: 20px; padding: 18px"><div style="display: flex; justify-content: space-between; font-weight: 600"><span>Жіноча магія достатку</span><span>День 8 з 21</span></div><div style="height: 8px; border-radius: 8px; background: rgba(42,22,38,0.1); margin-top: 10px"><div style="width: 38%; height: 100%; border-radius: 8px; background: #F7941D"></div></div></div>
<div style="background: #FDE7F0; border-radius: 20px; padding: 18px"><div style="display: flex; justify-content: space-between; font-weight: 600"><span>Таємниця щасливої жінки</span><span>Урок 3 з 5</span></div><div style="height: 8px; border-radius: 8px; background: rgba(42,22,38,0.1); margin-top: 10px"><div style="width: 60%; height: 100%; border-radius: 8px; background: #D62F73"></div></div></div>
<div style="background: #F3EEFC; border-radius: 20px; padding: 18px; display: flex; justify-content: space-between; align-items: center; font-weight: 600"><span>Розкриття дару</span><span style="color: #6A3FD0">Відкрити у VIP</span></div>
</div>
<p style="margin: 14px 0 0; font-size: 13px; color: #6E5A69">Приклад кабінету, дані умовні</p>
</a>
</section>

<section id="sessions" class="w" style="padding-top: 104px; padding-bottom: 104px; display: flex; flex-direction: column; gap: 32px">
<div style="display: flex; flex-direction: column; gap: 12px"><h2 {H2}>Личная работа с Татьяной</h2><p style="margin: 0; color: #5A4756; max-width: 34em">Индивидуально онлайн, в Zoom или Telegram. Выберите формат и удобное время.</p></div>
<div class="sess"><a href="zapys.html?s=razbor" class="sesc" style="text-decoration: none; background: #FCE3EE; color: #2A1626; border-radius: 26px; padding: 26px; display: flex; flex-direction: column; gap: 10px; min-height: 220px; box-sizing: border-box; border: 1px solid rgba(42,22,38,.08)">
<span style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 20px">Тета-разбор</span>
<span style="font-family: Unbounded, sans-serif; font-size: 34px; font-weight: 500">5 000 ₴</span>
<p style="margin: 0; font-size: 15px; opacity: .85">Находим убеждения, которые мешают, и меняем их на новые. Работа с вашим запросом.</p>
</a><a href="zapys.html?s=matrix" class="sesc" style="text-decoration: none; background: #EDE5FB; color: #2A1626; border-radius: 26px; padding: 26px; display: flex; flex-direction: column; gap: 10px; min-height: 220px; box-sizing: border-box; border: 1px solid rgba(42,22,38,.08)">
<span style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 20px">Разбор матрицы судьбы</span>
<span style="font-family: Unbounded, sans-serif; font-size: 34px; font-weight: 500">3 500 ₴</span>
<p style="margin: 0; font-size: 15px; opacity: .85">Таланты, предназначение и повторяющиеся сценарии по дате рождения.</p>
</a><a href="zapys.html?s=neuro" class="sesc" style="text-decoration: none; background: #6A3FD0; color: #FFFFFF; border-radius: 26px; padding: 26px; display: flex; flex-direction: column; gap: 10px; min-height: 220px; box-sizing: border-box; border: 1px solid rgba(42,22,38,.08)">
<span style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 20px">Нейрографика под запрос</span>
<span style="font-family: Unbounded, sans-serif; font-size: 34px; font-weight: 500">2 000 ₴</span>
<p style="margin: 0; font-size: 15px; opacity: .85">Рисуем ваш запрос и мягко перестраиваем его в нужную сторону.</p>
</a></div>
<a href="zapys.html" style="align-self: flex-start; background: #2A1626; color: #FFFFFF; text-decoration: none; border-radius: 999px; padding: 16px 28px; font-weight: 700; min-height: 54px; box-sizing: border-box; display: inline-flex; align-items: center">Записаться</a>
</section>

<section id="kundalini" style="background: #2A1626; color: #FFFFFF">
<div class="w kund" style="padding-top: 88px; padding-bottom: 88px">
<div style="display: flex; flex-direction: column; gap: 18px">
<span style="display: inline-flex; align-self: flex-start; align-items: center; gap: 10px; background: rgba(255,255,255,.1); border-radius: 999px; padding: 8px 16px; font-size: 15px; font-weight: 600"><span aria-hidden="true" style="width: 10px; height: 10px; border-radius: 50%; background: #F2B92A"></span>Подписка в Telegram</span>
<h2 {H2}>Пространство Кундалини</h2>
<p style="margin: 0; font-size: 18px; line-height: 1.6; color: #E9DDE6; max-width: 30em">Пространство для женщин, где через кундалини-йогу вы возвращаете себе энергию, опору и внутреннюю гармонию. Практики, которые меняют состояние и жизнь.</p>
<p style="margin: 0; color: #CDBBC8">30 дней полного доступа к каналу с практиками и материалами. Оплата картой, Apple Pay или Google Pay.</p>
<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 14px 22px; padding-top: 6px"><a href="https://t.me/TatyanaTosenkoobot" target="_blank" rel="noopener" style="background: #F2B92A; color: #2A1626; text-decoration: none; border-radius: 999px; padding: 18px 30px; font-weight: 700; min-height: 56px; box-sizing: border-box; display: inline-flex; align-items: center">Оформить подписку</a><span style="display: inline-flex; align-items: baseline; gap: 10px"><b style="font-family: Unbounded, sans-serif; font-weight: 500; font-size: 28px">2 799 ₴</b><s style="color: #A897A4">3 999 ₴</s><span style="color: #CDBBC8">за 30 дней</span></span></div>
</div>
<div aria-hidden="true" class="kring"><span></span><span></span><span></span><b>30<small>дней практик</small></b></div>
</div>
</section>

<section id="about" style="background: #FFFFFF">
<div class="w about" style="padding-top: 104px; padding-bottom: 104px">
<div style="position: relative; max-width: 460px; width: 100%; justify-self: center">
<span aria-hidden="true" class="bob" style="position: absolute; left: -30px; bottom: -30px; width: 150px; height: 150px; border-radius: 50%; background: #F7941D"></span>
<img src="{IMG["nam"]}" alt="Тетяна Тосенко медитує" style="position: relative; display: block; width: 100%; aspect-ratio: 4 / 5; object-fit: cover; object-position: 50% 30%; border-radius: 999px 999px 32px 32px">
<span class="bob" style="position: absolute; right: -10px; top: 40px; animation-duration: 3s">{fairy(96)}</span>
</div>
<div style="display: flex; flex-direction: column; gap: 20px">
<h2 {H2}>Обо мне</h2>
<p style="margin: 0; font-size: 18px; color: #2A1626">Меня зовут Татьяна Тосенко. Я учитель кундалини-йоги и мастер энергопрактик по методу тета-хилинг. Уже около 20 лет я занимаюсь духовными практиками.</p>
<p style="margin: 0; color: #5A4756">Своё дело я называю целительством души. Я помогаю людям разбираться в кармических сценариях и глубинных убеждениях. Вместе мы исследуем, почему одни и те же ситуации повторяются и что можно изменить.</p>
<p class="mh" style="margin: 0; color: #5A4756">В своей работе я соединяю индивидуальные тета-сессии, кундалини-йогу и медитацию.</p>
<div style="display: flex; align-items: center; gap: 14px; background: #F3EEFC; border-radius: 20px; padding: 16px 18px">{star(22, "#6A3FD0")}<span style="font-size: 15px"><strong>Сертифікована практикиня ThetaHealing®</strong><br><span style="color: #5A4756">ThetaHealing® Institute of Knowledge, курс «You and the Creator»</span></span></div>
<div style="display: flex; flex-wrap: wrap; gap: 16px; align-items: center"><a href="pro-mene.html" style="font-weight: 600; padding: 12px 0">Більше про мене</a><a href="tel:+380992798041" style="font-weight: 600; padding: 12px 0">+380 99 279 80 41</a></div>
</div>
</div>
</section>

<section id="reviews" class="w" style="padding-top: 104px; padding-bottom: 104px; display: flex; flex-direction: column; gap: 32px">
<div style="display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 16px"><h2 {H2}>Що кажуть учениці</h2><a href="vidguky.html" style="font-weight: 600; padding: 12px 0">Усі відгуки</a></div>
<div class="revs"><figure class="rcard" style="margin: 0; background: #FFFFFF; border-radius: 24px; padding: 26px; display: flex; flex-direction: column; gap: 16px; box-shadow: 0 24px 50px -30px rgba(42,22,38,.3)">
<span aria-hidden="true" style="font-family: Unbounded, sans-serif; font-size: 44px; line-height: .6; color: #D62F73">“</span>
<blockquote style="margin: 0; color: #3E2A3A; font-size: 16px; line-height: 1.6">Дякую, Танюшо, за крутий інтенсив. Ти розкрила багато таємниць, як бути щасливою і королевою. Мені прийшло багато інсайтів: у багатьох випадках з чоловіком я поводилася неправильно. Щоб чоловік цінував, ти повинна бути для нього не мамою. Медитація твоя масштабувала мої бажання. Це було на найвищому рівні. Дякую, що ти в мене є!</blockquote>
<figcaption style="display: flex; align-items: center; gap: 12px; margin-top: auto"><span aria-hidden="true" style="width: 40px; height: 40px; border-radius: 50%; background: #D62F73; color: #FFFFFF; display: flex; align-items: center; justify-content: center; font-weight: 700">А</span><span style="display: flex; flex-direction: column"><strong>Анна</strong><span style="font-size: 14px; color: #6E5A69">Лондон, 29 років</span></span></figcaption>
</figure><figure class="rcard" style="margin: 0; background: #FFFFFF; border-radius: 24px; padding: 26px; display: flex; flex-direction: column; gap: 16px; box-shadow: 0 24px 50px -30px rgba(42,22,38,.3)">
<span aria-hidden="true" style="font-family: Unbounded, sans-serif; font-size: 44px; line-height: .6; color: #6A3FD0">“</span>
<blockquote style="margin: 0; color: #3E2A3A; font-size: 16px; line-height: 1.6">Дякую, Танюшо! За допомогою твоїх медитацій мені вдається здійснити стрибок усередину себе. У співпраці з тобою ціную природність, сміливість, глибину, щирість і творчий підхід. Ти вмієш відчути переживання кожного й дати підтримку. Дякую тобі за цей чудовий вечір, який ми провели в жіночому колі!</blockquote>
<figcaption style="display: flex; align-items: center; gap: 12px; margin-top: auto"><span aria-hidden="true" style="width: 40px; height: 40px; border-radius: 50%; background: #6A3FD0; color: #FFFFFF; display: flex; align-items: center; justify-content: center; font-weight: 700">А</span><span style="display: flex; flex-direction: column"><strong>Анастасія</strong><span style="font-size: 14px; color: #6E5A69">Франкфурт, 26 років</span></span></figcaption>
</figure><figure class="rcard" style="margin: 0; background: #FFFFFF; border-radius: 24px; padding: 26px; display: flex; flex-direction: column; gap: 16px; box-shadow: 0 24px 50px -30px rgba(42,22,38,.3)">
<span aria-hidden="true" style="font-family: Unbounded, sans-serif; font-size: 44px; line-height: .6; color: #F7941D">“</span>
<blockquote style="margin: 0; color: #3E2A3A; font-size: 16px; line-height: 1.6">Танюшо! Ти знаєш, мені вже достатньо кількох хвилин, і я змінюю свій стан, свої емоції, ставлення, а відповідно — і все інше навколо мене. Настільки круто практикувати ТЕТА, що я часто думаю, чому не зустріла тебе раніше! Хочу знову до тебе на сесію, бо щоразу після неї в мене стрибок у всіх сферах, наче в тебе ключі від нового рівня життя!</blockquote>
<figcaption style="display: flex; align-items: center; gap: 12px; margin-top: auto"><span aria-hidden="true" style="width: 40px; height: 40px; border-radius: 50%; background: #F7941D; color: #FFFFFF; display: flex; align-items: center; justify-content: center; font-weight: 700">С</span><span style="display: flex; flex-direction: column"><strong>Софія</strong><span style="font-size: 14px; color: #6E5A69">Київ, 34 роки</span></span></figcaption>
</figure></div>
</section>

<footer style="border-top: 1px solid rgba(42,22,38,0.1)">
<div class="w" style="padding-top: 32px; padding-bottom: 40px; display: flex; flex-wrap: wrap; justify-content: space-between; gap: 16px; font-size: 14px; color: #6E5A69">
<span>[ФОП, реквізити]. Телефон: <a href="tel:+380992798041" style="color: #6E5A69">+380 99 279 80 41</a>, пн–нд 9:00–21:00</span>
<nav style="display: flex; flex-wrap: wrap; gap: 20px"><a href="#" style="color: #6E5A69">Оферта</a><a href="#" style="color: #6E5A69">Повернення</a><a href="#" style="color: #6E5A69">Конфіденційність</a><a href="https://t.me/Tatyanatosenko" style="color: #6E5A69">Допомога в Telegram</a></nav>
<span style="flex-basis: 100%">Матеріали не є медичною допомогою. Конкретні результати не гарантуються.</span>
</div>
</footer>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":4200}}}}'>
class Component extends DCLogic {{
constructor(props) {{
super(props);
this.state = {{ picked: null }};
}}
renderVals() {{
const opts = [
{{ id: 'a', label: 'Спробувати без великих вкладень', title: 'Жіноча магія достатку', text: '21 день практик в Telegram-боте. 377 ₴, доступ сразу.', href: 'EcoAbundance.dc.html', bg: '#F7941D', fg: '#2A1626' }},
{{ id: 'b', label: 'Повернути собі енергію та радість', title: 'Таємниця щасливої жінки', text: 'Експрес-курс про жіночу силу та кармічні задачі. 550 ₴.', href: 'EcoExpress.dc.html', bg: '#D62F73', fg: '#FFFFFF' }},
{{ id: 'c', label: 'Зрозуміти своє призначення', title: 'Розкриття дару', text: '13 эфиров с практиками духовного целительства. 5 500 ₴, книга в подарок.', href: 'EcoGift.dc.html', bg: '#6A3FD0', fg: '#FFFFFF' }},
{{ id: 'd', label: 'Вернуть энергию через тело', title: 'Пространство Кундалини', text: 'Практики кундалини-йоги в Telegram. 30 дней за 2 799 ₴.', href: '#kundalini', bg: '#F2B92A', fg: '#2A1626' }}
];
const picked = this.state.picked;
const res = opts.find((o) => o.id === picked) || opts[0];
return {{
answers: opts.map((o) => ({{
label: o.label,
pressed: o.id === picked ? 'true' : 'false',
bg: o.id === picked ? o.bg : '#FFFFFF',
fg: o.id === picked ? o.fg : '#2A1626',
border: o.id === picked ? o.bg : 'rgba(42,22,38,0.15)',
pick: () => this.setState({{ picked: o.id }})
}})),
picked: !!picked,
noPick: !picked,
res: res
}};
}}
}}
</script>
</body>
</html>
'''
open(BASE + "project/EcoHub.dc.html", "w").write(html)
print(len(html))
