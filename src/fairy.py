def fairy(size=90, cls=""):
    return f'''<svg class="{cls}" viewBox="0 0 120 120" width="{size}" height="{size}" aria-hidden="true" style="overflow: visible">
<defs>
<radialGradient id="fyg" cx="50%" cy="45%" r="50%"><stop offset="0" stop-color="#FFE7B0" stop-opacity=".7"></stop><stop offset=".55" stop-color="#FAD3E6" stop-opacity=".28"></stop><stop offset="1" stop-color="#FAD3E6" stop-opacity="0"></stop></radialGradient>
<linearGradient id="fyw" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF" stop-opacity=".95"></stop><stop offset=".5" stop-color="#E3D8FF" stop-opacity=".75"></stop><stop offset="1" stop-color="#FFC9E0" stop-opacity=".55"></stop></linearGradient>
<linearGradient id="fyb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A1626"></stop><stop offset="1" stop-color="#4B2259"></stop></linearGradient>
<linearGradient id="fyd" x1=".7" y1="0" x2=".2" y2="1"><stop offset="0" stop-color="#6A3FD0"></stop><stop offset=".55" stop-color="#D62F73" stop-opacity=".85"></stop><stop offset="1" stop-color="#F7941D" stop-opacity=".15"></stop></linearGradient>
</defs>
<circle cx="60" cy="56" r="48" fill="url(#fyg)"></circle>
<g class="wing" opacity=".8">
<path d="M58 46 C58 26, 70 10, 80 14 C88 18, 78 36, 60 47 Z" fill="url(#fyw)" stroke="#E7C27A" stroke-width=".5"></path>
<path d="M59 51 C70 50, 84 54, 84 62 C83 68, 70 62, 60 53 Z" fill="url(#fyw)" stroke="#E7C27A" stroke-width=".5"></path>
</g>
<g class="wing">
<path d="M55 47 C42 20, 16 12, 11 27 C7 41, 32 50, 55 50 Z" fill="url(#fyw)" stroke="#E7C27A" stroke-width=".6"></path>
<path d="M54 48 C42 38, 28 30, 17 27 M50 49 C38 46, 26 42, 14 39" fill="none" stroke="#C9B3FF" stroke-width=".5"></path>
<path d="M55 53 C38 56, 22 70, 27 80 C32 88, 47 72, 56 55 Z" fill="url(#fyw)" stroke="#E7C27A" stroke-width=".6"></path>
<path d="M54 55 C44 62, 36 70, 30 78" fill="none" stroke="#F4A6C8" stroke-width=".5"></path>
</g>
<path d="M57 55 L64 55 C71 66, 78 80, 76 93 C66 98, 52 101, 36 106 C44 93, 51 72, 57 55 Z" fill="url(#fyd)"></path>
<path d="M60 57 C64 70, 66 84, 62 98" fill="none" stroke="#FFFFFF" stroke-opacity=".35" stroke-width=".8"></path>
<path d="M66 62 C71 74, 73 84, 72 92" fill="none" stroke="#FFFFFF" stroke-opacity=".25" stroke-width=".7"></path>
<path d="M58.5 37 L64.5 37 C66.5 44, 66.5 50, 64 56 L57 56 C55.5 50, 56 43, 58.5 37 Z" fill="url(#fyb)"></path>
<path d="M64 41 C70 37, 76 31, 83 25" fill="none" stroke="#2A1626" stroke-width="2.3" stroke-linecap="round"></path>
<path d="M58 42 C54 47, 50 52, 46 57" fill="none" stroke="#2A1626" stroke-width="2.1" stroke-linecap="round"></path>
<path d="M61 22 C55 22, 54.5 27, 55 31 C54 38, 50 47, 43 58 C51 54, 56 46, 59 40 L62 37 Z" fill="#2A1626"></path>
<ellipse cx="62.5" cy="29.5" rx="6" ry="7.2" fill="url(#fyb)"></ellipse>
<path d="M68 29 L70.3 30.6 L68.3 31.4" fill="#2A1626"></path>
<circle cx="58.5" cy="23.5" r="1.4" fill="#F2B92A"></circle>
<line x1="83" y1="25" x2="91" y2="15" stroke="#E0B04A" stroke-width="1.3" stroke-linecap="round"></line>
<circle cx="92.5" cy="13" r="8" fill="#F2B92A" fill-opacity=".22"></circle>
<path class="tw" d="M92.5 5 L94.3 11.2 L100.5 13 L94.3 14.8 L92.5 21 L90.7 14.8 L84.5 13 L90.7 11.2 Z" fill="#F2B92A"></path>
<circle class="tw" cx="101" cy="24" r="1.3" fill="#F2B92A" style="animation-delay:-.4s"></circle>
<circle class="tw" cx="96" cy="32" r="1" fill="#F49AC1" style="animation-delay:-.8s"></circle>
<circle class="tw" cx="104" cy="5" r="1.1" fill="#B9A2FF" style="animation-delay:-1.1s"></circle>
<circle class="tw" cx="30" cy="104" r="1.4" fill="#F2B92A" style="animation-delay:-.3s"></circle>
<circle class="tw" cx="24" cy="98" r="1" fill="#F49AC1" style="animation-delay:-.9s"></circle>
<circle class="tw" cx="20" cy="108" r=".9" fill="#B9A2FF" style="animation-delay:-1.3s"></circle>
</svg>'''

STAR = '<svg viewBox="0 0 20 20" width="{s}" height="{s}" aria-hidden="true"><path d="M10 0 L12.2 7.8 L20 10 L12.2 12.2 L10 20 L7.8 12.2 L0 10 L7.8 7.8 Z" fill="{c}"></path></svg>'

def star(s=14, c="#F2B92A"):
    return STAR.format(s=s, c=c)

ANIM_CSS = """.fcheck li{background:#FFFFFF;border-radius:20px;padding:18px 20px 18px 52px;position:relative;font-weight:600;line-height:1.45}.fcheck li::before{content:'';position:absolute;left:20px;top:20px;width:20px;height:20px;border-radius:50%;background:#F7941D}.fq{background:#FFFFFF;border-radius:20px;padding:0 22px}.fq summary{cursor:pointer;list-style:none;padding:20px 0;font-weight:700;font-size:17px;display:flex;justify-content:space-between;gap:16px}.fq summary::-webkit-details-marker{display:none}.fq summary::after{content:'+';font-size:22px;line-height:1;color:#B35A00}.fq[open] summary::after{content:'−'}.fq p{margin:0 0 20px;color:#5A4756;line-height:1.55}
@keyframes flap{0%,100%{transform:scaleX(1)}50%{transform:scaleX(.86)}}
@keyframes bob{0%,100%{translate:0 0}50%{translate:0 -10px}}
@keyframes tw{0%,100%{opacity:.25;scale:.6}50%{opacity:1;scale:1}}
@keyframes rise{from{opacity:0;translate:0 26px}to{opacity:1;translate:0 0}}
@keyframes spin{to{rotate:360deg}}
.wing{transform-box:view-box;transform-origin:57px 50px;animation:flap 2.6s ease-in-out infinite}
.tw{transform-box:fill-box;transform-origin:center;animation:tw 1.6s ease-in-out infinite}
.bob{animation:bob 4s ease-in-out infinite}.spin{animation:spin 16s linear infinite}
.rise{animation:rise .9s cubic-bezier(.2,.7,.2,1) both}.d1{animation-delay:.12s}.d2{animation-delay:.24s}.d3{animation-delay:.36s}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}"""
