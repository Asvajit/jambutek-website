#!/usr/bin/env python3
"""Builds index.html from the 1440x900 design. All coordinates are design px, per section."""
import json

AN = 0.9236   # Anton: baseline sits this far below the line top at line-height 1
MC = 0.7385   # Merchant Copy, same
def anton_top(base, fs): return round(base - AN * fs, 2)
def mc_top(base, fs): return round(base - MC * fs, 2)
def ar_top(base, fs, lh): return round(base - ((lh - 1.117 * fs) / 2 + 0.905 * fs), 2)   # Helvetica/Arial
def ka_top(base, fs, lh): return round(base - ((lh - 1.172 * fs) / 2 + 0.918 * fs), 2)   # Karla

def a(x, y, w=None, fs=None, extra=''):
    s = f'--x:{x};--y:{y};'
    if w is not None: s += f'--w:{w};'
    if fs is not None: s += f'--fs:{fs};'
    return f'style="{s}{extra}"'

GIANT = 367.0
# slot machine: stage px -> design px (from the art alignment)
F = 0.51648; SX, SY = 808.52, 98.26; PADS = 90
slot = dict(x=round(SX - PADS * F, 2), y=round(SY - PADS * F, 2), w=round((1085 + 2 * PADS) * F, 2), h=round((1357 + 2 * PADS) * F, 2))

titles = ['Restless EP', "Freak Em' Up", 'Kimono EP', 'Hidden Worlds EP', 'El Deshielo EP', 'Do You Copy EP',
          'Undivided EP', 'Break By Break EP', 'Gunda EP', 'Vigilant EP', 'Hide & Seek EP', 'Uii EP', 'Therapy EP',
          'Constellation', 'Entomologia EP', 'Flute Soup EP', "Nothin' But Misery EP", 'Paprika + Bits EP',
          'Puppy Desserts EP', 'Kolabeets EP', 'Unit EP', 'Gloomy EP', 'Ophelia EP', 'Noodle Diaries EP', 'Crane EP',
          'Ghost Robot Machine', 'UFO Coming EP', 'Page 46 EP', 'Vacuum EP']
blue = [f'c{i:02d}' for i in range(1, 10)] + ['r1']
red = [f'c{i:02d}' for i in range(10, 19)]
teal = [f'c{i:02d}' for i in range(19, 28)] + ['r2']
pool = []
for i in range(10):
    for g in (red, blue, teal):
        if i < len(g): pool.append(g[i])
pool = [c for c in pool if c != 'c16']
rels = []
for i, t in enumerate(titles):
    cat = f'JBTK0{41 - i}'
    img = 'c16' if cat == 'JBTK035' else pool.pop(0)
    r = dict(k='ep', cat=cat, t=t, img=img + '.jpg')
    if cat == 'JBTK035': r.update(a='Pawas', y='2018')
    rels.append(r)
rels += [dict(k='va', cat='VA', t='VA compilation', img='va1.jpg'), dict(k='va', cat='VA', t='VA compilation', img='va2.jpg')]
rels += [dict(k='wax', cat='JMBWX002', t='JambuWax 002', a='Prodot, Mehlor, Mbius', y='2021', img='wax2a.webp', disc=1),
         dict(k='wax', cat='JMBWX001', t='JambuWax 001', a='AWSI, Prodot, Asvajit', y='2019', img='wax1a.webp', disc=1)]
rels += [dict(k='mix', cat='Jambucast 54', t='Jambucast 54', a='Skiba', img='jc54.jpg'),
         dict(k='mix', cat='Jambucast 52', t='Jambucast 52', a='Nigel Perera', img='jc52.jpg')]
for n, who in [('010', 'Cue-Matic'), ('009', 'Asvajit'), ('008', 'Nigel Perera'), ('007', 'Fly District'), ('006', 'Tief'), ('005', 'Asvajit')]:
    rels.append(dict(k='mix', cat='Jambucast ' + n, t='Jambucast ' + n, a=who, num=n))

