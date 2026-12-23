"""
step.din.ge — პოსტებისა და სახელმძღვანელოების ილუსტრაციები.

  python _illustrations/gen.py            # ყველა სურათი
  python _illustrations/gen.py nmap ssh   # მხოლოდ ესენი (სახელის ნაწილითაც)

ყოველი სცენა SVG-ში იხატება (ქვემოთ, scenes['posts/...']), Chrome-ი მას PNG-ად
„აფოტოებს“, Pillow კი WebP-ად ინახავს: assets/images/<გასაღები>.webp
ახალი პოსტისთვის: დაამატე სცენა, გაუშვი სკრიპტი და პოსტში ჩაწერე
image: "assets/images/posts/<სახელი>.webp"
"""
import os, sys, shutil, subprocess, tempfile, time

W, H = 1200, 675
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INK = '#1B2428'; PAPER = '#FFFDF8'; TEAL = '#0E6E66'; MINT = '#7FD1C3'
AMBER = '#E5B94C'; CORAL = '#E8735A'; GREEN = '#6CC08B'; MUTED = '#A9B5B2'

THEMES = {
    'web':   dict(bg='#DCEBE6', grid='#C7DED6', acc=TEAL,      ink=INK),
    'git':   dict(bg='#F3E3D3', grid='#E8D2BC', acc='#B4530F', ink=INK),
    'net':   dict(bg='#1B2428', grid='#25323A', acc=MINT,      ink='#E8EEEC'),
    'linux': dict(bg='#ECE6D6', grid='#DDD5C1', acc=TEAL,      ink=INK),
    'env':   dict(bg='#E6E2F2', grid='#D6D0EA', acc='#4C3F91', ink=INK),
}

FONT = ("<style>@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700"
        "&amp;family=Noto+Sans+Georgian:wght@100..900&amp;display=swap');"
        "text{font-family:'JetBrains Mono',Consolas,monospace;font-variant-ligatures:none}</style>")


def svg(theme, body, label):
    t = THEMES[theme]
    grid = ''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}"/>' for x in range(0, W + 1, 40))
    grid += ''.join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(0, H + 1, 40))
    chip_w = 26 + len(label) * 13
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{FONT}'
            f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>'
            f'<g stroke="{t["grid"]}" stroke-width="1">{grid}</g>{body}'
            f'<rect x="48" y="{H-84}" width="{chip_w}" height="40" rx="20" fill="{t["acc"]}"/>'
            f'<text x="{48+chip_w/2}" y="{H-57}" text-anchor="middle" font-size="20" font-weight="700" '
            f'fill="{t["bg"] if theme != "net" else INK}">{label}</text></svg>')


def window(x, y, w, h, dark=False, title=''):
    fill = INK if dark else PAPER
    bar = '#26323A' if dark else '#ECE6D6'
    s = (f'<rect x="{x+10}" y="{y+14}" width="{w}" height="{h}" rx="18" fill="#000" opacity=".12"/>'
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{fill}"/>'
         f'<path d="M{x} {y+18}a18 18 0 0 1 18-18h{w-36}a18 18 0 0 1 18 18v26h-{w}z" fill="{bar}"/>')
    for i, c in enumerate((CORAL, AMBER, GREEN)):
        s += f'<circle cx="{x+26+i*22}" cy="{y+22}" r="7" fill="{c}"/>'
    if title:
        s += f'<text x="{x+w/2}" y="{y+29}" text-anchor="middle" font-size="16" fill="{MUTED if dark else "#5A6468"}">{title}</text>'
    return s


def lines(x, y, widths, color, gap=26, h=10):
    return ''.join(f'<rect x="{x}" y="{y+i*gap}" width="{w}" height="{h}" rx="5" fill="{color}"/>' for i, w in enumerate(widths))


def txt(x, y, s, size=22, fill=INK, weight=400, anchor='start'):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>'


def keycap(x, y, label, w=96, h=96, acc=None, size=30):
    face = acc or PAPER
    tc = PAPER if acc else INK
    return (f'<rect x="{x}" y="{y+8}" width="{w}" height="{h}" rx="16" fill="#000" opacity=".18"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{face}" stroke="{INK}" stroke-opacity=".15"/>'
            + txt(x + w / 2, y + h / 2 + size * .35, label, size, tc, 700, 'middle'))


def arrow(x1, y1, x2, y2, color, width=5):
    import math
    a = math.atan2(y2 - y1, x2 - x1); L = 18
    p1 = (x2 - L * math.cos(a - .45), y2 - L * math.sin(a - .45))
    p2 = (x2 - L * math.cos(a + .45), y2 - L * math.sin(a + .45))
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>'
            f'<path d="M{x2} {y2}L{p1[0]:.1f} {p1[1]:.1f}L{p2[0]:.1f} {p2[1]:.1f}z" fill="{color}"/>')


def cloud(cx, cy, s, fill):
    return (f'<g transform="translate({cx} {cy}) scale({s})"><path d="M-90 40h180a50 50 0 0 0 0-100 70 70 0 0 0-130-20'
            f' 55 55 0 0 0-50 120z" fill="{fill}"/></g>')


def folder(x, y, w, h, fill, label, lc=INK):
    return (f'<path d="M{x} {y+14}a12 12 0 0 1 12-12h{w*0.32}l16 16h{w*0.68-40}a12 12 0 0 1 12 12v{h-30}a12 12 0 0 1-12 12h-{w-24}'
            f'a12 12 0 0 1-12-12z" fill="{fill}"/>' + txt(x + 20, y + h - 18, label, 20, lc, 700))


scenes = {}

# 1. OnLine Edit — markdown რედაქტორი და შედეგი
b = window(150, 90, 900, 470, title='prose.io')
b += f'<line x1="600" y1="134" x2="600" y2="560" stroke="#E2DCCB" stroke-width="2"/>'
b += txt(190, 190, '# Hello, Jekyll', 26, TEAL, 700) + txt(190, 240, '**bold** _italic_', 22, '#5A6468')
b += txt(190, 285, '- list item', 22, '#5A6468') + txt(190, 330, '- [link](/)', 22, '#5A6468') + txt(190, 375, '```bash', 22, '#B4530F')
b += lines(640, 165, [300], INK, h=22) + lines(640, 215, [360, 330, 250], '#C9D3D0') + lines(640, 310, [180, 160], TEAL)
b += f'<rect x="640" y="372" width="360" height="110" rx="12" fill="{INK}"/>' + lines(664, 400, [200, 260, 140], '#4A5A60')
b += f'<g transform="translate(980 120) rotate(40)"><rect x="-14" y="-90" width="28" height="150" rx="6" fill="{AMBER}"/><path d="M-14 60h28l-14 34z" fill="{INK}"/></g>'
scenes['posts/posts_online_edit'] = svg('web', b, 'markdown → html')

