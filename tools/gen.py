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

# Catalogue from the label's Beatport page (title, artists, date, cover). Catalogue numbers run in
# release order, compilations as JBTKVA001-006; 013-067 and the VA numbers match the label's SoundCloud, 001-012 are inferred.
BC = {'Yukita EP': 'yukita-ep', 'Nen EP': 'nen-ep', 'Echo Jelly EP': 'echo-jelly-ep',
      'Crossed Grooves EP': 'crossed-grooves-ep', 'Planche à Roulette': 'planche-roulette',
      'Breaks Can Break Your Heart': 'breaks-can-break-your-heart-ep', 'Collections Vol. IV': 'collections-vol-iv',
      'Filters EP': 'filters-ep', 'Suquet EP': 'suquet-ep', 'Berliner EP': 'berliner-ep', 'Cheap Chanclas EP': 'cheap-chanclas-ep',
      'Bubble Gum EP': 'bubble-gum-ep', 'Euphorbia EP': 'euphorbia-ep', 'Scarab EP': 'scarab-ep', 'Note To Myself': 'note-to-myself',
      'Collections Vol. I': 'collections-vol-i', 'La Questio EP': 'la-questio', 'Porto EP': 'porto', 'Restless EP': 'restless',
      "Freak Em' Up EP": 'freak-em-up', 'Hidden Worlds EP': 'hidden-worlds', 'El Deshielo EP': 'el-deshielo',
      'Do You Copy EP': 'do-you-copy', 'Rework Vol. 1': 'rework-vol-i', 'Undivided EP': 'undivided', 'Break By Break EP': 'break-by-break',
      'Juicy Bits Vol. 1': 'juicy-bits-vol-i', 'Uii EP': 'uii', 'Constellation': 'constellation', 'Kolabeets EP': 'kolabeets',
      'Crane EP [Remaster]': 'crane-remastered'}
_bp = [l.rstrip('\n').split('|') for l in open('/home/claude/site2/tools_data/beatport.txt', encoding='utf-8')]
rels = []; covers = []; _n = 0; _v = 0
for slug, title, artists, date, img in _bp[::-1]:
    bid = slug.split('/')[1]
    r = dict(t=title, y=date[:4], img=f'covers/{bid}.jpg', rimg=f'https://geo-media.beatport.com/image_size/500x500/{img}.jpg',
             bp=f'https://www.beatport.com/release/{slug}')
    if artists == 'VA': _v += 1; r.update(k='va', cat=f'JBTKVA{_v:03d}', a='Various Artists')
    else:
        _n += 1; r.update(k='ep', cat=f'JBTK{_n:03d}', a=artists)
    if title in BC: r['bc'] = f'https://jambutek.bandcamp.com/album/{BC[title]}'
    if title == 'Kimono EP': r['bc'] = 'https://myr-uk.bandcamp.com/album/kimono'
    rels.append(r); covers.append(dict(id=bid, url=r['rimg']))
rels = rels[::-1]
json.dump(covers, open('/home/claude/site2/covers.json', 'w'))
rels += [dict(k='wax', cat='JMBWX002', t='JambuWax 002', a='Prodot, Mehlor, Mbius', y='2021', img='wax2a.webp', disc=1),
         dict(k='wax', cat='JMBWX001', t='JambuWax 001', a='AWSI, Prodot, Asvajit', y='2019', img='wax1a.webp', disc=1)]
# Jambucasts and other label mixes from the label's SoundCloud (number, artist, track slug, date, artwork).
_mx = []
# Mixcloud: direct links for the shows read from the label's profile page; the rest open the profile.
MCL = {n: f'https://www.mixcloud.com/Jambutek/{sl}/' for n, sl in [('054', 'jambucast054-skiba'), ('053', 'jambucast053-abrantes'),
      ('052', 'jambucast052-nigel-perera'), ('051', 'jambucast051-cue-matic'), ('050', 'jambucast050-abrantes'), ('049', 'jambucast049-diego-lagos'),
      ('048', 'jambucast048-jamer'), ('047', 'jambucast047-jampikid'), ('046', 'jambucast046-amjad-buhary'), ('045', 'jambucast045-cue-matic')]}
for n, who, slug, date, art in [l.rstrip('\n').split('|') for l in open('/home/claude/site2/tools_data/jambucasts.txt', encoding='utf-8')]:
    _mx.append((date, 'jc' + n, 'Jambucast ' + n, who, slug, art, MCL.get(n, 'https://www.mixcloud.com/Jambutek/')))