roster = """ABRANTES|Brazil;AFTAHRS|UK;AGUS GARCIA|Argentina;AGUSTIN BARBEI|Argentina;A-JAY|Sri Lanka;ALEXXO|Sri Lanka;APOTEOZ|UK;ARIS|Italy;ASVAJIT|Sri Lanka;AUDIO UNITS|India;AWSI|Argentina;SEBASTIAN ALBRECHT|Germany;BARBARA ALVAREZ|Mexico;BEN THOMPSON|Unconfirmed;BLIND MINDED|UK;BLURRY SLUR|India;BRUNO BERNADES|Brazil;CHRAM|Spain;CUE MATIC|Sri Lanka;CURIO|Sri Lanka;DENSO|Venezuela;DINELKA|Sri Lanka;DJ BRAVER|Argentina;DJ SHIYAM|Sri Lanka;FLIPPY|Sri Lanka;FLY DISTRICT|Colombia;FUNKYTINO|UK;GEVE|Sri Lanka;GUS BONANI|Argentina;HAMZA|India;HANGORA|France;HOSTOX|Romania;JAMER|Argentina;JAMES REID|UK;JAP|Canada;JO.AN JULIAN|Dominican Rep;JOSEPH V|Italy;JOTA|Argentina;KEN AOKI|Japan;KENDERS|USA;KEVIN ARGA|Argentina;KNATE KOTI|South Africa;LOW VOLUME|Germany;LUDOWICK|Barcelona;MADNESS BA|Portugal;MAX SIVKOV|Russia;MBIUS|Germany;MEHLOR|UK;MENIMAL|Maldives;TOM MEYER / MYR|UK;NIC DAVID|UK;NIGEL PERERA|Sri Lanka;NIKIZI|France;NIU|Mexico;OVERSHIFT|USA;PATRICK ZIGON|Germany;PAWAS|Germany;PHEEK|Canada;PRODOT|Argentina;RAMACOD|Portugal;RUPERT ELLIS|UK;S II P|Estonia;SOLEMN|Argentina;SWEETIE|Sri Lanka;TEX TURE|Portugal;VAN LUUP|Sri Lanka;WOOKA|France;ZAMBIANCKI|Italy"""
roster = [r.split('|') for r in roster.split(';')]
col1, col2 = roster[:34], roster[34:]
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;')
def rows(col): return ''.join(f'<li><b>{esc(n)}</b> ({esc(c)})</li>' for n, c in col)

ICONS = [('instagram', 'Instagram'), ('facebook', 'Facebook'), ('discord', 'Discord'), ('bandcamp', 'Bandcamp'), ('beatport', 'Beatport'), ('soundcloud', 'SoundCloud')]
chev = lambda d: f'<svg class="chev" viewBox="0 0 40 24" aria-hidden="true"><path d="{d}" fill="none" stroke="currentColor" stroke-width="4.5" stroke-linecap="square"/></svg>'
up, down = chev('M4 21 L20 5 L36 21'), chev('M4 3 L20 19 L36 3')
right = '<svg class="chev r" viewBox="0 0 24 40" aria-hidden="true"><path d="M4 4 L20 20 L4 36" fill="none" stroke="currentColor" stroke-width="4.5" stroke-linecap="square"/></svg>'