# 2. NvChad — ედიტორი
b = window(120, 80, 960, 480, dark=True, title='nvim')
b += f'<rect x="120" y="124" width="230" height="392" fill="#151D21"/>'
for i, (w, c) in enumerate([(120, MINT), (150, MUTED), (110, MUTED), (170, AMBER), (130, MUTED), (90, MUTED), (140, MUTED)]):
    b += f'<rect x="{150+(20 if i else 0)}" y="{160+i*40}" width="{w}" height="12" rx="6" fill="{c}" opacity="{1 if i in (0,3) else .6}"/>'
toks = [[(60, '#C8A4F5'), (140, MINT), (80, MUTED)], [(40, MUTED), (100, AMBER), (160, '#E8EEEC')],
        [(40, MUTED), (40, MUTED), (120, '#F0A35E'), (90, MINT)], [(80, '#C8A4F5'), (200, '#E8EEEC')],
        [(40, MUTED), (140, AMBER)], [(60, '#C8A4F5'), (110, MINT), (130, '#E8EEEC')], [(40, MUTED), (40, MUTED), (180, '#F0A35E')],
        [(90, '#E8EEEC')]]
for r, row in enumerate(toks):
    x = 420
    b += txt(380, 172 + r * 42, str(r + 1), 16, '#4A5A60', anchor='end')
    for w, c in row:
        b += f'<rect x="{x}" y="{160+r*42}" width="{w}" height="14" rx="7" fill="{c}"/>'; x += w + 14
b += f'<rect x="120" y="516" width="960" height="44" fill="#26323A"/><rect x="120" y="516" width="130" height="44" fill="{GREEN}"/>'
b += txt(185, 545, 'NORMAL', 18, INK, 700, 'middle') + txt(280, 545, 'init.lua', 18, MUTED) + txt(1050, 545, 'lua  42:8', 18, MUTED, anchor='end')
scenes['posts/nvchad'] = svg('env', b, 'NvChad')

# 3. საიტი ადვილად — repo → Actions → Pages
def card(x, y, w, h, title, inner):
    return (f'<rect x="{x+8}" y="{y+12}" width="{w}" height="{h}" rx="22" fill="#000" opacity=".1"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="{PAPER}"/>' + inner + txt(x + w / 2, y + h - 30, title, 24, INK, 700, 'middle'))