_mx += [('2026-05-14', 'mx-sickleave', 'Sick Leave x Jambutek', 'Nigel Perera + Asvajit', 'nigel-perera-asvajit-sick', 'artworks-yUKjznpq01Onz9bs-LazZkw-t500x500.png', ''),
        ('2018-07-20', 'mx-berlin-pawas', 'Berlin Showcase', 'Pawas + Low Volume', 'berlin-showcase-pawas', 'artworks-000376954680-hjkwfm-t500x500.jpg', ''),
        ('2018-07-18', 'mx-berlin-asvajit', 'Berlin Showcase', 'Asvajit + Nigel Perera', 'berlin-showcase-asvajit-nigel-perera', 'artworks-000375600711-7wfyj3-t500x500.jpg', '')]
from urllib.parse import quote as _q
for date, cid, cat, who, slug, art, mcq in sorted(_mx, reverse=True):
    rels.append(dict(k='mix', cat=cat, t=cat, a=who, y=date[:4], img=f'covers/{cid}.jpg',
                     rimg='https://i1.sndcdn.com/' + art, sc='https://soundcloud.com/jambutek/' + slug,
                     mc=mcq))
    covers.append(dict(id=cid, url='https://i1.sndcdn.com/' + art))
json.dump(covers, open('/home/claude/site2/covers.json', 'w'))

roster = """ABRANTES|Brazil;AFTAHRS|UK;AGUS GARCIA|Argentina;AGUSTIN BARBEI|Argentina;A-JAY|Sri Lanka;ALEXXO|Sri Lanka;APOTEOZ|UK;ARIS|Italy;ASVAJIT|Sri Lanka;AUDIO UNITS|India;AWSI|Argentina;SEBASTIAN ALBRECHT|Germany;BARBARA ALVAREZ|Mexico;BLIND MINDED|UK;BLURRY SLUR|India;BRUNO BERNADES|Brazil;CHRAM|Spain;CUE MATIC|Sri Lanka;CURIO|Sri Lanka;DENSO|Venezuela;DINELKA|Sri Lanka;DJ BRAVER|Argentina;DJ SHIYAM|Sri Lanka;FLIPPY|Sri Lanka;FLY DISTRICT|Colombia;FUNKYTINO|UK;GEVE|Sri Lanka;GUS BONANI|Argentina;HAMZA|India;HANGORA|France;HOSTOX|Romania;JAMER|Argentina;JAMES REID|UK;JAP|Canada;JO.AN JULIAN|Dominican Rep;JOSEPH V|Italy;JOTA|Argentina;KEN AOKI|Japan;KENDERS|USA;KEVIN ARGA|Argentina;KNATE KOTI|South Africa;LOW VOLUME|Germany;LUDOWICK|Barcelona;MADNESS BA|Portugal;MAX SIVKOV|Russia;MBIUS|Germany;MEHLOR|UK;MENIMAL|Maldives;TOM MEYER / MYR|UK;NIC DAVID|UK;NIGEL PERERA|Sri Lanka;NIKIZI|France;NIU|Mexico;OVERSHIFT|USA;PATRICK ZIGON|Germany;PAWAS|Germany;PHEEK|Canada;PRODOT|Argentina;RAMACOD|Portugal;RUPERT ELLIS|UK;S II P|Estonia;SOLEMN|Argentina;SWEETIE|Sri Lanka;TEX TURE|Portugal;VAN LUUP|Sri Lanka;WOOKA|France;ZAMBIANCKI|Italy"""
roster = [r.split('|') for r in roster.split(';')]
col1, col2 = roster[:34], roster[34:]
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;')
def rows(col): return ''.join(f'<li><b>{esc(n)}</b><span>{esc(c)}</span></li>' for n, c in col)

ICONS = [('instagram', 'Instagram'), ('facebook', 'Facebook'), ('discord', 'Discord'), ('bandcamp', 'Bandcamp'), ('beatport', 'Beatport'), ('soundcloud', 'SoundCloud')]
chev = lambda d: f'<svg class="chev" viewBox="0 0 40 24" aria-hidden="true"><path d="{d}" fill="none" stroke="currentColor" stroke-width="4.5" stroke-linecap="square"/></svg>'
up, down = chev('M4 21 L20 5 L36 21'), chev('M4 3 L20 19 L36 3')
right = '<svg class="chev r" viewBox="0 0 24 40" aria-hidden="true"><path d="M4 4 L20 20 L4 36" fill="none" stroke="currentColor" stroke-width="4.5" stroke-linecap="square"/></svg>'

