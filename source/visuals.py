from pathlib import Path
from math import sin, cos, pi

def make_assets(root):
    root.mkdir(exist_ok=True)
    for n in (100,200,300,400):
        k=n//100
        s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" role="img" aria-label="Reference configuration illustration">', '''<defs><linearGradient id="bg" x2="0" y2="1"><stop stop-color="#293e49"/><stop offset="1" stop-color="#101b23"/></linearGradient><linearGradient id="top" x2="1" y2="1"><stop stop-color="#a9b4ba"/><stop offset=".4" stop-color="#62757e"/><stop offset="1" stop-color="#354953"/></linearGradient><linearGradient id="front" x2="0" y2="1"><stop stop-color="#40545e"/><stop offset="1" stop-color="#17252d"/></linearGradient><pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#9bb0bd" stroke-opacity=".10"/></pattern></defs><rect width="800" height="500" fill="url(#bg)"/><rect width="800" height="500" fill="url(#grid)"/><ellipse cx="420" cy="386" rx="292" ry="55" fill="#080e12" opacity=".5"/>''']
        for i in range(k):
            y=265-i*48
            s.append(f'<g transform="translate(0 {y})"><path d="M135 0L435 -112 677 -25 375 88Z" fill="url(#top)" stroke="#9babb3"/><path d="M135 0V43L375 132V88Z" fill="url(#front)" stroke="#627985"/><path d="M375 88V132L677 19V-25Z" fill="#253842" stroke="#627985"/>')
            for j in range(18):
                x=150+j*11; yy=(x-135)*.371
                s.append(f'<path d="M{x} {yy+7}v25" stroke="#101e25" stroke-width="5"/><path d="M{x+3} {yy+7}v25" stroke="#83959c" stroke-opacity=".45"/>')
            for j in range(5):
                x=400+j*47; yy=88-(x-375)*.374
                s.append(f'<path d="M{x} {yy+9}l29 -11v19l-29 11z" fill="#101a21" stroke="#72848b"/><path d="M{x+5} {yy+12}l19 -7" stroke="#b6d47b" stroke-width="1.5"/>')
            s.append('<path d="M175 -4L435 -101 632 -30 374 67Z" fill="none" stroke="#d5dfe0" stroke-opacity=".45"/><path d="M190 -10L430 -100" stroke="#b6d47b" stroke-width="2"/><circle cx="151" cy="9" r="3" fill="#b8c5ca"/><circle cx="363" cy="90" r="3" fill="#b8c5ca"/></g>')
        s.append(f'<g fill="#a9bcc6" font-family="monospace" font-size="13"><text x="26" y="33">HAVEN / REFERENCE FAMILY {n}</text><text x="26" y="473">GENERALIZED ASSEMBLY · GEN 04</text><text x="774" y="473" text-anchor="end">RC-{n} / FIG. 01</text></g><path d="M26 45H774M26 451H774" stroke="#90a6b2" stroke-opacity=".4"/></svg>')
        (root/f'rc-{n}.svg').write_text(''.join(s))
    s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 600"><defs><radialGradient id="b"><stop stop-color="#354b59"/><stop offset="1" stop-color="#101c25"/></radialGradient><pattern id="g" width="25" height="25" patternUnits="userSpaceOnUse"><path d="M25 0H0V25" fill="none" stroke="#91a7b5" stroke-opacity=".14"/></pattern></defs><rect width="900" height="600" fill="url(#b)"/><rect width="900" height="600" fill="url(#g)"/>']
    for i,label in enumerate(['AE','ARL','SCL','RIC','FS']):
        y=95+i*78; c='#c3dc8c' if i==2 else '#8ca8b8'
        s.append(f'<g transform="translate(0 {y})" stroke="{c}" stroke-width="1.3"><path d="M120 75L440 -45 735 65 414 185Z" fill="#233b48" fill-opacity=".88"/><path d="M120 75v10l294 110 321 -120v-10M414 185v10" fill="none"/>')
        for j in range(1,9): s.append(f'<path d="M{120+j*35.55} {75-j*13.33}l295 110 M{120+j*32.77} {75+j*12.22}l320 -120" opacity=".4"/>')
        s.append(f'</g><path d="M735 {y+65}h55" stroke="{c}"/><text x="801" y="{y+69}" font-family="monospace" font-size="14" fill="{c}">{label}</text>')
    s.append('<g fill="#9eb3c0" font-family="monospace" font-size="12"><text x="25" y="30">HAVEN / GENERALIZED ARCHITECTURE</text><text x="875" y="575" text-anchor="end">DHLAB-AR-001 · GEN 04</text></g></svg>')
    # scale down the layered drawing to leave space below the lowest layer
    svg=''.join(s).replace('viewBox="0 0 900 600"','viewBox="0 0 900 660"').replace('height="600"','height="660"').replace('y="575"','y="635"')
    (root/'haven-architecture.svg').write_text(svg)