gear = ''.join(f'<rect x="-14" y="-78" width="28" height="30" rx="6" fill="{TEAL}" transform="rotate({a})"/>' for a in range(0, 360, 45))
b = card(90, 170, 280, 300, 'repo', lines(130, 220, [200, 160, 180, 120], '#C9D3D0', gap=34, h=14) + f'<rect x="130" y="365" width="120" height="34" rx="10" fill="{GREEN}"/>')
b += card(460, 170, 280, 300, 'Actions', f'<g transform="translate(600 300)">{gear}<circle r="58" fill="{TEAL}"/><circle r="24" fill="{PAPER}"/></g>')
b += card(830, 170, 280, 300, 'Pages', f'<rect x="860" y="205" width="220" height="150" rx="10" fill="#DCEBE6"/>' + lines(880, 228, [120, 170, 150], TEAL, gap=30, h=14)
          + f'<circle cx="1060" cy="345" r="30" fill="{GREEN}"/><path d="M1046 345l10 10 18-20" stroke="{PAPER}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
b += arrow(385, 320, 445, 320, INK) + arrow(755, 320, 815, 320, INK)
scenes['posts/ease_site'] = svg('web', b, 'github pages')

# 4. ლოკალური Jekyll — ტერმინალი + localhost
b = window(70, 110, 560, 380, dark=True, title='bash')
b += txt(100, 200, '$ bundle exec jekyll serve', 22, '#E8EEEC') + txt(100, 245, 'Generating... done', 20, MUTED)
b += txt(100, 285, 'Server address:', 20, MUTED) + txt(100, 325, 'http://127.0.0.1:4000', 22, MINT, 700) + txt(100, 375, 'Server running...', 20, GREEN)
b += window(660, 150, 480, 380)
b += f'<rect x="690" y="200" width="420" height="36" rx="18" fill="#ECE6D6"/>' + txt(712, 225, 'localhost:4000', 18, '#5A6468')
b += f'<rect x="690" y="260" width="420" height="90" rx="10" fill="#DCEBE6"/>' + lines(712, 285, [200, 280], TEAL, gap=30, h=14)
b += lines(690, 375, [400, 360, 380, 220], '#C9D3D0', gap=28, h=12)
b += arrow(600, 330, 680, 330, TEAL, 6)
scenes['posts/local-jekyll'] = svg('web', b, 'jekyll serve')

# 5. Sway Maps — $mod + F2
b = keycap(170, 150, '$mod', 200, 120, size=34) + txt(420, 230, '+', 60, INK, 700, 'middle') + keycap(470, 150, 'F2', 120, 120, acc='#4C3F91', size=40)
b += arrow(640, 210, 740, 210, INK, 6)
b += window(770, 110, 330, 220, title='browser') + lines(800, 180, [270, 220, 250], '#C9D3D0', gap=32, h=14)
b += f'<rect x="170" y="370" width="930" height="90" rx="16" fill="{INK}"/>'
b += txt(205, 425, '<tspan fill="#C8A4F5">bindsym</tspan> <tspan fill="#7FD1C3">$mod+F2</tspan> <tspan fill="#E8EEEC">exec google-chrome-stable</tspan>', 26)
scenes['posts/maps'] = svg('env', b, '~/.config/sway')

# 6. Hosting — ღრუბელი, სერვერი, სამყარო
b = cloud(600, 250, 1.9, PAPER)
for i in range(3):
    b += f'<rect x="510" y="{205+i*44}" width="180" height="34" rx="8" fill="{INK}"/><circle cx="535" cy="{222+i*44}" r="6" fill="{GREEN}"/>'
    b += f'<rect x="555" y="{217+i*44}" width="110" height="10" rx="5" fill="#4A5A60"/>'
for gx in (220, 980):
    b += (f'<circle cx="{gx}" cy="430" r="70" fill="none" stroke="#B4530F" stroke-width="6"/>'
          f'<ellipse cx="{gx}" cy="430" rx="30" ry="70" fill="none" stroke="#B4530F" stroke-width="5"/>'
          f'<line x1="{gx-70}" y1="430" x2="{gx+70}" y2="430" stroke="#B4530F" stroke-width="5"/>')
b += f'<path d="M290 410 Q400 330 470 320" stroke="{INK}" stroke-width="4" fill="none" stroke-dasharray="10 10"/>'
b += f'<path d="M910 410 Q800 330 730 320" stroke="{INK}" stroke-width="4" fill="none" stroke-dasharray="10 10"/>'
b += txt(600, 420, 'username.github.io', 30, INK, 700, 'middle')
scenes['posts/github_hosting'] = svg('git', b, 'free hosting')

# 7. skel — /etc/skel → home
b = folder(120, 220, 300, 200, TEAL, '/etc/skel', PAPER)
b += txt(150, 300, '.bashrc', 20, PAPER) + txt(150, 330, '.zshrc', 20, PAPER) + txt(150, 360, '.config/', 20, PAPER)
for i, name in enumerate(('/home/luka', '/home/giorgi', '/home/ana')):
    y = 110 + i * 165
    b += folder(780, y, 300, 130, PAPER, name)
    b += f'<path d="M430 320 C600 320 600 {y+65} 770 {y+65}" stroke="{INK}" stroke-width="4" fill="none"/>'
    b += arrow(740, y + 65, 772, y + 65, INK, 4)
scenes['posts/skel'] = svg('linux', b, 'useradd -m')

# 8. nmap — რადარი
cx, cy = 600, 320
b = ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{MINT}" stroke-opacity=".35" stroke-width="2"/>' for r in (70, 140, 210, 280))
b += f'<line x1="{cx-290}" y1="{cy}" x2="{cx+290}" y2="{cy}" stroke="{MINT}" stroke-opacity=".25"/><line x1="{cx}" y1="{cy-290}" x2="{cx}" y2="{cy+290}" stroke="{MINT}" stroke-opacity=".25"/>'
b += f'<path d="M{cx} {cy}L{cx+280} {cy}A280 280 0 0 0 {cx+198} {cy-198}z" fill="{MINT}" opacity=".25"/>'
b += f'<line x1="{cx}" y1="{cy}" x2="{cx+280}" y2="{cy}" stroke="{MINT}" stroke-width="4"/>'
for (dx, dy, ip) in [(150, -120, '.1'), (-190, -60, '.12'), (90, 170, '.27'), (-110, 150, '.40'), (230, -20, '.105')]:
    b += f'<circle cx="{cx+dx}" cy="{cy+dy}" r="11" fill="{AMBER}"/>' + txt(cx + dx + 20, cy + dy + 7, '192.168.1' + ip, 18, '#E8EEEC')
b += f'<circle cx="{cx}" cy="{cy}" r="10" fill="{MINT}"/>'
b += txt(1150, 80, '$ nmap -sn 192.168.1.0/24', 22, MINT, 700, 'end')
scenes['posts/nmap'] = svg('net', b, 'nmap')

# 9. dig — DNS ხე
def node(x, y, label, fill=PAPER, tc=INK, w=None):
    w = w or 30 + len(label) * 16
    return f'<rect x="{x-w/2}" y="{y-28}" width="{w}" height="56" rx="14" fill="{fill}"/>' + txt(x, y + 8, label, 24, tc, 700, 'middle')
b = txt(60, 80, '$ dig pf.din.ge', 24, MINT, 700)
pts = [(250, 170, '.'), (450, 270, 'ge.'), (650, 370, 'din.ge.'), (880, 470, 'pf.din.ge.')]
for (x1, y1, _), (x2, y2, _) in zip(pts, pts[1:]):
    b += f'<path d="M{x1} {y1+28} V{y2} H{x2-70}" stroke="{MINT}" stroke-width="3" fill="none" stroke-opacity=".6"/>'
for i, (x, y, l) in enumerate(pts):
    b += node(x, y, l, MINT if i == 3 else PAPER)
b += f'<rect x="640" y="530" width="500" height="56" rx="14" fill="none" stroke="{AMBER}" stroke-width="3"/>'
b += txt(890, 566, 'CNAME → avtotrainer.github.io', 22, AMBER, 700, 'middle')
scenes['posts/dig'] = svg('net', b, 'DNS')

# 10. ბრძანების ვიჯეტები — zsh + Ctrl
b = window(130, 70, 940, 300, dark=True, title='zsh')
b += txt(165, 170, '<tspan fill="#7FD1C3">~/projects</tspan> <tspan fill="#C8A4F5">main</tspan> <tspan fill="#E8EEEC">❯ git commit -m "update"</tspan>', 26)
b += txt(165, 230, '(reverse-i-search)`git\': git push origin main', 22, MUTED)
for i, (k, d) in enumerate([('^A', 'begin'), ('^E', 'end'), ('^W', 'word'), ('^R', 'search')]):
    x = 150 + i * 235
    b += keycap(x, 420, k, 120, 100, acc=TEAL if i == 3 else None, size=36) + txt(x + 135, 480, d, 22, INK, 700)
scenes['posts/cmd-widgets'] = svg('linux', b, 'zsh widgets')

# 11. NvChad ნავიგაცია — h j k l + გაყოფილი ფანჯრები
b = keycap(150, 260, 'h') + keycap(260, 260, 'j') + keycap(370, 260, 'k') + keycap(480, 260, 'l')
b += keycap(150, 130, 'Ctrl', 206, 96, acc='#4C3F91', size=28) + txt(390, 190, '+', 48, INK, 700, 'middle')
b += keycap(150, 400, 'Space', 426, 80, size=26)
b += f'<rect x="690" y="110" width="420" height="400" rx="18" fill="{INK}"/>'
b += f'<rect x="706" y="126" width="190" height="368" rx="10" fill="#26323A"/><rect x="908" y="126" width="186" height="178" rx="10" fill="#26323A" stroke="{GREEN}" stroke-width="3"/><rect x="908" y="316" width="186" height="178" rx="10" fill="#26323A"/>'
b += lines(724, 150, [120, 90, 140, 100, 70, 130], '#4A5A60', gap=30, h=10) + lines(926, 150, [110, 130, 80], MINT, gap=30, h=10) + lines(926, 340, [120, 90, 110], '#4A5A60', gap=30, h=10)
scenes['posts/chad-navigation'] = svg('env', b, 'keymaps')

# 12. add → commit → push
steps = [('git add', 200), ('git commit', 520), ('git push', 840)]
b = ''
for i, (label, x) in enumerate(steps):
    b += f'<rect x="{x-120}" y="160" width="240" height="90" rx="20" fill="{INK if i == 1 else PAPER}"/>'
    b += txt(x, 215, label, 26, PAPER if i == 1 else INK, 700, 'middle')
    if i < 2: b += arrow(x + 130, 205, x + 190, 205, INK, 5)
b += cloud(1060, 215, .65, '#B4530F')
b += f'<line x1="140" y1="420" x2="960" y2="420" stroke="{INK}" stroke-width="6"/>'
for i, x in enumerate(range(160, 961, 160)):
    b += f'<circle cx="{x}" cy="420" r="20" fill="{"#B4530F" if i == 5 else PAPER}" stroke="{INK}" stroke-width="6"/>'
b += f'<path d="M480 420 C520 360 600 360 640 360 H800 C840 360 870 380 900 410" stroke="{TEAL}" stroke-width="5" fill="none"/>'
b += txt(960, 480, 'main', 22, INK, 700, 'middle') + txt(700, 345, './gitu', 22, TEAL, 700, 'middle')
scenes['posts/add-comit-push'] = svg('git', b, 'add · commit · push')

# 13. TCP/IP — ფენები
layers = [('Application', 'HTTP · DNS · SSH', MINT), ('Transport', 'TCP · UDP', '#9FC6F0'), ('Internet', 'IP · ICMP', AMBER), ('Link', 'Ethernet · Wi-Fi', '#F0A35E')]
b = ''
for i, (n, p, c) in enumerate(layers):
    y = 90 + i * 115
    b += f'<rect x="200" y="{y}" width="620" height="92" rx="16" fill="{c}"/>' + txt(232, y + 58, n, 30, INK, 700) + txt(790, y + 56, p, 22, INK, 400, 'end')
b += f'<rect x="900" y="110" width="200" height="64" rx="12" fill="{PAPER}"/>' + txt(1000, 151, 'packet', 22, INK, 700, 'middle')
b += arrow(1000, 190, 1000, 520, MINT, 6)
scenes['posts/tcp-ip'] = svg('net', b, 'TCP/IP')

# 14. GitHub HTTPS — ფაირვოლი, 22 დაბლოკილი, 443 გადის
b = ''
for r in range(8):
    for c in range(3):
        off = 0 if r % 2 == 0 else 35
        b += f'<rect x="{520+off+c*70-35*(r%2)}" y="{90+r*58}" width="64" height="50" rx="6" fill="#B4530F" opacity=".85"/>'
b += window(70, 210, 300, 220, title='school') + lines(100, 290, [220, 180, 200], '#C9D3D0', gap=32, h=14)
b += arrow(380, 250, 500, 250, INK, 5) + f'<circle cx="440" cy="250" r="0"/>'
b += f'<circle cx="440" cy="200" r="26" fill="{CORAL}"/><path d="M428 188l24 24M452 188l-24 24" stroke="{PAPER}" stroke-width="6" stroke-linecap="round"/>' + txt(430, 150, 'SSH :22', 22, INK, 700, 'middle')
b += arrow(380, 420, 860, 420, TEAL, 6)
b += f'<circle cx="620" cy="420" r="28" fill="{GREEN}"/><path d="M606 420l10 10 18-20" stroke="{PAPER}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
b += txt(800, 470, 'HTTPS :443', 24, INK, 700, 'middle')
b += cloud(1000, 400, .9, INK) + txt(1000, 410, 'github.com', 22, PAPER, 700, 'middle')
scenes['posts/ghub_https'] = svg('git', b, 'git over https')

# 15. SSH — გასაღები და ორი კომპიუტერი
b = f'<rect x="90" y="170" width="300" height="200" rx="16" fill="{PAPER}"/><rect x="110" y="190" width="260" height="160" rx="8" fill="#26323A"/>'
b += f'<path d="M60 370h360l-30 40H90z" fill="{MUTED}"/>' + txt(130, 240, '$ ssh-keygen', 20, MINT) + txt(130, 275, '-t ed25519', 20, '#E8EEEC')
for i in range(3):
    b += f'<rect x="830" y="{160+i*80}" width="280" height="66" rx="12" fill="{PAPER}"/><circle cx="860" cy="{193+i*80}" r="9" fill="{GREEN}"/>'
    b += f'<rect x="885" y="{187+i*80}" width="180" height="12" rx="6" fill="#C9D3D0"/>'
b += f'<line x1="430" y1="280" x2="800" y2="280" stroke="{MINT}" stroke-width="4" stroke-dasharray="14 12"/>'
b += (f'<g transform="translate(615 270)"><circle cx="-60" cy="0" r="52" fill="none" stroke="{AMBER}" stroke-width="16"/>'
      f'<rect x="-10" y="-9" width="150" height="18" rx="6" fill="{AMBER}"/><rect x="95" y="9" width="16" height="30" rx="4" fill="{AMBER}"/>'
      f'<rect x="122" y="9" width="16" height="22" rx="4" fill="{AMBER}"/></g>')
b += txt(600, 470, 'id_ed25519.pub', 26, '#E8EEEC', 700, 'middle')
scenes['posts/ssh'] = svg('net', b, 'ssh')



# ───────────────────────── სახელმძღვანელოები ─────────────────────────
THEMES['py'] = dict(bg='#F4EBC9', grid='#E9DDB0', acc='#2F5D8C', ink=INK)
BLUE = '#2F5D8C'


def geo(x, y, s, size=40, fill=INK, weight=600, anchor='start'):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" '
            f'style="font-family:\'Noto Sans Georgian\',sans-serif">{s}</text>')