_pj = json.load(open('/home/claude/site2/partners.json'))
PL = ''.join(f'<img role="listitem" src="img/{x["f"]}" alt="{esc(x["alt"])}" style="left:{x["l"]}%;top:{x["t"]}%;width:{x["w"]}%;--r:{(-3,2.5)[i%2]}deg">' for i, x in enumerate(_pj['items']))
html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Jambutek Recordings</title>
<meta name="description" content="Sri Lanka’s longest running electronic music label. Minimal house, dub-techno, UKG and breakbeats from Colombo and around the world.">
<meta property="og:type" content="website"><meta property="og:site_name" content="Jambutek Recordings"><meta property="og:title" content="Jambutek Recordings"><meta property="og:description" content="Sri Lanka’s longest running electronic music label. Minimal house, dub-techno, UKG and breakbeats from Colombo and around the world."><meta property="og:url" content="https://www.jambutek.com/">
<meta property="og:image" content="https://www.jambutek.com/og2.jpg"><meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Jambutek logo on green">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="https://www.jambutek.com/og2.jpg">
<link rel="icon" href="favicon.ico?v=2" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png?v=2"><link rel="icon" type="image/png" sizes="192x192" href="favicon-192.png?v=2"><link rel="apple-touch-icon" href="apple-touch-icon.png?v=2">
<meta name="claude:search" content="Website for Jambutek Recordings, Sri Lanka's longest running electronic music label. Full-screen lime and charcoal sections with animated hand-drawn characters, a vertical cover-flow back catalogue, the artist roster, partners and a playable slot machine. A bold illustrated record label site.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Karla:wght@400&family=Archivo:wdth,wght@125,800&display=swap" rel="stylesheet">
<style>
@font-face{{font-family:'Merchant Copy';src:url(fonts/MerchantCopy.ttf) format('truetype');font-display:swap}}
@font-face{{font-family:'Anton';src:url(fonts/Anton.ttf) format('truetype');font-display:swap}}
:root{{--lime:#a2ff00;--ink:#0a0a0a;--pink:#ec166c;--u:calc(100vw / 600);color-scheme:normal}}
*{{box-sizing:border-box;min-width:0}}
html{{scroll-behavior:smooth}}
body{{margin:0;background:var(--ink);color:#fff;font:17px/1.45 Helvetica,Arial,sans-serif;overflow-x:clip}}
img{{display:block;max-width:100%;height:auto}}
.page{{overflow:clip}}
.flip{{transform:scaleX(-1)}}
.e,.fox,.giant{{pointer-events:none}}
.ch{{aspect-ratio:1}}
.ch>img{{display:block;width:100%;height:100%;max-width:none}}
.a{{z-index:60}}
.giant{{z-index:5}}
.e,.a.fox{{z-index:10}}
.a.flow,.a.thumb,#slots.a{{z-index:20}}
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
  .cliptop{{overflow:visible}}
  .e{{clip-path:inset(0 0 calc(var(--cb,0) * var(--u)) 0)}}
  .phone{{display:none!important}}
}}
/* ---------- phone and portrait: the same sections, stacked ---------- */
@media not ((min-width:900px) and (min-aspect-ratio:1/1)){{
  section,footer{{padding:32px 20px 0}}
  .fr{{display:block}}
  .a{{display:block;position:relative;margin:0 0 16px}}
  .e{{display:block;position:relative;width:calc(100% + 40px);max-width:none;margin:8px -20px 0}}
  .giant{{font-size:calc((100vw - 40px) / 3.9194);line-height:.86;margin:16px 0 0;pointer-events:none}}
  #top .giant{{order:3}}
  #top{{display:flex;flex-direction:column}} #top .fr{{order:1}}
  nav.tapes{{flex-wrap:wrap;gap:8px}}
  nav.tapes a{{width:auto;padding:6px 12px 2px;height:auto;font-size:20px}}
  .logo b{{font-size:40px}} .logo img{{width:34px}}
  .fox{{width:100%;margin:8px auto 0}}
  .e{{clip-path:none}}
  .stat{{display:inline-block;margin:6px 18px 24px 0;text-align:center}}
  .stores{{display:inline-block;width:auto}} .stores img{{height:22px;width:auto}}
  .strip img{{height:auto;width:100%;max-width:420px}}
  .flow{{position:relative;height:calc(720 * var(--u));width:calc(349 * var(--u));margin:0 auto 8px}}
  .panel{{display:none!important}}
  .chips{{flex-wrap:wrap;gap:8px}}
  #rtitle{{white-space:normal}}
  .roster{{font-size:21px;line-height:24px;white-space:normal}} .roster b{{font-size:17px}} .roster span{{font-size:15px;margin-left:6px}}
  section .a.credits{{height:auto;overflow:visible;-webkit-mask:none;mask:none;display:block}} section .a.credits .reel{{width:auto}} .reel{{animation:none}} .reel>ul+ul{{display:none}}
  section .a.thumb{{display:inline-block;position:relative;width:calc(50% - 10px);height:auto;aspect-ratio:287.5/226.5;margin:0 4px 16px 0;vertical-align:top}}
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
<!-- CUSTOM CURSOR: pink pixel arrow, and a matching pink hand on clickable things. Delete this style block to go back to the normal cursors. -->
<style>html,button{{cursor:url(img/cursor.png) 3 3,auto;cursor:-webkit-image-set(url(img/cursor.png) 1x,url(img/cursor@2x.png) 2x) 3 3,auto;cursor:image-set(url(img/cursor.png) 1x,url(img/cursor@2x.png) 2x) 3 3,auto}}a[href],button,.trk{{cursor:url(img/hand.png) 11 1,pointer!important;cursor:-webkit-image-set(url(img/hand.png) 1x,url(img/hand@2x.png) 2x) 11 1,pointer!important;cursor:image-set(url(img/hand.png) 1x,url(img/hand@2x.png) 2x) 11 1,pointer!important}}</style>
</head>
<body>
<!-- DITHER TEXTURE: start. Only on the five characters: each .dz layer is masked by its character's own animation. To remove, delete this block and the <i class="dz"> tags (or open the site with ?nodither to compare). Strength = opacity. -->
<style>.dz{{position:absolute;inset:0;pointer-events:none;opacity:.16;background:url(data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAgAAAAICAYAAADED76LAAAAmUlEQVR4XnWPIQoCUQBE34hhg9GwwQN4BfsWwajB4AE8ghfwCp5AbBu1Wb2CJ5BNRrE9+ahgMT0GhscMqkBfPQONegeGagvMe0m26iZJpT6THNRlkrF67al1ku6HpfQtVwA3dQTs1RXwUAfAUZ0VA0n4x7LhpE6TTNRLkp26TlKrXTF03/BhleSpb5YN5WkfOKsNcFeHQKsuXkdTfAGWgS6KAAAAAElFTkSuQmCC) 0 0/16px 16px;image-rendering:pixelated;-webkit-mask:var(--m) center/100% 100% no-repeat;mask:var(--m) center/100% 100% no-repeat}}
.nodither .dz{{display:none}}</style>
<script>if(/[?&]nodither/.test(location.search))document.documentElement.classList.add('nodither')</script>
<!-- DITHER TEXTURE: end -->
<div class="page">

<!-- 1 · HERO -->
<style>

#top .giant{{color:var(--ink)}}
.logo{{display:flex;align-items:center;text-decoration:none;color:var(--ink)}}
.logo img{{width:calc(47 * var(--u));height:auto}}
.logo b{{font-size:calc(56 * var(--u));line-height:1;margin-left:calc(13.5 * var(--u));font-weight:400}}
nav.tapes{{display:flex;gap:calc(17 * var(--u))}}
nav.tapes a{{display:grid;place-items:center;width:calc(145 * var(--u));height:calc(48 * var(--u));background:url(img/tape-black.png) center/100% 100% no-repeat;color:#fff;text-decoration:none;font-size:calc(40 * var(--u));line-height:1;padding-top:calc(4 * var(--u))}}
nav.tapes a{{transition:transform .28s cubic-bezier(.3,1.9,.5,1)}}
nav.tapes a:hover,nav.tapes a:focus-visible{{background-image:url(img/tape-pink.png);transform:rotate(-4deg) scale(1.06)}}
nav.tapes a:nth-child(even):hover,nav.tapes a:nth-child(even):focus-visible{{transform:rotate(3.5deg) scale(1.06)}}

</style>
<section id="top" class="lime" aria-label="Jambutek Recordings">
 <div class="giant an" aria-hidden="true" style="font-size:calc(100vw / 3.7113);margin-left:-5.5556vw;top:calc(566 * var(--u) - 0.0642 * 100vw / 3.7113)">JAMBUTEK</div>
 <div class="fr">
  <a class="logo a nw an" href="#top" {a(70, 71)} aria-label="Jambutek, back to top"><img src="img/logo-icon.png" alt=""><b>JAMBUTEK</b></a>
  <nav class="tapes a nw mc" {a(575, 72)} aria-label="Sections">
   <a href="#about">ABOUT</a><a href="#artists">ARTISTS</a><a href="#releases">RELEASES</a><a href="#studio">STUDIO</a><a href="#merch" title="Merch is coming soon">MERCH</a>
  </nav>
  <div class="a fox ch" {a(223.1, 120.1, 970.1)}><img crossorigin="anonymous" src="anim/fox.webp" alt="Animated fox in a kimono waving two fans" width="626" height="626"><i class="dz" style="--m:url(anim/fox.webp)"></i></div>
 </div>
</section>

<!-- 2 · ABOUT -->
<style>

.stats{{display:flex}}
.a.stat{{transform:translateX(-50%);text-align:center}}
.stat b{{display:flex;justify-content:center;height:1em;color:var(--lime);font-size:calc(73.9 * var(--u));line-height:1;font-weight:400}}
.dg{{display:block;height:1em;overflow:hidden}}
.dg i{{display:block;font-style:normal;will-change:transform}}
.dg i span{{display:block;height:1em}}
.stat>span{{display:block;font-family:'Merchant Copy','Courier New',monospace;font-size:calc(27 * var(--u));line-height:.75;margin-top:calc(6 * var(--u));letter-spacing:.01em}}
.stat b{{transition:color .2s}}.stat:hover b{{color:var(--pink)}}
/* TITLE FLOAT: section titles drift gently up and down with a tiny tilt, like the Jam Studio menu logo (7 s). Delete these lines to remove. */
h2.fs{{animation:ttFloat 7s ease-in-out infinite;transform-origin:50% 60%}}
#h-partners{{animation-delay:-1.4s}}#h-rel{{animation-delay:-2.8s}}#h-art{{animation-delay:-4.2s}}#h-fun{{animation-delay:-5.6s}}
@keyframes ttFloat{{0%,100%{{transform:translateY(0) rotate(-.4deg)}}50%{{transform:translateY(calc(-6 * var(--u,1px))) rotate(.4deg)}}}}
@media (prefers-reduced-motion:reduce){{h2.fs{{animation:none}}}}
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
  <div class="a an stat" {a(100.25, anton_top(773.5, 73.9))}><b>12</b><span>YEARS</span></div>
  <div class="a an stat" {a(216.1, anton_top(773.5, 73.9))}><b>50</b><span>ARTISTS</span></div>
  <div class="a an stat" {a(324.75, anton_top(773.5, 73.9))}><b>60</b><span>MIXES</span></div>
  <div class="a an stat" {a(444.25, anton_top(773.5, 73.9))}><b>70</b><span>RELEASES</span></div>
 </div>
 <div class="e R ch" {a(1440 - 538 - 1184.2, -135, 1184.2, extra="--cb:149.2;")}><img crossorigin="anonymous" src="anim/snail.webp" alt="Animated snail-hedgehog creature licking a dripping shell" width="1280" height="1280"><i class="dz" style="--m:url(anim/snail.webp)"></i></div>
</section>

<!-- 3 · PARTNERS -->
<style>

.plogos{{position:relative;aspect-ratio:{_pj["ar"]}}}
@media not ((min-width:900px) and (min-aspect-ratio:1/1)){{section .a.plogos{{max-width:420px}}}}
.plogos img{{position:absolute;height:auto;max-width:none;transition:transform .3s cubic-bezier(.3,1.9,.5,1);transform-origin:50% 60%}}
.plogos img:hover{{transform:scale(1.1) rotate(var(--r))}}
.logo img{{transform-origin:50% 85%}}
.logo:hover img,.logo:focus-visible img{{animation:wig .6s ease-in-out}}
@keyframes wig{{0%,100%{{transform:rotate(0)}}20%{{transform:rotate(-14deg)}}45%{{transform:rotate(11deg)}}70%{{transform:rotate(-6deg)}}88%{{transform:rotate(3deg)}}}}
.ka{{font-family:Karla,Helvetica,Arial,sans-serif;font-size:calc(28 * var(--u));line-height:calc(33.6 * var(--u))}}
</style>
<section id="partners" class="lime cliptop" aria-labelledby="h-partners">
 <div class="e L flip ch" {a(-294.8, -76.9, 1228.5, extra="--cb:251.6;")}><img crossorigin="anonymous" src="anim/dino.webp" alt="Animated green dinosaur in sunglasses breathing fire" width="1024" height="1024"><i class="dz" style="--m:url(anim/dino.webp)"></i></div>
 <div class="fr">
  <h2 id="h-partners" class="a nw an fs" {a(928.1, anton_top(160.2, 73), fs=73)}>PARTNERS</h2>
  <div class="a plogos" {a(_pj["x"], _pj["y"], _pj["w"])} role="list" aria-label="Partners">{PL}</div>
 </div>
</section>

<!-- 4 · BACK CATALOGUE -->
<style>

.small{{font-size:calc(22 * var(--u));line-height:1}}
#rtitle{{font-size:calc(34.6 * var(--u));line-height:1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
#rmeta{{font-size:calc(34.6 * var(--u));line-height:1;white-space:nowrap}}
.body u{{text-decoration:underline;text-underline-offset:calc(5 * var(--u));text-decoration-thickness:calc(1.5 * var(--u))}}
.chips{{display:flex}}
.chips button{{height:calc(41 * var(--u));width:calc(var(--cw) * var(--u));margin-right:calc(var(--cg) * var(--u));padding:calc(4 * var(--u)) 0 0;border:0;background:none;position:relative;z-index:0;color:#fff;font:400 calc(34.6 * var(--u))/1 'Merchant Copy',monospace;cursor:pointer;white-space:nowrap}}
.chips button::before{{content:"";position:absolute;inset:0;z-index:-1;background:url(img/tape-black.png) center/100% 100% no-repeat;filter:brightness(1.9)}}
.chips button[aria-pressed=true]{{color:#000}}
.chips button[aria-pressed=true]::before{{background-image:url(img/tape-lime.png);filter:none}}
.chips button:hover{{color:var(--lime)}}.chips button[aria-pressed=true]:hover{{color:#000}}
.flow{{height:calc(900 * var(--u));perspective:calc(1300 * var(--u));outline:none;touch-action:none;cursor:grab;user-select:none}}
.roo{{color:inherit;text-decoration:underline;text-underline-offset:.12em;transition:color .15s}}.roo:hover,.roo:focus-visible{{color:var(--lime)}}
.flow:focus-visible{{outline:2px dashed var(--lime);outline-offset:-4px}}
/* Fade the cover flow out at the top and bottom, like the roster. Delete this line to remove. */
.flow{{-webkit-mask:linear-gradient(#0000,#000 15%,#000 85%,#0000);mask:linear-gradient(#0000,#000 15%,#000 85%,#0000)}}
.cv{{position:absolute;left:0;top:calc(273.5 * var(--u));width:calc(348 * var(--u));height:calc(348 * var(--u));border:0;padding:0;background:#222 center/cover no-repeat;transition:transform .55s cubic-bezier(.2,.8,.2,1),filter .55s,opacity .35s;display:grid;place-items:center;color:#fff;font:400 calc(90 * var(--u)) Anton,sans-serif;cursor:pointer}}
.cv.disc{{background-size:88%;background-color:#111}}
.panel{{height:calc(774.5 * var(--u))}}
.panel button{{position:absolute;left:calc(31.5 * var(--u));width:calc(48 * var(--u));height:calc(48 * var(--u));border-radius:50%;border:calc(2 * var(--u)) solid #fff;background:none;color:#fff;cursor:pointer;display:grid;place-items:center;padding:0}}
.panel button svg{{width:calc(14 * var(--u))}}
.panel button:hover{{border-color:var(--lime);color:var(--lime)}}
.trk{{position:absolute;left:calc(52.5 * var(--u));top:calc(90.5 * var(--u));width:calc(6.5 * var(--u));height:calc(574 * var(--u));background:#efefef;border-radius:99px;cursor:pointer}}
.trk::before{{content:"";position:absolute;inset:calc(-6 * var(--u)) calc(-10 * var(--u))}}
.fill{{position:absolute;left:0;top:0;width:100%;background:var(--lime);border-radius:99px}}
.knob{{position:absolute;left:50%;width:calc(15.5 * var(--u));height:calc(15.5 * var(--u));margin:calc(-7.75 * var(--u)) 0 0 calc(-7.75 * var(--u));border-radius:50%;background:var(--lime)}}
.strip a{{position:absolute;top:0;bottom:0}}
#mixbuy[hidden],#buy[hidden]{{display:none!important}}
#mixbuy.sconly{{clip-path:inset(0 38.7% 0 0)}}#mixbuy.sconly #mxmc{{display:none}}
@media not ((min-width:900px) and (min-aspect-ratio:1/1)){{#releases #mixbuy.a.strip{{max-width:132px}}}}
</style>
<section id="releases" class="dark" aria-labelledby="h-rel">
 <div class="fr">
  <h2 id="h-rel" class="a nw an fs lab" {a(70.7, anton_top(155.5, 73.17), fs=73.17)}>BACK CATALOGUE</h2>
  <p class="a body" {a(69, ar_top(213.8, 28.13, 37.5), 511)}>From the first digital EPs to sold-out vinyl, the Jambutek back catalogue maps a decade of Sri Lanka’s electronic underground. Each release brings together producers from the island and around the world, with a one-of-a-kind cover by artist and illustrator, <a class="roo" href="https://www.behance.net/rooamarasinghe" target="_blank" rel="noopener" title="Ruwangi Amarasinghe on Behance">Roo</a>.</p>
  <div class="a nw mc small lab" {a(70.5, mc_top(520.5, 22))}>SELECTED</div>
  <div class="a an" id="rtitle" {a(70.5, anton_top(561.7, 34.6), 720)} aria-live="polite"></div>
  <div class="a mc" id="rmeta" {a(70.3, mc_top(590.6, 34.6))}></div>
  <div class="a nw mc small lab" {a(70.5, mc_top(645.4, 22))}>LISTEN/BUY</div>
  <div class="a stores strip" id="buy" {a(70, 664, 619)}><img src="img/stores-5.png" alt="Beatport, Bandcamp, Spotify, Apple Music, SoundCloud"></div>
  <div class="a stores strip" id="mixbuy" {a(70, 664, 194.7)} hidden><img src="img/stores-mix.png" alt="SoundCloud, Mixcloud"><a id="mxsc" target="_blank" rel="noopener" style="left:0;width:61.3%"></a><a id="mxmc" target="_blank" rel="noopener" style="left:78.8%;width:21.2%"></a></div>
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

.roster{{list-style:none;margin:0;padding:0;font-family:'Merchant Copy','Courier New',monospace;font-size:calc(36 * var(--u));line-height:calc(38 * var(--u));white-space:nowrap}}
.roster b{{font-family:Anton,Impact,'Arial Narrow',sans-serif;font-weight:400;letter-spacing:.02em;font-size:calc(29 * var(--u));margin-right:0}}
.roster span{{font-size:calc(24 * var(--u));margin-left:calc(9 * var(--u))}}
/* SCROLLING CREDITS: two columns, each holding a different half of the roster (so no name shows twice); the left crawls up, the right crawls down. Pauses on hover or focus. */
.credits{{height:calc(640 * var(--u));overflow:hidden;-webkit-mask:linear-gradient(#0000,#000 9%,#000 91%,#0000);mask:linear-gradient(#0000,#000 9%,#000 91%,#0000)}}
.credits{{display:flex}}.credits .up{{flex:none;width:calc(328 * var(--u))}}
.reel{{animation:crawl 41s linear infinite}}.reel.down{{animation-duration:39.8s;animation-direction:reverse}}
.credits:hover .reel,.credits:focus .reel{{animation-play-state:paused}}
@keyframes crawl{{to{{transform:translateY(-50%)}}}}
@media (prefers-reduced-motion:reduce){{.credits{{overflow-y:auto}}.reel>ul+ul{{display:none}}}}
</style>
<section id="artists" class="lime cliptop" aria-labelledby="h-art">
 <div class="e L flip ch" {a(-326.8, -178.8, 1200.8, extra="--cb:122;")}><img crossorigin="anonymous" src="anim/bubble.webp" alt="Animated character in a striped scarf blowing a pink bubblegum bubble" width="1024" height="1024"><i class="dz" style="--m:url(anim/bubble.webp)"></i></div>
 <div class="fr">
  <h2 id="h-art" class="a nw an fs" {a(818.2, anton_top(161.7, 73), fs=73)}>ARTIST ROSTER</h2>
  <div class="a credits" {a(818, 204, 602)} tabindex="0" aria-label="Artist roster, scrolling in two columns. Hover or focus to pause."><div class="reel up"><ul class="roster">{rows(col1)}</ul><ul class="roster" aria-hidden="true">{rows(col1)}</ul></div><div class="reel down"><ul class="roster">{rows(col2)}</ul><ul class="roster" aria-hidden="true">{rows(col2)}</ul></div></div>
 </div>
</section>

<!-- 6 · XTRA FUN -->
<style>

.thumb{{background:#191919;height:calc(226.5 * var(--u))}}
.thumb{{overflow:hidden}}
.thumb img{{position:absolute;inset:0;width:100%;height:100%;max-width:none;object-fit:cover;opacity:0;animation:tf 12s infinite}}
.thumb img:first-child{{opacity:1}}
.thumb img:nth-child(2){{animation-delay:4s}}.thumb img:nth-child(3){{animation-delay:8s}}
.thumb+.thumb img{{animation-duration:12s}}.thumb+.thumb img:nth-child(1){{animation-delay:2s}}.thumb+.thumb img:nth-child(2){{animation-delay:6s}}.thumb+.thumb img:nth-child(3){{animation-delay:10s}}
@keyframes tf{{0%{{opacity:0}}6%{{opacity:1}}33%{{opacity:1}}40%{{opacity:0}}100%{{opacity:0}}}}
.playroom{{display:grid;place-items:center;width:calc(328 * var(--u));height:calc(41 * var(--u));background:url(img/btn-playroom.png) center/100% 100% no-repeat;color:#000;text-decoration:none;font-size:calc(34.6 * var(--u));line-height:1;padding-top:calc(4 * var(--u))}}
.playroom{{transition:transform .28s cubic-bezier(.3,1.9,.5,1)}}
.playroom:hover,.playroom:focus-visible{{background-image:url(img/btn-playroom-pink.png);color:#fff;transform:rotate(-2.5deg) scale(1.05)}}
.spin{{display:flex;align-items:center;gap:calc(16 * var(--u));background:none;border:0;padding:0;color:var(--lime);font:400 calc(63.4 * var(--u))/1 'Merchant Copy',monospace;cursor:pointer}}
.spin .chev.r{{width:calc(21 * var(--u));height:calc(37 * var(--u))}}
.spin:hover{{color:#fff}}
#slots{{border:0;background:transparent;color-scheme:normal}}
</style>
<section id="studio" class="dark" aria-labelledby="h-fun">
 <div class="fr">
  <h2 id="h-fun" class="a nw an fs lab" {a(73.7, anton_top(162.6, 73.17), fs=73.17)}>XTRA FUN</h2>
  <p class="a body" {a(72, ar_top(220.9, 28.13, 37.5), 668)}>The Playroom is a little browser-based hangout for up to six players. Wander a neon arcade of playable games, from pinball to the slot machine, and hunt for label easter eggs and other odd little things hidden around the room.</p>
  <div class="a nw mc small lab" {a(72.5, mc_top(464.5, 22))}>BROWSER BASED EXPERIENCE / 6-PLAYER MULTIPLAYER / 6 MINI-GAMES</div>
  <div class="a thumb" {a(72, 485.5, 287.5)}><img src="img/play-slot.jpg" alt="The Playroom: the Jambutek slot machine in a dark arcade"><img src="img/play-arcade.jpg" alt="Dino Run and Insta Kill arcade cabinets" loading="lazy"><img src="img/play-decks.jpg" alt="DJ decks under a neon jambu sign" loading="lazy"></div>
  <div class="a thumb" {a(378, 485.5, 288)}><img src="img/play-booth.jpg" alt="The light booth with lasers over a lit dance floor"><img src="img/play-pinball.jpg" alt="Pinball and whack-a-mole machines in the fog" loading="lazy"><img src="img/play-floor.jpg" alt="The dance floor lit pink, teal and blue" loading="lazy"></div>
  <a class="a playroom mc" {a(72, 750)} href="#playroom">CHECK OUT THE PLAYROOM</a>
  <button class="a spin nw" id="spin" {a(405, mc_top(787, 63.4))}>OR JUST SPIN {right}</button>
  <iframe class="a" id="slots" {a(slot['x'], slot['y'], slot['w'], extra=f"height:calc({slot['h']} * var(--u))")} src="slots.html?embed" title="Jambutek slot machine: pull the lever to spin" loading="lazy" allow="autoplay"></iframe>
 </div>
</section>

<!-- 7 · FOOTER -->
<style>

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
footer .giant{{color:var(--lime)}}

</style>
<footer id="more" class="dark cliptop" style="position:relative">
 <div class="e R flip ch" {a(-141.4, -113.6, 828.9)}><img crossorigin="anonymous" src="anim/cat.webp" alt="Animated blue cat twirling an umbrella and holding a teddy bear" width="1024" height="1024"><i class="dz" style="--m:url(anim/cat.webp)"></i></div>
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
html += open('/home/claude/site2/app.tpl.js').read().replace('__DATA__', json.dumps(rels))
open('/home/claude/site2/index.html', 'w').write(html)
open('/home/claude/site2/data.json', 'w').write(json.dumps(rels))
print('ok', slot)