html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Jambutek Recordings</title>
<meta name="claude:search" content="Website for Jambutek Recordings, Sri Lanka's longest running electronic music label. Full-screen lime and charcoal sections with animated hand-drawn characters, a vertical cover-flow back catalogue, the artist roster, partners and a playable slot machine. A bold illustrated record label site.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Karla:wght@400&family=Archivo:wdth,wght@125,800&display=swap" rel="stylesheet">
<style>
@font-face{{font-family:'Merchant Copy';src:url(fonts/MerchantCopy.ttf) format('truetype');font-display:swap}}
@font-face{{font-family:'Anton';src:url(fonts/Anton.ttf) format('truetype');font-display:swap}}
:root{{--lime:#a2ff00;--ink:#272324;--pink:#ec166c;--u:calc(100vw / 600);color-scheme:normal}}
*{{box-sizing:border-box;min-width:0}}
html{{scroll-behavior:smooth}}
body{{margin:0;background:var(--ink);color:#fff;font:17px/1.45 Helvetica,Arial,sans-serif;overflow-x:clip}}
img{{display:block;max-width:100%;height:auto}}
.page{{overflow:clip}}
.flip{{transform:scaleX(-1)}}
a{{color:inherit}}
.mc{{font-family:'Merchant Copy','Courier New',monospace;font-weight:400}}
.an{{font-family:Anton,Impact,'Arial Narrow',sans-serif;font-weight:400}}
.fs{{font-size:calc(var(--fs) * var(--u));line-height:1}}
section,footer{{position:relative;overflow:clip}}
.lime{{background:var(--lime);color:var(--ink)}}
.dark{{background:var(--ink);color:#fff}}
.lab{{color:var(--lime)}}
.lime .lab{{color:var(--ink)}}
h2{{margin:0;font-weight:400}}
p{{margin:0}}
:focus-visible{{outline:3px solid var(--pink);outline-offset:3px}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}html{{scroll-behavior:auto}}}}
/* ---------- desktop: everything placed on the 1440 x 900 design grid ---------- */
@media (min-width:900px) and (min-aspect-ratio:1/1){{
  :root{{--u:min(calc(100vw / 1440), calc(100svh / 900))}}
  section,footer{{height:calc(900 * var(--u))}}
  .fr{{position:absolute;top:0;left:50%;width:calc(1440 * var(--u));height:100%;margin-left:calc(-720 * var(--u))}}
  .a{{position:absolute;left:calc(var(--x) * var(--u));top:calc(var(--y) * var(--u));width:calc(var(--w,auto) * var(--u))}}
  .a.nw{{width:auto;white-space:nowrap}}
  .e{{position:absolute;top:calc(var(--y) * var(--u));width:calc(var(--w) * var(--u))}}
  .e.L{{left:calc(var(--x) * var(--u))}}
  .e.R{{right:calc(var(--x) * var(--u))}}
  .giant{{position:absolute;left:0;font-size:calc(100vw / 3.9194);line-height:1;white-space:nowrap;margin-left:calc(-0.0186 * 100vw / 3.9194);pointer-events:none}}
  .cliptop{{overflow:visible;clip-path:inset(-200vh -10vw 0 -10vw)}}
  .phone{{display:none!important}}
}}
/* ---------- phone and portrait: the same sections, stacked ---------- */
@media not ((min-width:900px) and (min-aspect-ratio:1/1)){{
  section,footer{{padding:32px 20px 0}}
  .fr{{display:block}}
  .a{{display:block;margin:0 0 16px}}
  .e{{display:block;width:calc(100% + 40px);max-width:none;margin:8px -20px 0}}
  .giant{{font-size:calc((100vw - 40px) / 3.9194);line-height:.86;margin:16px 0 0;pointer-events:none}}
  #top .giant{{order:3}}
  #top{{display:flex;flex-direction:column}} #top .fr{{order:1}}
  nav.tapes{{flex-wrap:wrap;gap:8px}}
  nav.tapes a{{width:auto;padding:6px 12px 2px;height:auto;font-size:20px}}
  .logo b{{font-size:40px}} .logo img{{width:34px}}
  .fox{{width:100%;margin:8px auto 0}}
  .stat{{display:inline-block;margin:6px 18px 24px 0;text-align:center}}
  .stores{{display:inline-block;width:auto}} .stores img{{height:22px;width:auto}}
  .strip img{{height:auto;width:100%;max-width:420px}}
  .flow{{position:relative;height:calc(720 * var(--u));width:calc(349 * var(--u));margin:0 auto 8px}}
  .panel{{display:none!important}}
  .chips{{flex-wrap:wrap;gap:8px}}
  #rtitle{{white-space:normal}}
  .roster{{font-size:12px;line-height:18px;white-space:normal}}
  .thumb{{display:none!important}}
  .spin{{margin-top:8px}}
  #slots{{width:100%;aspect-ratio:1265/1537;height:auto;max-width:520px;margin:0 auto}}
  footer .icons{{margin-bottom:24px}}
  footer .giant{{margin-top:24px}}
  section .a.stores{{position:relative;display:block;width:fit-content}}
  section .stores img{{height:24px;width:auto}}
  #releases .strip img{{height:auto;width:100%}} #releases .a.strip{{width:100%;max-width:420px}}
  section .a.stat{{transform:none}}
  .flow{{overflow:hidden;height:calc(900 * var(--u))!important}}
  #top .giant{{font-size:calc((100vw - 40px) / 3.9194)!important;margin-left:0!important}}
  footer{{display:flex;flex-direction:column}} footer .fr{{order:1}} footer .e{{order:2}} footer .giant{{order:3}}
  #partners{{display:flex;flex-direction:column}} #partners .fr{{order:1}} #partners .e{{order:2}}
  #artists{{display:flex;flex-direction:column}} #artists .fr{{order:1}} #artists .e{{order:2}}
}}
@media (min-width:900px) and (min-aspect-ratio:1/1){{ img{{max-width:none}} }}
</style>
</head>
<body>
<div class="page">

<!-- 1 · HERO -->
<style>
#top{{z-index:1}}
#top .giant{{color:var(--ink)}}
.logo{{display:flex;align-items:center;text-decoration:none;color:var(--ink)}}
.logo img{{width:calc(47 * var(--u));height:auto}}
.logo b{{font-size:calc(56 * var(--u));line-height:1;margin-left:calc(13.5 * var(--u));font-weight:400}}
nav.tapes{{display:flex;gap:calc(17 * var(--u))}}
nav.tapes a{{display:grid;place-items:center;width:calc(145 * var(--u));height:calc(48 * var(--u));background:url(img/tape-black.png) center/100% 100% no-repeat;color:#fff;text-decoration:none;font-size:calc(40 * var(--u));line-height:1;padding-top:calc(4 * var(--u))}}
nav.tapes a.on,nav.tapes a:hover{{background-image:url(img/tape-pink.png)}}
.fox{{z-index:2}}
</style>
<section id="top" class="lime" aria-label="Jambutek Recordings">
 <div class="giant an" aria-hidden="true" style="font-size:calc(100vw / 3.7113);margin-left:-5.5556vw;top:calc(566 * var(--u) - 0.0642 * 100vw / 3.7113)">JAMBUTEK</div>
 <div class="fr">
  <a class="logo a nw an" href="#top" {a(70, 71)} aria-label="Jambutek, back to top"><img src="img/logo-icon.png" alt=""><b>JAMBUTEK</b></a>
  <nav class="tapes a nw mc" {a(575, 72)} aria-label="Sections">
   <a href="#about">ABOUT</a><a href="#artists">ARTISTS</a><a href="#releases">RELEASES</a><a href="#studio">STUDIO</a><a href="#merch" title="Merch is coming soon">MERCH</a>
  </nav>
  <img class="a fox" {a(223.1, 120.1, 970.1)} src="anim/fox.webp" alt="Animated fox in a kimono waving two fans" width="626" height="626">
 </div>
</section>

<!-- 2 · ABOUT -->
<style>
#about{{z-index:2}}
.stats{{display:flex}}
.a.stat{{transform:translateX(-50%);text-align:center}}
.stat b{{display:block;color:var(--lime);font-size:calc(73.9 * var(--u));line-height:1;font-weight:400}}
.stat span{{display:block;font-size:calc(18.1 * var(--u));line-height:1;margin-top:calc(5 * var(--u));letter-spacing:.01em}}
.stores{{position:relative}}.a.stores{{position:absolute}}
.stores img{{width:100%;height:auto}}
.stores a{{position:absolute;top:0;bottom:0}}
.body{{font-size:calc(28.13 * var(--u));line-height:calc(37.5 * var(--u))}}
</style>
<section id="about" class="dark cliptop" aria-labelledby="h-about">
 <div class="fr">
  <h2 id="h-about" class="a nw an fs lab" {a(70.7, anton_top(180.8, 73.17), fs=73.17)}>RIPE SINCE 2014</h2>
  <p class="a body" {a(70.3, ar_top(238, 28.13, 37.5), 533)}>Sri Lanka’s longest running electronic music label, Jambutek Recordings champions alternative sounds and local talent. Rooted in Colombo’s underground, the label releases music by producers from the island and around the world, exploring the fringes of minimal house, dub-techno, UKG, and breakbeats.</p>
  <div class="a stores" {a(69, 536, 251)}><img src="img/stores-a.png" alt="Beatport and Bandcamp"><a href="#" style="left:0;width:38%" aria-label="Jambutek on Beatport"></a><a href="#" style="left:53%;width:47%" aria-label="Jambutek on Bandcamp"></a></div>
  <div class="a stores" {a(332, 537, 133)}><img src="img/stores-b.png" alt="SoundCloud"><a href="#" style="left:0;width:100%" aria-label="Jambutek on SoundCloud"></a></div>
  <div class="a an stat" {a(100.25, anton_top(773.5, 73.9))}><b>12</b><span style="font-family:Helvetica,Arial,sans-serif">YEARS</span></div>
  <div class="a an stat" {a(216.1, anton_top(773.5, 73.9))}><b>50</b><span style="font-family:Helvetica,Arial,sans-serif">ARTISTS</span></div>
  <div class="a an stat" {a(324.75, anton_top(773.5, 73.9))}><b>60</b><span style="font-family:Helvetica,Arial,sans-serif">MIXES</span></div>
  <div class="a an stat" {a(444.25, anton_top(773.5, 73.9))}><b>70</b><span style="font-family:Helvetica,Arial,sans-serif">RELEASES</span></div>
 </div>
 <img class="e R" {a(1440 - 538 - 1184.2, -135, 1184.2)} src="anim/snail.webp" alt="Animated snail-hedgehog creature licking a dripping shell" width="1280" height="1280">
</section>

<!-- 3 · PARTNERS -->
<style>
#partners{{z-index:3}}
.ka{{font-family:Karla,Helvetica,Arial,sans-serif;font-size:calc(28 * var(--u));line-height:calc(33.6 * var(--u))}}
</style>
<section id="partners" class="lime" aria-labelledby="h-partners">
 <img class="e L flip" {a(-294.8, -76.9, 1228.5)} src="anim/dino.webp" alt="Animated green dinosaur in sunglasses breathing fire" width="1024" height="1024">
 <div class="fr">
  <h2 id="h-partners" class="a nw an fs" {a(928.1, anton_top(160.2, 73), fs=73)}>PARTNERS</h2>
  <p class="a ka" {a(927.7, ka_top(223.1, 28, 33.6), 430)}>We work with a number of like-minded organizations on events, outreach programmes, label showcases and more.</p>
  <img class="a" {a(929.75, 397.75, 383.75)} src="img/partners.png" alt="Partners: FOLD, Goethe-Institut, Memoria, Dots, Peel Experiences, Sick Leave, Bread Modular, Pheek Mix and Mastering, Distilled'n">
 </div>
</section>

<!-- 4 · BACK CATALOGUE -->
<style>
#releases{{z-index:4}}
.small{{font-size:calc(22 * var(--u));line-height:1}}
#rtitle{{font-size:calc(34.6 * var(--u));line-height:1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
#rmeta{{font-size:calc(34.6 * var(--u));line-height:1;white-space:nowrap}}
.body u{{text-decoration:underline;text-underline-offset:calc(5 * var(--u));text-decoration-thickness:calc(1.5 * var(--u))}}
.chips{{display:flex}}
.chips button{{height:calc(41 * var(--u));width:calc(var(--cw) * var(--u));margin-right:calc(var(--cg) * var(--u));padding:calc(4 * var(--u)) 0 0;border:0;background:url(img/tape-black.png) center/100% 100% no-repeat;color:#fff;font:400 calc(34.6 * var(--u))/1 'Merchant Copy',monospace;cursor:pointer;white-space:nowrap}}
.chips button[aria-pressed=true]{{background-image:url(img/tape-lime.png);color:#000}}
.chips button:hover{{color:var(--lime)}}.chips button[aria-pressed=true]:hover{{color:#000}}
.flow{{height:calc(900 * var(--u));perspective:calc(1300 * var(--u));outline:none;touch-action:none;cursor:grab;user-select:none}}
.flow:focus-visible{{outline:2px dashed var(--lime);outline-offset:-4px}}
.cv{{position:absolute;left:0;top:calc(273.5 * var(--u));width:calc(348 * var(--u));height:calc(348 * var(--u));border:0;padding:0;background:#222 center/cover no-repeat;transition:transform .55s cubic-bezier(.2,.8,.2,1),filter .55s,opacity .35s;display:grid;place-items:center;color:#fff;font:400 calc(90 * var(--u)) Anton,sans-serif;cursor:pointer}}
.cv.disc{{background-size:88%;background-color:#111}}
.panel{{background:#141414;height:calc(774.5 * var(--u))}}
.panel button{{position:absolute;left:calc(31.5 * var(--u));width:calc(48 * var(--u));height:calc(48 * var(--u));border-radius:50%;border:calc(2 * var(--u)) solid #fff;background:none;color:#fff;cursor:pointer;display:grid;place-items:center;padding:0}}
.panel button svg{{width:calc(14 * var(--u))}}
.panel button:hover{{border-color:var(--lime);color:var(--lime)}}
.trk{{position:absolute;left:calc(52.5 * var(--u));top:calc(90.5 * var(--u));width:calc(6.5 * var(--u));height:calc(574 * var(--u));background:#efefef;border-radius:99px;cursor:pointer}}
.trk::before{{content:"";position:absolute;inset:calc(-6 * var(--u)) calc(-10 * var(--u))}}
.fill{{position:absolute;left:0;top:0;width:100%;background:#e9414b;border-radius:99px}}
.knob{{position:absolute;left:50%;width:calc(15.5 * var(--u));height:calc(15.5 * var(--u));margin:calc(-7.75 * var(--u)) 0 0 calc(-7.75 * var(--u));border-radius:50%;background:#e9414b}}
.strip a{{position:absolute;top:0;bottom:0}}
</style>
<section id="releases" class="dark" aria-labelledby="h-rel">
 <div class="fr">
  <h2 id="h-rel" class="a nw an fs lab" {a(70.7, anton_top(155.5, 73.17), fs=73.17)}>BACK CATALOGUE</h2>
  <p class="a body" {a(69, ar_top(213.8, 28.13, 37.5), 511)}>From the first digital EPs to sold-out vinyl, the Jambutek back catalogue maps a decade of Sri Lanka’s electronic underground. Each release brings together producers from the island and around the world, with a one-of-a-kind cover by artist and illustrator, <u title="Ruwangi Amarasinghe">Roo</u>.</p>
  <div class="a nw mc small lab" {a(70.5, mc_top(520.5, 22))}>SELECTED</div>
  <div class="a an" id="rtitle" {a(70.5, anton_top(561.7, 34.6), 720)} aria-live="polite"></div>
  <div class="a mc" id="rmeta" {a(70.3, mc_top(590.6, 34.6))}></div>
  <div class="a nw mc small lab" {a(70.5, mc_top(645.4, 22))}>LISTEN/BUY</div>
  <div class="a stores strip" id="buy" {a(70, 664, 619)}><img src="img/stores-5.png" alt="Beatport, Bandcamp, Spotify, Apple Music, SoundCloud"></div>
  <div class="a nw mc small lab" {a(70.5, mc_top(747, 22))}>SORT</div>
  <div class="a chips" id="chips" {a(70, 764)} role="group" aria-label="Sort releases"></div>
  <div class="a flow" id="flow" {a(907, 0, 349)} tabindex="0" role="listbox" aria-label="Back catalogue. Scroll, drag or use the up and down arrow keys."></div>
  <div class="a panel" {a(1283, 70, 85)}>
   <button id="fup" style="top:calc(27 * var(--u))" aria-label="Previous release">{up}</button>
   <div class="trk" id="trk" role="slider" tabindex="0" aria-label="Position in catalogue" aria-valuemin="1"><div class="fill" id="fill"></div><div class="knob" id="knob"></div></div>
   <button id="fdn" style="top:calc(680.5 * var(--u))" aria-label="Next release">{down}</button>
  </div>
 </div>
</section>

<!-- 5 · ARTIST ROSTER -->
<style>
#artists{{z-index:5}}
.roster{{list-style:none;margin:0;padding:0;font-family:Karla,Helvetica,Arial,sans-serif;font-size:calc(12.5 * var(--u));line-height:calc(17.33 * var(--u));white-space:nowrap}}
.roster b{{font-family:Archivo,'Arial Black',sans-serif;font-stretch:125%;font-weight:800;letter-spacing:.06em}}
</style>
<section id="artists" class="lime cliptop" aria-labelledby="h-art">
 <img class="e L flip" {a(-326.8, -178.8, 1200.8)} src="anim/bubble.webp" alt="Animated character in a striped scarf blowing a pink bubblegum bubble" width="1024" height="1024">
 <div class="fr">
  <h2 id="h-art" class="a nw an fs" {a(818.2, anton_top(161.7, 73), fs=73)}>ARTIST ROSTER</h2>
  <ul class="a roster" {a(818, ka_top(225.4, 12.5, 17.33))}>{rows(col1)}</ul>
  <ul class="a roster" {a(1133.7, ka_top(225.4, 12.5, 17.33))}>{rows(col2)}</ul>
 </div>
</section>

<!-- 6 · XTRA FUN -->
<style>
#studio{{z-index:6}}
.thumb{{background:#2e2a2b;height:calc(226.5 * var(--u))}}
.playroom{{display:grid;place-items:center;width:calc(312 * var(--u));height:calc(41 * var(--u));background:url(img/btn-playroom.png) center/100% 100% no-repeat;color:#000;text-decoration:none;font-size:calc(34.6 * var(--u));line-height:1;padding-top:calc(4 * var(--u))}}
.playroom:hover{{filter:brightness(1.08)}}
.spin{{display:flex;align-items:center;gap:calc(16 * var(--u));background:none;border:0;padding:0;color:var(--lime);font:400 calc(63.4 * var(--u))/1 'Merchant Copy',monospace;cursor:pointer}}
.spin .chev.r{{width:calc(21 * var(--u));height:calc(37 * var(--u))}}
.spin:hover{{color:#fff}}
#slots{{border:0;background:transparent;color-scheme:normal}}
</style>
<section id="studio" class="dark" aria-labelledby="h-fun">
 <div class="fr">
  <h2 id="h-fun" class="a nw an fs lab" {a(73.7, anton_top(162.6, 73.17), fs=73.17)}>XTRA FUN</h2>
  <p class="a body" {a(72, ar_top(220.9, 28.13, 37.5), 668)}>From the first digital EPs to sold-out vinyl, the Jambutek back catalogue maps a decade of Sri Lanka’s electronic underground. Each release brings together producers from the island and around the world, with a one-of-a-kind cover by artist.</p>
  <div class="a nw mc small lab" {a(72.5, mc_top(464.5, 22))}>BROWSER BASED EXPERIENCE</div>
  <div class="a thumb" {a(72, 485.5, 287.5)} aria-hidden="true"></div>
  <div class="a thumb" {a(378, 485.5, 288)} aria-hidden="true"></div>
  <a class="a playroom mc" {a(72, 750)} href="#playroom">CHECK OUT THE PLAYROOM</a>
  <button class="a spin nw" id="spin" {a(405, mc_top(787, 63.4))}>OR JUST SPIN {right}</button>
  <iframe class="a" id="slots" {a(slot['x'], slot['y'], slot['w'], extra=f"height:calc({slot['h']} * var(--u))")} src="slots.html?embed" title="Jambutek slot machine: pull the lever to spin" loading="lazy" allow="autoplay"></iframe>
 </div>
</section>

<!-- 7 · FOOTER -->
<style>
footer{{z-index:7}}
footer .big{{font-size:calc(63.4 * var(--u));line-height:1;color:var(--lime);text-decoration:none;display:flex;align-items:center;gap:calc(28 * var(--u))}}
footer .big .chev{{width:calc(44 * var(--u));height:calc(27 * var(--u))}}
footer a.big:hover{{color:#fff}}
footer ul{{list-style:none;margin:0;padding:0;font-size:calc(43.4 * var(--u));line-height:calc(33 * var(--u))}}
footer ul a,.mail{{text-decoration:none}}
footer ul a:hover,.mail:hover{{color:var(--lime)}}
.mail{{font-size:calc(43.4 * var(--u));line-height:1}}
.icons{{display:flex;gap:calc(17 * var(--u))}}
.icons a{{display:block;width:calc(34 * var(--u));height:calc(34 * var(--u))}}
.icons img{{width:100%;height:100%}}
.icons a:hover{{opacity:.7}}
footer .giant{{color:var(--lime);z-index:2}}
</style>
<footer id="more" class="dark cliptop" style="position:relative">
 <img class="e R flip" {a(-141.4, -113.6, 828.9)} src="anim/cat.webp" alt="Animated blue cat twirling an umbrella and holding a teddy bear" width="1024" height="1024">
 <div class="giant an" aria-hidden="true" style="top:calc(587.5 * var(--u) - 0.0642 * 100vw / 3.9194)">JAMBUTEK</div>
 <div class="fr">
  <a class="a nw mc big" {a(72, mc_top(125, 63.4))} href="#top">BACK TO TOP {up}</a>
  <div class="a nw mc big" {a(488, mc_top(125, 63.4))} aria-hidden="true">MORE STUFF {down}</div>
  <ul class="a nw mc" {a(488, round(171.6 - ((33 - 0.669 * 43.4) / 2 + 0.573 * 43.4), 2))} aria-label="More stuff">
   <li><a href="#team">- Our Team</a></li><li><a href="mailto:demos@jambutek.com">- Demos</a></li><li><a href="#studio">- Studio</a></li><li><a href="#downloads">- Downloads</a></li>
  </ul>
  <div class="a nw mc big" {a(65, mc_top(457, 63.4))}>TRACK US</div>
  <div class="a icons" {a(72, 483)}>{''.join(f'<a href="#" aria-label="Jambutek on {n}"><img src="img/{k}-white.svg" alt=""></a>' for k, n in ICONS)}</div>
  <div class="a nw mc big" {a(488, mc_top(457, 63.4))}>REACH OUT</div>
  <a class="a nw mc mail" {a(490, mc_top(500.3, 43.4))} href="mailto:info@jambutek.com">info@jambutek.com</a>
 </div>
</footer>
</div>
'''
html += '\n<script>\n{\nconst $=s=>document.querySelector(s);\nconst R=__DATA__;\nconst esc=s=>String(s).replace(/[&<>"\']/g,c=>({\'&\':\'&amp;\',\'<\':\'&lt;\',\'>\':\'&gt;\',\'"\':\'&quot;\',"\'":\'&#39;\'}[c]));\nconst q=s=>encodeURIComponent(\'Jambutek \'+s);\nconst STORES=[[\'Beatport\',r=>\'https://www.beatport.com/search?q=\'+q(r.t)],[\'Bandcamp\',r=>\'https://bandcamp.com/search?q=\'+q(r.t)],[\'Spotify\',r=>\'https://open.spotify.com/search/\'+q(r.t)],[\'Apple Music\',r=>\'https://music.apple.com/us/search?term=\'+q(r.t)],[\'SoundCloud\',r=>\'https://soundcloud.com/search?q=\'+q(r.t)]];\nconst SPOTS=[[0,15.4],[21.6,16.9],[44.4,13.1],[63.5,11],[80.8,19.2]];\nconst groups=[[\'All\',R],[\'EPs\',R.filter(r=>r.k===\'ep\')],[\'Compilations\',R.filter(r=>r.k===\'va\')],[\'Vinyl\',R.filter(r=>r.k===\'wax\')],[\'Mixes\',R.filter(r=>r.k===\'mix\')]];\nconst flow=$(\'#flow\'),trk=$(\'#trk\');\nlet list=R,cur=R.findIndex(r=>r.cat===\'JBTK035\'),els=[];\nconst cols=[\'#e9414b\',\'#3d6db5\',\'#3fbfa6\'];\nfunction build(){\n  flow.innerHTML=list.map((r,i)=>`<button class="cv${r.disc?\' disc\':\'\'}" data-i="${i}" role="option" aria-label="${esc(r.cat+\' \'+r.t)}" style="${r.img?`background-image:url(img/${r.img})`:`background:${cols[i%3]}`}">${r.num?esc(r.num):\'\'}</button>`).join(\'\');\n  els=[...flow.children];trk.setAttribute(\'aria-valuemax\',list.length);lay();\n}\nfunction lay(){\n  const u=flow.clientWidth/349,H=flow.clientHeight,S=348*u,top=(H-S)/2;\n  els.forEach((el,i)=>{const d=i-cur,a=Math.abs(d),g=Math.sign(d);\n    el.style.top=top+\'px\';\n    el.style.transform=d===0?\'none\':`translateY(${g*(246+a*92)*u}px) translateZ(${(-60-a*10)*u}px) rotateX(${-g*48}deg)`;\n    el.style.filter=d===0?\'none\':`grayscale(1) brightness(${Math.max(.5,.95-a*.06)})`;\n    el.style.opacity=a>6?0:1;el.style.zIndex=100-a;el.setAttribute(\'aria-selected\',d===0);el.tabIndex=-1;});\n  const r=list[cur];\n  $(\'#rtitle\').textContent=(r.a?r.a+\' - \':\'\')+(r.k===\'mix\'?r.cat:r.t);\n  $(\'#rtitle\').style.textTransform=\'uppercase\';\n  $(\'#rmeta\').textContent=[r.y,r.k===\'mix\'?\'MIX\':r.cat].filter(Boolean).join(\' / \');\n  $(\'#buy\').querySelectorAll(\'a\').forEach(x=>x.remove());\n  STORES.forEach(([n,f],k)=>{const x=document.createElement(\'a\');x.href=f(r);x.target=\'_blank\';x.rel=\'noopener\';x.setAttribute(\'aria-label\',n+\': search for \'+r.t);x.style.left=SPOTS[k][0]+\'%\';x.style.width=SPOTS[k][1]+\'%\';$(\'#buy\').appendChild(x)});\n  const p=list.length>1?cur/(list.length-1):0;\n  $(\'#fill\').style.height=(p*100)+\'%\';$(\'#knob\').style.top=(p*100)+\'%\';\n  trk.setAttribute(\'aria-valuenow\',cur+1);trk.setAttribute(\'aria-valuetext\',r.cat+\' \'+r.t);\n}\nconst go=n=>{n=Math.max(0,Math.min(list.length-1,n));if(n!==cur){cur=n;lay()}};\nconst CW=[[102,14],[102,14],[218,15],[130,9],[130,0]];\n$(\'#chips\').innerHTML=groups.map(([n,l],k)=>`<button data-k="${k}" aria-pressed="${k===0}" style="--cw:${CW[k][0]};--cg:${CW[k][1]}">${n} ${l.length}</button>`).join(\'\');\n$(\'#chips\').onclick=e=>{const b=e.target.closest(\'button\');if(!b)return;const g=groups[+b.dataset.k];list=g[1];cur=0;for(const x of $(\'#chips\').children)x.setAttribute(\'aria-pressed\',x===b);build()};\nlet acc=0;flow.addEventListener(\'wheel\',e=>{e.preventDefault();acc+=e.deltaY;if(Math.abs(acc)>45){go(cur+Math.sign(acc));acc=0}},{passive:false});\nlet py=null,moved=false;\nflow.addEventListener(\'pointerdown\',e=>{py=e.clientY;moved=false;flow.setPointerCapture(e.pointerId)});\nflow.addEventListener(\'pointermove\',e=>{if(py===null)return;const dy=e.clientY-py;if(Math.abs(dy)>34){go(cur+(dy<0?1:-1));py=e.clientY;moved=true}});\nflow.addEventListener(\'pointerup\',e=>{const was=py!==null;py=null;if(!moved&&was){const b=document.elementsFromPoint(e.clientX,e.clientY).find(x=>x.classList&&x.classList.contains(\'cv\'));if(b)go(+b.dataset.i)}});\nflow.onkeydown=e=>{if(e.key===\'ArrowDown\'||e.key===\'ArrowRight\'){go(cur+1);e.preventDefault()}else if(e.key===\'ArrowUp\'||e.key===\'ArrowLeft\'){go(cur-1);e.preventDefault()}};\ntrk.onkeydown=flow.onkeydown;\n$(\'#fup\').onclick=()=>go(cur-1);$(\'#fdn\').onclick=()=>go(cur+1);\nconst fromY=y=>{const b=trk.getBoundingClientRect();go(Math.round(Math.max(0,Math.min(1,(y-b.top)/b.height))*(list.length-1)))};\nlet dragT=false;trk.addEventListener(\'pointerdown\',e=>{dragT=true;trk.setPointerCapture(e.pointerId);fromY(e.clientY)});\ntrk.addEventListener(\'pointermove\',e=>{if(dragT)fromY(e.clientY)});trk.addEventListener(\'pointerup\',()=>dragT=false);\nconst ro=new ResizeObserver(()=>lay());ro.observe(flow);\nbuild();\n\n/* the lever, pulled from outside the machine */\n$(\'#spin\').onclick=()=>{const f=$(\'#slots\');try{f.contentWindow.postMessage(\'jambutek-spin\',\'*\')}catch(e){}};\n\n/* nav: the section you\'re in gets the pink tape */\nconst map={top:\'about\',about:\'about\',partners:\'about\',releases:\'releases\',artists:\'artists\',studio:\'studio\'};\nconst navs=[...document.querySelectorAll(\'nav.tapes a\')];\nconst io=new IntersectionObserver(es=>{for(const en of es)if(en.isIntersecting){const id=map[en.target.id];navs.forEach(a=>a.classList.toggle(\'on\',a.getAttribute(\'href\')===\'#\'+id))}},{rootMargin:\'-45% 0px -45% 0px\'});\ndocument.querySelectorAll(\'section\').forEach(s=>io.observe(s));\n}\n</script>\n</body>\n</html>\n'.replace('__DATA__', json.dumps(rels))
open('/home/claude/site2/index.html', 'w').write(html)
open('/home/claude/site2/data.json', 'w').write(json.dumps(rels))
print('ok', slot)