# Google შრიფტი — ქართული ასოები და შრიფტის ნიმუში
b = f'<rect x="110" y="110" width="560" height="420" rx="24" fill="{PAPER}"/>'
b += geo(150, 330, 'ა ბ გ დ', 150, INK, 600) + geo(150, 430, 'ქართული შრიფტი', 44, TEAL, 600)
b += txt(150, 170, 'Noto Sans Georgian', 22, '#5A6468', 700)
b += f'<rect x="730" y="150" width="380" height="64" rx="14" fill="{INK}"/>' + txt(755, 192, '&lt;link href="fonts.', 20, MINT)
b += f'<rect x="730" y="240" width="380" height="200" rx="14" fill="{INK}"/>'
b += txt(755, 285, 'body {', 20, '#E8EEEC') + txt(780, 325, 'font-family:', 20, '#C8A4F5') + txt(800, 365, '"Noto Sans', 20, AMBER) + txt(800, 400, ' Georgian";', 20, AMBER)
b += txt(755, 430, '}', 20, '#E8EEEC')
scenes['guides/google_fonts'] = svg('web', b, 'google fonts')

# ცვალებადი შრიფტები — ერთი ასო, სხვადასხვა სისქე
b = ''
for i, w in enumerate((100, 300, 500, 700, 900)):
    b += geo(150 + i * 200, 330, 'ა', 190, INK, w, 'middle') + txt(150 + i * 200, 400, str(w), 22, TEAL, 700, 'middle')
b += f'<rect x="150" y="470" width="800" height="10" rx="5" fill="#C7DED6"/><rect x="150" y="470" width="560" height="10" rx="5" fill="{TEAL}"/>'
b += f'<circle cx="710" cy="475" r="22" fill="{PAPER}" stroke="{TEAL}" stroke-width="6"/>' + txt(1000, 484, 'wght', 24, INK, 700)
scenes['guides/variable_fonts'] = svg('web', b, 'variable fonts')

# Manjaro i3 — ფილებად დალაგებული ფანჯრები
b = f'<rect x="100" y="70" width="1000" height="490" rx="16" fill="{INK}"/><rect x="100" y="70" width="1000" height="40" rx="16" fill="#151D21"/>'
for i, c in enumerate((MINT, '#4A5A60', '#4A5A60', '#4A5A60')):
    b += f'<rect x="{120+i*46}" y="80" width="36" height="22" rx="5" fill="{c}"/>' + txt(138 + i * 46, 97, str(i + 1), 15, INK if i == 0 else MUTED, 700, 'middle')
