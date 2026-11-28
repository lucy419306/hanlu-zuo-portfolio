"""Regenerate index.html from the PDF-derived pages.json and fixed PDF coordinates."""
from pathlib import Path
import html
import json

ROOT = Path(__file__).parent
pages = json.loads((ROOT / 'pages.json').read_text(encoding='utf-8'))
W, H = 1440, 810

def hit(x, y, w, h, href, label):
    return (f'<a href="{html.escape(href, quote=True)}" aria-label="{html.escape(label, quote=True)}" '
            f'tabindex="0"><rect class="hit" x="{x}" y="{y}" width="{w}" height="{h}" '
            f'fill="transparent"/></a>')

def external(x, y, w, h, href, label):
    return hit(x,y,w,h,href,label).replace('<a href=', '<a target="_blank" rel="noopener noreferrer" href=', 1)

def replacement(x, y, w, h, href, label, lines, font_size=19, center=False):
    # Mask only the original printed URL region; all coordinates are PDF points.
    a = external(x,y,w,h,href,label)
    a = a.replace('<rect class="hit"', f'<rect fill="white" x="{x}" y="{y}" width="{w}" height="{h}"/><rect class="hit"', 1)
    anchor = 'middle' if center else 'start'
    tx = x + w/2 if center else x+3
    start_y = y + (h-(len(lines)*font_size*1.12))/2 + font_size
    text = ''.join(f'<text x="{tx}" y="{start_y+j*font_size*1.12:.1f}" text-anchor="{anchor}" '
                   f'font-family="Arial, Helvetica, sans-serif" font-size="{font_size}" fill="#666" '
                   f'text-decoration="underline">{html.escape(line)}</text>' for j,line in enumerate(lines))
    return a.replace('</a>', text+'</a>')

overlays = {i: [] for i in range(1,23)}
contents = [
    (96,210,590,105,4,'Redesigning the Physics Lab Experience'),
    (96,354,590,103,7,'Human Autonomy Restoration Center'),
    (96,498,590,105,11,'Scalp Localization Headgear & Diagnosis System'),
    (749,209,640,39,14,'Creative Technical Communication'),
    (749,259,640,140,15,'Performance & Stage Design'),
    (749,409,640,35,17,'Game Design & Development'),
    (749,458,640,92,18,'Visual Art'),
    (749,596,640,66,21,'Music & Songwriting'),
    (749,728,640,38,22,'To Be Continued'),
]
for x,y,w,h,target,label in contents:
    overlays[3].append(hit(x,y,w,h,f'#page-{target:02d}',f'跳转到第 {target} 页：{label}'))

overlays[7] += [
    '<rect x="523" y="740" width="369" height="31" fill="white"/>',
    external(570,705,273,34,'https://lucy419306.github.io/art/','Experience the Project：Human Autonomy Restoration Center'),
]
overlays[17] += [
    replacement(7,286,82,190,'https://lucy419306.github.io/how-did-i-die/','Play the Game：How Did I Die?',['Play the','Game'],19,True),
    replacement(1335,313,85,215,'https://lucy419306.github.io/animal-breakout/','Play the Game：Animal Breakout',['Play the','Game'],19,True),
]
overlays[21] += [
    '<rect x="37" y="609" width="275" height="30" fill="white"/>',
    '<rect x="1075" y="618" width="254" height="30" fill="white"/>',
    external(37,577,191,32,'https://163cn.tv/blJYc51X','Listen to the Song：When the Rain Stops, Let’s Play Volleyball'),
    external(1075,585,185,33,'https://163cn.tv/blJXRsLv','Listen to the Song：i Do'),
]

media = {
  11: '<div class="media gif-frame" style="left:89.403%;top:64.617%;width:8.542%;height:26.852%;"><img src="assets/media/original/dense_cap_deeper_occipital_remove_free_compress_v2_8.gif" loading="lazy" alt="Scalp localization headgear animation"/></div>',
  14: '<div class="media" data-video="assets/media/original/8b7d915e77105b7769e5f51030fbdfbc.mp4" data-poster="assets/media/posters/film.png" data-label="播放 Creative Technical Communication 科幻电影" style="left:1.910%;top:31.185%;width:36.097%;height:36.111%;"><button class="media-trigger" type="button" aria-label="播放 Creative Technical Communication 科幻电影"></button></div><button class="text-trigger" data-play-target="#page-14 .media-trigger" style="left:12.75%;top:67.20%;width:11.60%;height:3.20%;" type="button" aria-label="Watch the Film：播放科幻电影"></button>',
  17: '<div class="media" data-video="assets/media/original/trailer.mp4" data-poster="assets/media/posters/game.png" data-label="播放 How Did I Die? 游戏宣传视频" style="left:7.021%;top:15.877%;width:37.604%;height:37.593%;"><button class="media-trigger" type="button" aria-label="播放 How Did I Die? 游戏宣传视频"></button></div>',
}

parts = ['<!doctype html><html lang="en"><head><meta charset="utf-8">',
         '<meta name="viewport" content="width=device-width, initial-scale=1">',
         '<meta name="description" content="Hanlu Zuo — selected works in UX Research & Design">',
         '<title>Hanlu Zuo — Portfolio</title>',
         '<link rel="icon" href="data:,">',
         '<link rel="stylesheet" href="styles.css">',
         '<link rel="preload" as="image" href="assets/pages/01.png">',
         '</head><body><main id="portfolio">']
for page in pages:
    n = page['number']
    svg = '' if not overlays[n] else (f'<svg class="overlay" viewBox="0 0 {W} {H}" preserveAspectRatio="none" '
           f'aria-label="第 {n} 页交互区域">' + ''.join(overlays[n]) + '</svg>')
    text = html.escape(page['text'])
    parts.append(f'<section class="page" id="page-{n:02d}" aria-label="Portfolio page {n} of 22">'
                 f'<img class="page-image" src="assets/pages/{n:02d}.png" alt="" '
                 f'loading="{"eager" if n==1 else "lazy"}" decoding="async" '
                 f'{"fetchpriority=\"high\"" if n==1 else ""}>'
                 f'<div class="sr-only">{text}</div>{media.get(n, "")}{svg}</section>')
parts.append('</main><footer class="site-footer"><a href="portfolio.pdf" download>Download full portfolio PDF</a></footer>')
parts.append('<script src="site.js" defer></script></body></html>')
(ROOT/'index.html').write_text('\n'.join(parts),encoding='utf-8')
print('Wrote index.html with',len(pages),'pages')