b += txt(1080, 97, '12:30  ▮▮▮▯', 16, MUTED, 400, 'end')
b += f'<rect x="114" y="122" width="480" height="424" rx="8" fill="#26323A" stroke="{MINT}" stroke-width="3"/>'
b += txt(134, 160, '$ sudo pacman -Syu', 20, MINT) + txt(134, 195, ':: Synchronizing...', 18, MUTED) + txt(134, 228, ' core      up to date', 18, MUTED)
b += f'<rect x="606" y="122" width="480" height="206" rx="8" fill="#26323A"/>' + lines(630, 150, [300, 380, 260, 320, 200], '#4A5A60', gap=30, h=10)
b += f'<rect x="606" y="340" width="234" height="206" rx="8" fill="#26323A"/><rect x="852" y="340" width="234" height="206" rx="8" fill="#26323A"/>'
b += lines(626, 370, [170, 120, 150], '#4C3F91', gap=30, h=10) + lines(872, 370, [140, 180, 100], AMBER, gap=30, h=10)
scenes['guides/i3'] = svg('env', b, 'i3wm')

# Jekyll — Markdown ფაილები → _site
b = ''
for i, n in enumerate(('index.md', '_config.yml', '_posts/')):
    y = 130 + i * 130
    b += f'<path d="M110 {y}h200l40 40v70h-240z" fill="{PAPER}"/><path d="M310 {y}v40h40z" fill="#C7DED6"/>' + txt(130, y + 80, n, 20, INK, 700)
b += f'<g transform="translate(600 320)">{gear}<circle r="58" fill="{TEAL}"/><circle r="24" fill="#DCEBE6"/></g>'
b += txt(600, 450, 'jekyll build', 24, INK, 700, 'middle')
b += arrow(370, 320, 520, 320, INK) + arrow(680, 320, 790, 320, INK)
b += folder(810, 220, 300, 200, INK, '_site/', PAPER) + txt(840, 300, 'index.html', 18, MINT) + txt(840, 330, 'blog/', 18, MINT) + txt(840, 360, 'assets/', 18, MINT)
scenes['guides/jekyll'] = svg('web', b, 'jekyll')

# NvimTree — ფაილების ხე
b = window(140, 70, 920, 500, dark=True, title='NvimTree')
tree = [(0, '▾ portfolio/', MINT), (1, '▾ _posts/', MINT), (2, '2025-03-01-ssh.md', '#E8EEEC'), (2, '2024-06-04-nmap.md', AMBER),
        (1, '▸ assets/', MINT), (1, '_config.yml', '#E8EEEC'), (1, 'index.md', '#E8EEEC'), (1, 'Gemfile', MUTED)]
for i, (d, n, c) in enumerate(tree):
    if i == 3: b += f'<rect x="152" y="{140+i*44}" width="420" height="40" rx="6" fill="#26323A"/>'
    b += txt(180 + d * 34, 168 + i * 44, n, 22, c, 700 if '/' in n else 400)
b += f'<line x1="600" y1="114" x2="600" y2="570" stroke="#26323A" stroke-width="2"/>'
for i, (k, d) in enumerate((('a', 'create'), ('r', 'rename'), ('d', 'delete'), ('Enter', 'open'))):
    b += keycap(650, 150 + i * 100, k, 120 if k == 'Enter' else 80, 76, acc='#4C3F91' if i == 0 else None, size=24) + txt(800, 198 + i * 100, d, 22, '#E8EEEC', 700)
scenes['guides/nvimtree'] = svg('env', b, 'nvim-tree')

# SSL/TLS — ბოქლომი და სერტიფიკატი
b = f'<rect x="120" y="230" width="520" height="70" rx="35" fill="{PAPER}"/>'
b += f'<g transform="translate(170 265)"><rect x="-16" y="-6" width="32" height="26" rx="5" fill="{GREEN}"/><path d="M-10 -6v-8a10 10 0 0 1 20 0v8" stroke="{GREEN}" stroke-width="5" fill="none"/></g>'
b += txt(205, 274, 'https://pf.din.ge', 26, INK, 700)
b += f'<rect x="720" y="120" width="380" height="290" rx="16" fill="{PAPER}"/><rect x="740" y="140" width="340" height="250" rx="10" fill="none" stroke="{AMBER}" stroke-width="3"/>'
b += txt(910, 195, 'CERTIFICATE', 24, INK, 700, 'middle') + lines(790, 225, [240, 200, 220], '#C9D3D0', gap=30, h=10)
b += f'<circle cx="1010" cy="350" r="34" fill="{AMBER}"/><path d="M992 378l-10 46 28-16 28 16-10-46" fill="{CORAL}"/>'
b += txt(800, 360, "Let's Encrypt", 18, '#5A6468', 700)
b += arrow(650, 265, 710, 265, MINT, 5) + txt(120, 380, 'TLS 1.3 · 443', 24, MINT, 700)
scenes['guides/ssltcl'] = svg('net', b, 'SSL/TLS')

# ZSH გარემო — ფერადი prompt
b = window(110, 90, 980, 400, dark=True, title='zsh')
segs = [('  avto ', TEAL, PAPER), (' ~/portfolio ', '#4C3F91', PAPER), ('  master ', AMBER, INK)]
x = 140
for t, bg, fg in segs:
    w = len(t) * 15 + 20
    b += f'<path d="M{x} 160h{w}l18 22-18 22h-{w}z" fill="{bg}"/>' + txt(x + 10, 190, t, 22, fg, 700); x += w + 8
b += txt(x + 20, 190, '❯', 26, GREEN, 700)
b += txt(140, 260, 'git st<tspan fill="#4A5A60">atus</tspan>', 24, '#E8EEEC') + txt(140, 300, '# ავტოშევსება და ისტორია', 20, MUTED)
b += f'<rect x="140" y="330" width="380" height="120" rx="10" fill="#26323A"/>' + txt(160, 370, 'status   stash', 20, MINT) + txt(160, 405, 'switch   show', 20, MUTED)
b += f'<rect x="560" y="330" width="490" height="120" rx="10" fill="#26323A"/>' + txt(580, 370, 'plugins=(git', 20, '#C8A4F5') + txt(600, 405, 'zsh-autosuggestions)', 20, AMBER)
scenes['guides/szh'] = svg('linux', b, 'oh-my-zsh')

# PIP — პაკეტები ტერმინალში
b = window(130, 300, 560, 250, dark=True, title='bash')
b += txt(160, 390, '$ pip install -U pip', 24, '#E8EEEC') + txt(160, 430, 'Successfully installed', 20, GREEN) + txt(160, 465, 'pip-25.3', 20, AMBER, 700)
for i, (n, x, y) in enumerate((('requests', 150, 100), ('numpy', 360, 60), ('flask', 560, 110))):
    b += (f'<g transform="translate({x} {y}) rotate({(-8, 6, -4)[i]})"><path d="M0 30l80-30 80 30v70l-80 30-80-30z" fill="{(BLUE, AMBER, TEAL)[i]}"/>'
          f'<path d="M0 30l80 30 80-30M80 60v70" stroke="{PAPER}" stroke-opacity=".5" stroke-width="3" fill="none"/></g>')
    b += txt(x + 80, y + 165, n, 20, INK, 700, 'middle')
b += f'<rect x="760" y="140" width="340" height="380" rx="16" fill="{PAPER}"/>' + txt(790, 190, 'requirements.txt', 22, BLUE, 700)
for i, l in enumerate(('requests==2.32', 'numpy>=2.1', 'flask', 'rich')):
    b += txt(790, 250 + i * 50, l, 22, INK)
scenes['guides/pip'] = svg('py', b, 'pip')

# ვირტუალური გარემო — იზოლირებული ყუთი
b = f'<rect x="90" y="90" width="560" height="440" rx="28" fill="none" stroke="{BLUE}" stroke-width="5" stroke-dasharray="18 12"/>'
b += txt(120, 140, '.venv/', 28, BLUE, 700)
for i, (n, c) in enumerate((('flask 3.1', TEAL), ('requests', BLUE), ('pytest', AMBER), ('rich', CORAL))):
    b += f'<rect x="{130+(i%2)*250}" y="{190+(i//2)*150}" width="220" height="110" rx="16" fill="{c}"/>' + txt(240 + (i % 2) * 250, 255 + (i // 2) * 150, n, 22, PAPER if c != AMBER else INK, 700, 'middle')
b += window(700, 170, 420, 280, dark=True, title='bash')
b += txt(725, 260, '$ python -m venv .venv', 18, '#E8EEEC') + txt(725, 300, '$ source .venv/bin/', 18, '#E8EEEC') + txt(725, 330, '  activate', 18, '#E8EEEC')
b += txt(725, 380, '<tspan fill="#7FD1C3">(.venv)</tspan> $', 20, '#E8EEEC', 700)
scenes['guides/venv'] = svg('py', b, 'venv')

# Linux-ების მიმოხილვა — დისტრიბუტივები დანიშნულებით
b = f'<rect x="510" y="80" width="180" height="70" rx="35" fill="{INK}"/>' + txt(600, 125, 'Linux', 28, PAPER, 700, 'middle')
cols = [('desktop', ('Ubuntu', 'Mint', 'Manjaro'), TEAL), ('server', ('Debian', 'Oracle', 'Rocky'), '#B4530F'), ('security', ('Kali', 'Parrot'), '#4C3F91')]
for i, (k, ds, c) in enumerate(cols):
    x = 210 + i * 390
    b += f'<path d="M600 150 C600 200 {x} 190 {x} 230" stroke="{INK}" stroke-width="3" fill="none"/>'
    b += f'<rect x="{x-120}" y="230" width="240" height="56" rx="14" fill="{c}"/>' + txt(x, 267, k, 24, PAPER, 700, 'middle')
    for j, d in enumerate(ds):
        b += f'<rect x="{x-100}" y="{310+j*66}" width="200" height="50" rx="12" fill="{PAPER}"/>' + txt(x, 343 + j * 66, d, 22, INK, 700, 'middle')
scenes['guides/linux_intro'] = svg('linux', b, 'distros')

# ამ საიტის შაბლონი — საიტის კარკასი და _config.yml
b = window(90, 90, 560, 470)
b += f'<rect x="120" y="150" width="500" height="40" rx="8" fill="#DCEBE6"/><circle cx="145" cy="170" r="12" fill="{TEAL}"/>' + lines(400, 165, [50, 50, 50], TEAL, gap=0, h=10)
b += lines(120, 225, [300, 240], INK, gap=36, h=18) + f'<rect x="460" y="220" width="160" height="160" rx="16" fill="#C7DED6"/>'
for i in range(3):
    b += f'<rect x="{120+i*170}" y="410" width="160" height="120" rx="12" fill="#F1ECE0"/>' + lines(136 + i * 170, 430, [110, 80], '#A9B5B2', gap=22, h=8)
b += f'<rect x="700" y="130" width="410" height="390" rx="16" fill="{INK}"/>' + txt(730, 175, '_config.yml', 20, MUTED, 700)
for i, (k, v) in enumerate((('title:', ' ავთანდილი'), ('email:', ' ...'), ('navigation:', ''), ('  - title:', ' ბლოგი'), ('    url:', ' /blog/'), ('collections:', ''))):
    b += txt(730, 225 + i * 46, f'<tspan fill="#C8A4F5">{k}</tspan><tspan fill="#E5B94C" style="font-family:\'Noto Sans Georgian\'">{v}</tspan>', 22)
scenes['guides/this_site'] = svg('web', b, 'jekyll theme')

# KeyCode (xev) — კლავიატურა და კოდი
b = ''
row = ['Esc', 'F1', 'F2', 'F3', 'F4', 'F5', 'F6', 'F7', 'F8']
for i, k in enumerate(row):
    b += keycap(110 + i * 112, 110, k, 96, 80, acc='#4C3F91' if k == 'F5' else None, size=24)
for r, n in enumerate((10, 10)):
    for i in range(n):
        b += f'<rect x="{110+i*100+r*30}" y="{230+r*80}" width="86" height="66" rx="12" fill="{PAPER}" opacity=".75"/>'
b += f'<rect x="300" y="420" width="800" height="150" rx="16" fill="{INK}"/>' + txt(330, 465, '$ xev | grep keycode', 22, MINT, 700)
b += txt(330, 510, 'state 0x0, keycode 71 (keysym 0xffc2, F5)', 22, '#E8EEEC') + txt(330, 548, 'bindcode 71 exec ...', 22, AMBER)
scenes['guides/xev'] = svg('env', b, 'xev')


# Markdown — ტექსტი მარცხნივ, შედეგი მარჯვნივ
b = window(90, 90, 470, 450, title='index.md')
for i, (t, c) in enumerate((('# ჩემი სკოლა', TEAL), ('', INK), ('**მუქი** _დახრილი_', INK), ('', INK), ('- ინფორმატიკა', INK), ('- მათემატიკა', INK), ('', INK), ('[ბმული](https://...)', BLUE))):
    if t: b += geo(120, 190 + i * 40, t, 24, c, 600 if i == 0 else 400)
b += arrow(580, 315, 640, 315, INK, 6)
b += window(660, 90, 450, 450, title='index.html')
b += geo(690, 200, 'ჩემი სკოლა', 40, INK, 800)
b += geo(690, 260, '<tspan font-weight="800">მუქი</tspan> <tspan font-style="italic">დახრილი</tspan>', 24, INK, 400)
b += f'<circle cx="700" cy="312" r="5" fill="{INK}"/><circle cx="700" cy="352" r="5" fill="{INK}"/>'
b += geo(718, 320, 'ინფორმატიკა', 24, INK, 400) + geo(718, 360, 'მათემატიკა', 24, INK, 400)
b += geo(690, 420, 'ბმული', 24, TEAL, 600) + f'<rect x="690" y="428" width="74" height="3" fill="{TEAL}"/>'
scenes['guides/markdown'] = svg('web', b, 'markdown')

# SSH 443 — დაკეტილი 22-ე კარი და ღია 443
b = f'<rect x="470" y="70" width="260" height="500" rx="16" fill="#26323A"/>' + txt(600, 115, 'firewall', 22, MUTED, 700, 'middle')
b += f'<rect x="510" y="170" width="180" height="120" rx="12" fill="{CORAL}"/>' + txt(600, 245, ':22', 40, PAPER, 700, 'middle')
b += f'<rect x="510" y="350" width="180" height="120" rx="12" fill="none" stroke="{MINT}" stroke-width="4" stroke-dasharray="12 10"/>' + txt(600, 400, ':443', 40, MINT, 700, 'middle')
b += f'<rect x="80" y="230" width="260" height="170" rx="14" fill="{PAPER}"/>' + txt(105, 290, '$ git push', 24, INK, 700) + txt(105, 330, 'school wi-fi', 20, '#5A6468')
b += arrow(345, 260, 500, 230, CORAL, 5) + f'<path d="M430 220l20 20M450 220l-20 20" stroke="{CORAL}" stroke-width="6" stroke-linecap="round"/>'
b += arrow(345, 380, 880, 470, MINT, 6)
b += cloud(1020, 480, .9, PAPER) + txt(1020, 490, 'ssh.github.com', 20, INK, 700, 'middle')
b += f'<rect x="820" y="120" width="320" height="150" rx="12" fill="#151D21"/>' + txt(845, 165, 'Host github.com', 20, '#C8A4F5') + txt(865, 200, 'Hostname ssh.github.com', 18, '#E8EEEC') + txt(865, 235, 'Port 443', 20, MINT, 700)
scenes['posts/ssh-443'] = svg('net', b, 'ssh :443')

# CSS-ის საწყისები — იგივე HTML სტილის გარეშე და სტილით
b = window(70, 110, 400, 400, title='index.html')
b += txt(100, 200, 'გამარჯობა!', 30, INK, 700) + txt(100, 240, 'მთავარი ჩემ შესახებ', 18, '#1A0DAB')
b += lines(100, 280, [320, 300, 330, 200], '#C9D3D0', gap=26, h=8)
b += lines(100, 400, [300, 280, 150], '#C9D3D0', gap=26, h=8)
b += f'<rect x="500" y="200" width="200" height="190" rx="16" fill="{INK}"/>' + txt(520, 245, '.card {', 20, '#C8A4F5', 700)
b += txt(540, 280, 'padding', 18, MINT) + txt(540, 310, 'radius', 18, MINT) + txt(540, 340, 'color', 18, AMBER) + txt(520, 372, '}', 20, '#C8A4F5', 700)
b += arrow(705, 295, 745, 295, INK, 5)
b += window(760, 90, 380, 440, title='style.css ✓')
b += f'<rect x="760" y="134" width="380" height="396" fill="#F6F3EA"/>'
b += geo(790, 195, 'გამარჯობა!', 28, INK, 800)
for i, w in enumerate((70, 90, 80)):
    b += f'<rect x="{790 + i * 100}" y="215" width="{w}" height="10" rx="5" fill="{TEAL}"/>'
for i in range(2):
    b += f'<rect x="{790 + i * 165}" y="255" width="150" height="240" rx="16" fill="{PAPER}" stroke="#E2DCCB"/>'
    b += f'<rect x="{806 + i * 165}" y="272" width="118" height="70" rx="10" fill="{(MINT, AMBER)[i]}"/>' + lines(806 + i * 165, 362, [110, 90, 100, 70], '#C9D3D0', gap=24, h=8)
scenes['guides/css-basics'] = svg('web', b, 'css')

# HTML-ის საწყისები — ტეგები და მათი შედეგი
b = window(80, 100, 520, 430, dark=True, title='index.html')
for i, (t, c, ind) in enumerate((('&lt;body&gt;', '#C8A4F5', 0), ('&lt;h1&gt;', AMBER, 1), ('გამარჯობა!', '#E8EEEC', 2), ('&lt;/h1&gt;', AMBER, 1), ('&lt;p&gt;', AMBER, 1), ('ჩემი გვერდი', '#E8EEEC', 2), ('&lt;/p&gt;', AMBER, 1), ('&lt;/body&gt;', '#C8A4F5', 0))):
    b += (geo if ord(t[0]) > 1000 else txt)(115 + ind * 34, 190 + i * 40, t, 22, c, 400)
b += arrow(620, 315, 680, 315, INK, 6)
b += window(700, 140, 420, 340, title='ბრაუზერი')
b += geo(735, 250, 'გამარჯობა!', 40, INK, 800) + geo(735, 305, 'ჩემი გვერდი', 24, INK, 400)
b += f'<rect x="735" y="345" width="150" height="90" rx="10" fill="{MINT}"/><path d="M745 425l40-45 30 30 20-20 40 35z" fill="{TEAL}"/>'
scenes['guides/html-basics'] = svg('web', b, 'html')

# Git-ის საწყისები — commit-ების ჯაჭვი
b = ''
xs = (200, 420, 640, 860)
for x1, x2 in zip(xs, xs[1:]):
    b += f'<line x1="{x1}" y1="300" x2="{x2}" y2="300" stroke="#B4530F" stroke-width="8"/>'
for i, (x, h, m) in enumerate(zip(xs, ('7b1e004', 'a3f9c21', 'c44d0e9', 'e12f7a3'), ('პირველი', 'მეორე', 'ფოტო', 'ბოლო'))):
    b += f'<circle cx="{x}" cy="300" r="34" fill="{PAPER}" stroke="#B4530F" stroke-width="8"/>'
    b += txt(x, 380, h, 20, '#5A6468', 400, 'middle') + geo(x, 415, m, 22, INK, 600, 'middle')
b += f'<rect x="790" y="140" width="140" height="56" rx="28" fill="#B4530F"/>' + txt(860, 176, 'HEAD', 24, PAPER, 700, 'middle')
b += arrow(860, 200, 860, 255, '#B4530F', 5)
b += f'<rect x="960" y="250" width="180" height="100" rx="14" fill="{INK}"/>' + txt(1050, 295, 'git', 26, MINT, 700, 'middle') + txt(1050, 328, 'commit', 22, '#E8EEEC', 400, 'middle')
b += window(150, 470, 520, 110, dark=True) + txt(180, 548, '$ git log --oneline', 24, MINT, 700)
scenes['guides/git-basics'] = svg('git', b, 'git')

# ტერმინალი — საქაღალდეების ხე და ბრძანებები
b = window(80, 90, 560, 460, dark=True, title='bash')
for i, (t, c) in enumerate((('~$ pwd', MINT), ('/home/luka', '#E8EEEC'), ('~$ mkdir school', MINT), ('~$ cd school', MINT), ('~/school$ ls', MINT), ('math  informatics', '#E8EEEC'), ('~/school$ _', MINT))):
    b += txt(115, 190 + i * 48, t, 24, c, 700 if c == MINT else 400)
b += folder(720, 120, 200, 110, TEAL, '~', PAPER)
b += f'<path d="M760 235 V470 M760 330 H800 M760 470 H800" stroke="{INK}" stroke-width="4" fill="none"/>'
b += folder(800, 280, 230, 100, AMBER, 'school')
b += folder(800, 420, 230, 100, '#D8D0BC', 'Documents')
scenes['guides/terminal'] = svg('linux', b, 'terminal')

# Python — პირველი პროგრამა
b = window(90, 90, 560, 450, title='hello.py')
code = ((0, 'name', BLUE, ' = input("რა გქვია? ")'), (0, 'print', BLUE, '("გამარჯობა,", name)'), (0, '', INK, ''), (0, 'if', '#B4530F', ' age &lt; 18:'), (1, 'print', BLUE, '("მოსწავლე ხარ")'))
for i, (ind, k, c, r) in enumerate(code):
    if k: b += txt(120 + ind * 48, 200 + i * 50, f'<tspan fill="{c}" font-weight="700">{k}</tspan><tspan xml:space="preserve">{r}</tspan>', 22, INK, 400)
b += arrow(670, 315, 730, 315, INK, 6)
b += window(750, 150, 380, 330, dark=True, title='python hello.py')
b += geo(780, 240, 'რა გქვია? ლუკა', 22, '#E8EEEC', 400) + geo(780, 290, 'გამარჯობა, ლუკა', 22, MINT, 600) + geo(780, 340, 'მოსწავლე ხარ', 22, AMBER, 600)
scenes['guides/python-start'] = svg('py', b, 'python')

# Windows-ის ტერმინალი — bash და PowerShell გვერდიგვერდ
b = window(70, 110, 500, 400, dark=True, title='bash')
for i, (t, c) in enumerate((('$ pwd', MINT), ('/home/luka', '#E8EEEC'), ('$ ls -a', MINT), ('$ cp a.txt b.txt', MINT), ('$ rm b.txt', MINT), ('$ cat a.txt', MINT))):
    b += txt(100, 200 + i * 48, t, 22, c, 700 if c == MINT else 400)
b += f'<rect x="570" y="270" width="60" height="70" rx="10" fill="{PAPER}"/>' + txt(600, 318, '=', 40, '#4C3F91', 700, 'middle')
b += window(630, 110, 500, 400, title='PowerShell')
b += f'<rect x="630" y="154" width="500" height="356" fill="#012456"/><path d="M630 492v0a18 18 0 0 0 18 18h464a18 18 0 0 0 18-18v0z" fill="#012456"/>'
for i, (t, c) in enumerate((('PS C:\\> Get-Location', '#F5F5A0'), ('C:\\Users\\luka', '#E8EEEC'), ('PS C:\\> ls -Force', '#F5F5A0'), ('PS C:\\> Copy-Item', '#F5F5A0'), ('PS C:\\> Remove-Item', '#F5F5A0'), ('PS C:\\> Get-Content', '#F5F5A0'))):
    b += txt(655, 200 + i * 48, t, 20, c, 700 if c != '#E8EEEC' else 400)
scenes['guides/windows-terminal'] = svg('env', b, 'bash ↔ powershell')

# NixOS — ერთი ფაილი → აწყობა → თაობები
b = window(70, 110, 470, 420, title='configuration.nix')
for i, (ind, t, c) in enumerate(((0, '{', INK), (1, 'systemPackages = [', TEAL), (2, 'git htop firefox', INK), (1, '];', TEAL), (1, 'openssh.enable', TEAL), (2, '= true;', INK), (0, '}', INK))):
    b += txt(100 + ind * 28, 200 + i * 42, t, 22, c, 700 if c == TEAL else 400)
b += f'<rect x="575" y="275" width="200" height="90" rx="14" fill="{INK}"/>' + txt(675, 312, 'nixos-', 20, MINT, 700, 'middle') + txt(675, 342, 'rebuild', 20, MINT, 700, 'middle')
b += arrow(545, 320, 570, 320, INK, 5) + arrow(780, 320, 820, 320, INK, 5)
for i, (g, c) in enumerate((('#41  ✓', MINT), ('#40', PAPER), ('#39', PAPER), ('#38', PAPER))):
    y = 130 + i * 100
    b += f'<rect x="840" y="{y}" width="290" height="80" rx="14" fill="{c}" stroke="#C9BFA6" stroke-width="2"/>' + txt(870, y + 50, 'generation ' + g, 22, INK, 700 if i == 0 else 400)
b += f'<path d="M1135 170 C1185 180 1185 260 1142 268" stroke="{CORAL}" stroke-width="4" fill="none"/><path d="M1156 256l-14 12 17 8" stroke="{CORAL}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
b += txt(985, 560, 'rollback: #41 → #40', 20, CORAL, 700, 'middle')
scenes['guides/nixos'] = svg('linux', b, 'nixos')

# ───────────────────────── გენერაცია ─────────────────────────
def chrome():
    for p in (r'C:\Program Files\Google\Chrome\Application\chrome.exe', r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
              shutil.which('google-chrome') or '', shutil.which('chromium') or ''):
        if p and os.path.exists(p): return p
    sys.exit('Chrome/Edge ვერ ვიპოვე')


def main():
    from PIL import Image
    want = sys.argv[1:]
    todo = {k: v for k, v in scenes.items() if not want or any(w in k for w in want)}
    tmp = tempfile.mkdtemp(prefix='illus-').replace('\\', '/')
    browser = chrome()
    for key, body in todo.items():
        name = key.replace('/', '_')
        svg_path, png_path = f'{tmp}/{name}.svg', f'{tmp}/{name}.png'
        with open(svg_path, 'w', encoding='utf-8') as f: f.write(body)
        subprocess.run([browser, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                        f'--window-size={W},{H}', '--virtual-time-budget=5000', f'--user-data-dir={tmp}/profile',
                        f'--screenshot={png_path}', 'file:///' + svg_path], capture_output=True, timeout=120)
        for _ in range(60):  # Chrome-ი ზოგჯერ ფაილს გვიან წერს
            if os.path.exists(png_path) and os.path.getsize(png_path) > 0: break
            time.sleep(0.5)
        time.sleep(0.5)
        out = os.path.join(ROOT, 'assets', 'images', key + '.webp')
        os.makedirs(os.path.dirname(out), exist_ok=True)
        Image.open(png_path).convert('RGB').save(out, quality=86, method=6)
        print(f'{key:28} {os.path.getsize(out)//1024:3} KB')
    shutil.rmtree(tmp, ignore_errors=True)


if __name__ == '__main__':
    main()
