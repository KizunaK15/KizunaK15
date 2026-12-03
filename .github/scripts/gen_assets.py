#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generator aset visual README profil (tema anime villain: crimson + violet).

Hanya memakai pustaka standar Python. Jalankan dari root repositori:
    python3 .github/scripts/gen_assets.py

Variabel lingkungan opsional:
    GH_USER       nama pengguna GitHub (bawaan: KizunaK15)
    GITHUB_TOKEN  menaikkan batas permintaan API GitHub
"""
import json
import os
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import datetime, timezone
from xml.sax.saxutils import escape

USER = os.environ.get("GH_USER", "KizunaK15")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT = "assets"

PANEL = "#12080C"
INK = "#F4E9EC"
MUTED = "#A1929A"
CRIMSON = "#FF2D55"
VIOLET = "#A78BFA"
AMBER = "#FBBF24"
MONO = "ui-monospace,'Cascadia Code',Menlo,Consolas,'DejaVu Sans Mono',monospace"
SANS = "'Segoe UI','Helvetica Neue',Arial,sans-serif"

ICON_CACHE = {}
WRITTEN = []


def write(name, content):
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, name)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(content)
    WRITTEN.append(path)
    print("  [OK]", path)


def http_get(url, accept=None, timeout=20):
    headers = {"User-Agent": "profile-assets-generator"}
    if accept:
        headers["Accept"] = accept
    if TOKEN and "api.github.com" in url:
        headers["Authorization"] = "Bearer " + TOKEN
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8")


# ───────────────────────── Aset statis ─────────────────────────
HEADER = """<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="320" viewBox="0 0 1200 320" role="img" aria-label="Prima Aji Setyawan - Embedded Systems, Autonomous Robotics, Software Engineering">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#0A0508"/>
    <stop offset="0.6" stop-color="#1A0710"/>
    <stop offset="1" stop-color="#2B0A20"/>
  </linearGradient>
  <radialGradient id="moon" cx="0.5" cy="0.5" r="0.5">
    <stop offset="0" stop-color="#FF2D55" stop-opacity="0.85"/>
    <stop offset="0.55" stop-color="#E11D48" stop-opacity="0.3"/>
    <stop offset="1" stop-color="#E11D48" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="slash" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#FF2D55" stop-opacity="0"/>
    <stop offset="0.5" stop-color="#FF2D55" stop-opacity="0.9"/>
    <stop offset="1" stop-color="#7C3AED" stop-opacity="0"/>
  </linearGradient>
  <pattern id="dots" width="14" height="14" patternUnits="userSpaceOnUse">
    <circle cx="2" cy="2" r="1.2" fill="#FF2D55" fill-opacity="0.16"/>
  </pattern>
  <filter id="glow" x="-30%" y="-30%" width="160%" height="160%">
    <feGaussianBlur stdDeviation="4" result="b"/>
    <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <clipPath id="frame"><rect width="1200" height="320" rx="14"/></clipPath>
</defs>
<style>
  .mono{font-family:ui-monospace,'Cascadia Code',Menlo,Consolas,'DejaVu Sans Mono',monospace}
  .sans{font-family:'Segoe UI','Helvetica Neue',Arial,sans-serif}
  .pulse{animation:pulse 4s ease-in-out infinite}
  .blink{animation:blink 6s infinite;transform-box:fill-box;transform-origin:center}
  .gA{animation:gA 5s infinite}
  .gB{animation:gB 5s infinite}
  .r{opacity:0;animation:rot 12s infinite}
  .sweep{animation:sweep 8s linear infinite}
  @keyframes pulse{0%,100%{opacity:.75}50%{opacity:1}}
  @keyframes blink{0%,94%,100%{transform:scaleY(1)}97%{transform:scaleY(.08)}}
  @keyframes gA{0%,91%,100%{transform:translate(0,0)}93%{transform:translate(-5px,1px)}95%{transform:translate(4px,-1px)}97%{transform:translate(-2px,0)}}
  @keyframes gB{0%,91%,100%{transform:translate(0,0)}94%{transform:translate(5px,-1px)}96%{transform:translate(-4px,1px)}98%{transform:translate(2px,0)}}
  @keyframes rot{0%{opacity:0}4%{opacity:1}22%{opacity:1}26%{opacity:0}100%{opacity:0}}
  @keyframes sweep{0%{transform:translateX(-1400px)}100%{transform:translateX(1400px)}}
</style>
<g clip-path="url(#frame)">
  <rect width="1200" height="320" fill="url(#bg)"/>
  <rect width="1200" height="320" fill="url(#dots)"/>
  <text x="900" y="318" font-size="260" font-weight="900" fill="#FF2D55" fill-opacity="0.07" font-family="'Noto Sans JP','Yu Gothic','Hiragino Sans','Meiryo',sans-serif">悪</text>
  <circle cx="990" cy="130" r="175" fill="url(#moon)" class="pulse"/>
  <circle cx="990" cy="130" r="96" fill="#14060C" stroke="#FF2D55" stroke-opacity="0.55" stroke-width="2"/>
  <circle cx="990" cy="130" r="110" fill="none" stroke="#7C3AED" stroke-opacity="0.45" stroke-width="1" stroke-dasharray="4 8"/>
  <g class="blink" filter="url(#glow)">
    <path d="M912 106 Q948 98 982 130 Q946 136 912 106 Z" fill="#FF2D55"/>
    <path d="M1068 106 Q1032 98 998 130 Q1034 136 1068 106 Z" fill="#FF2D55"/>
    <ellipse cx="951" cy="118" rx="3.6" ry="8.5" fill="#0A0508"/>
    <ellipse cx="1029" cy="118" rx="3.6" ry="8.5" fill="#0A0508"/>
  </g>
  <path d="M-20 290 L1220 60" stroke="url(#slash)" stroke-width="1.5" opacity="0.55"/>
  <path d="M-20 312 L1220 96" stroke="#7C3AED" stroke-opacity="0.25" stroke-width="1"/>
  <g class="sweep" opacity="0.5">
    <path d="M0 330 L260 -10" stroke="url(#slash)" stroke-width="3"/>
  </g>
  <g stroke="#FF2D55" stroke-width="2" fill="none" opacity="0.8">
    <path d="M18 46 V18 H46"/>
    <path d="M1182 46 V18 H1154"/>
    <path d="M18 274 V302 H46"/>
    <path d="M1182 274 V302 H1154"/>
  </g>
  <text x="60" y="64" class="mono" font-size="14" letter-spacing="3" fill="#FF2D55">&gt; ACCESS GRANTED // KizunaK15</text>
  <g class="gA" opacity="0.8"><text x="60" y="150" class="sans" font-size="56" font-weight="800" letter-spacing="3" fill="#22D3EE">PRIMA AJI SETYAWAN</text></g>
  <g class="gB" opacity="0.8"><text x="60" y="150" class="sans" font-size="56" font-weight="800" letter-spacing="3" fill="#FF2D55">PRIMA AJI SETYAWAN</text></g>
  <text x="60" y="150" class="sans" font-size="56" font-weight="800" letter-spacing="3" fill="#F4E9EC">PRIMA AJI SETYAWAN</text>
  <text x="62" y="192" class="mono" font-size="15" letter-spacing="2" fill="#F4E9EC">EMBEDDED SYSTEMS // AUTONOMOUS ROBOTICS // SOFTWARE ENGINEERING</text>
  <text x="62" y="232" class="r mono" font-size="17" fill="#FDA4AF" style="animation-delay:0s">&gt; firmware C/C++ on ESP32 &amp; STM32</text>
  <text x="62" y="232" class="r mono" font-size="17" fill="#FDA4AF" style="animation-delay:3s">&gt; ROS 2 + SLAM + Nav2 autonomy</text>
  <text x="62" y="232" class="r mono" font-size="17" fill="#FDA4AF" style="animation-delay:6s">&gt; edge AI on Jetson Xavier NX</text>
  <text x="62" y="232" class="r mono" font-size="17" fill="#FDA4AF" style="animation-delay:9s">&gt; IoT telemetry over MQTT &amp; BLE GATT</text>
  <text x="62" y="288" class="mono" font-size="12" letter-spacing="6" fill="#A78BFA">[ ARCHITECT OF MACHINES ]</text>
</g>
</svg>
"""

DIVIDER = """<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="28" viewBox="0 0 1200 28" role="img" aria-label="pemisah">
<defs>
  <linearGradient id="g" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#FF2D55" stop-opacity="0"/>
    <stop offset="0.5" stop-color="#FF2D55"/>
    <stop offset="1" stop-color="#7C3AED" stop-opacity="0"/>
  </linearGradient>
</defs>
<style>
  .d{animation:pulse 3s ease-in-out infinite}
  @keyframes pulse{0%,100%{opacity:.5}50%{opacity:1}}
</style>
<rect x="0" y="13" width="1200" height="2" fill="url(#g)" class="d"/>
<path d="M600 3 L612 14 L600 25 L588 14 Z" fill="#0A0508" stroke="#FF2D55" stroke-width="2"/>
<path d="M600 9 L606 14 L600 19 L594 14 Z" fill="#FF2D55" class="d"/>
<path d="M560 14 H578 M622 14 H640" stroke="#FF2D55" stroke-width="2" stroke-linecap="round"/>
</svg>
"""

FOOTER = """<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="150" viewBox="0 0 1200 150" role="img" aria-label="Sampai jumpa di arc berikutnya">
<defs>
  <linearGradient id="fb" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#2B0A20"/>
    <stop offset="1" stop-color="#0A0508"/>
  </linearGradient>
  <linearGradient id="fl" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#FF2D55" stop-opacity="0"/>
    <stop offset="0.5" stop-color="#FF2D55"/>
    <stop offset="1" stop-color="#7C3AED" stop-opacity="0"/>
  </linearGradient>
  <pattern id="fd" width="14" height="14" patternUnits="userSpaceOnUse">
    <circle cx="2" cy="2" r="1.2" fill="#FF2D55" fill-opacity="0.14"/>
  </pattern>
  <clipPath id="fr"><rect width="1200" height="150" rx="14"/></clipPath>
</defs>
<style>
  .p{animation:pulse 4s ease-in-out infinite}
  @keyframes pulse{0%,100%{opacity:.6}50%{opacity:1}}
</style>
<g clip-path="url(#fr)">
  <rect width="1200" height="150" fill="url(#fb)"/>
  <rect width="1200" height="150" fill="url(#fd)"/>
  <rect x="0" y="0" width="1200" height="3" fill="url(#fl)" class="p"/>
  <text x="600" y="76" text-anchor="middle" font-family="'Segoe UI','Helvetica Neue',Arial,sans-serif" font-size="30" font-weight="800" letter-spacing="6" fill="#F4E9EC">SAMPAI JUMPA DI ARC BERIKUTNYA</text>
  <text x="600" y="108" text-anchor="middle" font-family="ui-monospace,'Cascadia Code',Menlo,Consolas,monospace" font-size="13" letter-spacing="2" fill="#A1929A">// terbuka untuk kolaborasi: embedded · robotika · IoT</text>
  <path d="M120 54 L132 66 L120 78 L108 66 Z" fill="#FF2D55" class="p"/>
  <path d="M1080 54 L1092 66 L1080 78 L1068 66 Z" fill="#FF2D55" class="p"/>
</g>
</svg>
"""

# ───────────────────────── Chip & tumpukan teknologi ─────────────────────────
GROUPS = [
    ("ROBOTICS // EDGE AI", CRIMSON, [
        ("ROS 2", "ros"), ("Nav2", None), ("SLAM Toolbox", None),
        ("NVIDIA Jetson", "nvidia"), ("RealSense D435", "intel"),
        ("Gazebo", None), ("Ubuntu", "ubuntu")]),
    ("EMBEDDED // FIRMWARE", VIOLET, [
        ("C", "c"), ("C++", "cplusplus"), ("ESP32 / ESP-IDF", "espressif"),
        ("STM32", "stmicroelectronics"), ("Arduino", "arduino"), ("FreeRTOS", None)]),
    ("SOFTWARE // IOT // WEB", AMBER, [
        ("Python", "python"), ("JavaScript", "javascript"), ("TypeScript", "typescript"),
        ("Next.js", "nextdotjs"), ("MQTT", "mqtt"), ("Node-RED", "nodered"),
        ("Docker", "docker"), ("Git", "git"), ("LaTeX", "latex")]),
]

LINKEDIN_ICON = ('<rect width="16" height="16" rx="3" fill="ACCENT"/>'
                 '<text x="8" y="12.5" text-anchor="middle" font-family="Arial,sans-serif" '
                 'font-size="11" font-weight="800" fill="#0A0508">in</text>')


def icon_path(slug):
    if not slug:
        return None
    if slug in ICON_CACHE:
        return ICON_CACHE[slug]
    d = None
    try:
        svg = http_get("https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/%s.svg" % slug)
        m = re.search(r'<path[^>]*\sd="([^"]+)"', svg)
        d = m.group(1) if m else None
    except Exception:
        d = None
    ICON_CACHE[slug] = d
    return d


def measure(label, slug=None, custom=None):
    has_icon = bool(custom or icon_path(slug))
    return (38 if has_icon else 30) + int(len(label) * 7.6) + 4 + 16


def chip(x, y, label, accent, slug=None, custom=None):
    path = icon_path(slug)
    left = 38 if (custom or path) else 30
    w = measure(label, slug, custom)
    parts = ['<rect x="%d" y="%d" width="%d" height="34" rx="17" fill="%s" stroke="%s" stroke-opacity="0.6"/>'
             % (x, y, w, PANEL, accent)]
    if custom:
        parts.append('<g transform="translate(%d,%d)">%s</g>' % (x + 14, y + 9, custom.replace("ACCENT", accent)))
    elif path:
        parts.append('<path d="%s" transform="translate(%d,%d) scale(0.667)" fill="%s"/>' % (path, x + 14, y + 9, accent))
    else:
        cx, cy = x + 20, y + 17
        parts.append('<path d="M%d %d L%d %d L%d %d L%d %d Z" fill="%s"/>'
                     % (cx, cy - 4, cx + 4, cy, cx, cy + 4, cx - 4, cy, accent))
    parts.append('<text x="%d" y="%d" font-family="%s" font-size="13" font-weight="600" fill="%s">%s</text>'
                 % (x + left, y + 22, SANS, INK, escape(label)))
    return "".join(parts)


def stack_svg():
    width, pad = 1000, 28
    out = []
    y = 26
    for title, accent, items in GROUPS:
        out.append('<text x="%d" y="%d" font-family="%s" font-size="11" letter-spacing="3" fill="%s">%s</text>'
                   % (pad, y, MONO, accent, escape(title)))
        y += 14
        x = pad
        for label, slug in items:
            w = measure(label, slug)
            if x + w > width - pad:
                x = pad
                y += 44
            out.append(chip(x, y, label, accent, slug))
            x += w + 10
        y += 34 + 28
    height = y - 14
    head = ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" role="img" '
            'aria-label="Tumpukan teknologi: robotika, embedded, perangkat lunak">'
            '<rect x="0.5" y="0.5" width="%d" height="%d" rx="14" fill="#0A0508" stroke="%s" stroke-opacity="0.3"/>'
            % (width, height, width, height, width - 1, height - 1, CRIMSON))
    return head + "".join(out) + "</svg>\n"


def button(fname, label, accent, slug=None, custom=None):
    w = measure(label, slug, custom)
    body = chip(1, 1, label, accent, slug, custom)
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="36" viewBox="0 0 %d 36" role="img" aria-label="%s">%s</svg>\n'
           % (w + 2, w + 2, escape(label), body))
    write(fname, svg)


# ───────────────────────── Kartu statistik GitHub ─────────────────────────
def card(title, subtitle, body, h=230):
    return """<svg xmlns="http://www.w3.org/2000/svg" width="600" height="%(h)d" viewBox="0 0 600 %(h)d" role="img" aria-label="%(t)s">
<defs><linearGradient id="gl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="%(c)s"/><stop offset="1" stop-color="#7C3AED" stop-opacity="0"/></linearGradient></defs>
<rect x="0.5" y="0.5" width="599" height="%(hh)d" rx="14" fill="%(p)s" stroke="%(c)s" stroke-opacity="0.35"/>
<path d="M14 34 V14 H34" stroke="%(c)s" stroke-width="2" fill="none"/>
<path d="M586 %(b1)d V%(b2)d H566" stroke="%(c)s" stroke-width="2" fill="none"/>
<text x="52" y="38" font-family="%(mono)s" font-size="13" letter-spacing="4" fill="%(c)s">%(t)s</text>
<text x="572" y="38" text-anchor="end" font-family="%(mono)s" font-size="12" fill="%(m)s">%(s)s</text>
<rect x="28" y="50" width="544" height="2" fill="url(#gl)"/>
%(body)s
</svg>
""" % {"h": h, "hh": h - 1, "b1": h - 34, "b2": h - 14, "t": escape(title), "s": escape(subtitle),
       "c": CRIMSON, "p": PANEL, "m": MUTED, "mono": MONO, "body": body}


def fetch_github():
    accept = "application/vnd.github+json"
    user = json.loads(http_get("https://api.github.com/users/%s" % USER, accept))
    repos, page = [], 1
    while page <= 5:
        chunk = json.loads(http_get(
            "https://api.github.com/users/%s/repos?per_page=100&type=owner&page=%d" % (USER, page), accept))
        repos += chunk
        if len(chunk) < 100:
            break
        page += 1
    own = [r for r in repos if not r.get("fork")]
    langs = Counter()
    try:
        for r in own[:40]:
            data = json.loads(http_get(r["languages_url"], accept))
            for name, size in data.items():
                langs[name] += size
    except Exception:
        langs = Counter(r["language"] for r in own if r.get("language"))
    return {
        "repos": user.get("public_repos", len(own)),
        "followers": user.get("followers", 0),
        "stars": sum(r.get("stargazers_count", 0) for r in own),
        "forks": sum(r.get("forks_count", 0) for r in own),
        "since": (user.get("created_at") or "")[:4] or "-",
        "langs": langs,
    }


def stats_svg(d):
    rows = [("Repositori publik", d["repos"]), ("Bintang diterima", d["stars"]), ("Fork", d["forks"]),
            ("Pengikut", d["followers"]), ("Bergabung sejak", d["since"])]
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    body = []
    for i, (label, val) in enumerate(rows):
        yy = 84 + i * 30
        body.append('<path d="M34 %d L40 %d L34 %d L28 %d Z" fill="%s"/>' % (yy - 9, yy - 3, yy + 3, yy - 3, CRIMSON))
        body.append('<text x="52" y="%d" font-family="%s" font-size="15" fill="%s">%s</text>' % (yy, SANS, MUTED, escape(label)))
        body.append('<text x="572" y="%d" text-anchor="end" font-family="%s" font-size="19" font-weight="700" fill="%s">%s</text>'
                    % (yy, MONO, INK, escape(str(val))))
    body.append('<text x="52" y="224" font-family="%s" font-size="10" letter-spacing="2" fill="%s">DIPERBARUI %s UTC</text>'
                % (MONO, MUTED, now))
    return card("VILLAIN DOSSIER", "@" + USER, "".join(body))


def langs_svg(d):
    palette = [CRIMSON, "#7C3AED", "#F97316", AMBER, "#22D3EE", "#EC4899"]
    total = sum(d["langs"].values())
    body = []
    if total <= 0:
        body.append('<text x="300" y="140" text-anchor="middle" font-family="%s" font-size="15" fill="%s">Belum ada data bahasa</text>'
                    % (SANS, MUTED))
    else:
        items = d["langs"].most_common(6)
        rest = total - sum(v for _, v in items)
        if rest > 0:
            items.append(("Lainnya", rest))
        colors = [("#6B5B63" if n == "Lainnya" else palette[i % len(palette)]) for i, (n, _) in enumerate(items)]
        x, segs = 28.0, []
        for (name, v), col in zip(items, colors):
            w = 544.0 * v / total
            segs.append('<rect x="%.1f" y="66" width="%.1f" height="12" fill="%s"/>' % (x, max(w, 2.0), col))
            x += w
        body.append('<clipPath id="bar"><rect x="28" y="66" width="544" height="12" rx="6"/></clipPath>')
        body.append('<g clip-path="url(#bar)">%s</g>' % "".join(segs))
        for i, ((name, v), col) in enumerate(zip(items, colors)):
            lx = 28 + (i % 2) * 284
            ly = 112 + (i // 2) * 30
            body.append('<circle cx="%d" cy="%d" r="5" fill="%s"/>' % (lx + 6, ly - 5, col))
            body.append('<text x="%d" y="%d" font-family="%s" font-size="15" fill="%s">%s</text>' % (lx + 20, ly, SANS, INK, escape(name)))
            body.append('<text x="%d" y="%d" text-anchor="end" font-family="%s" font-size="14" fill="%s">%.1f%%</text>'
                        % (lx + 260, ly, MONO, MUTED, 100.0 * v / total))
    return card("ARSENAL // LANGUAGES", "@" + USER, "".join(body))


def placeholder(title):
    body = ('<text x="300" y="140" text-anchor="middle" font-family="%s" font-size="15" fill="%s">'
            'Data belum tersedia. Jalankan ulang generator.</text>' % (SANS, MUTED))
    return card(title, "@" + USER, body)


def validate():
    bad = 0
    for path in WRITTEN:
        try:
            ET.parse(path)
        except ET.ParseError as err:
            bad += 1
            print("  [ERR] XML tidak valid:", path, "->", err)
    return bad


def main():
    print("Membangun aset visual untuk", USER)
    write("header.svg", HEADER)
    write("divider.svg", DIVIDER)
    write("footer.svg", FOOTER)
    write("stack.svg", stack_svg())
    button("btn-portfolio.svg", "Portofolio", CRIMSON, slug="vercel")
    button("btn-linkedin.svg", "LinkedIn", VIOLET, custom=LINKEDIN_ICON)
    button("btn-email.svg", "Email", AMBER, slug="gmail")

    try:
        data = fetch_github()
    except Exception as err:
        data = None
        print("  [!] Gagal mengambil data GitHub:", err)
    if data:
        write("stats.svg", stats_svg(data))
        write("langs.svg", langs_svg(data))
    else:
        for fname, title in (("stats.svg", "VILLAIN DOSSIER"), ("langs.svg", "ARSENAL // LANGUAGES")):
            if not os.path.exists(os.path.join(OUT, fname)):
                write(fname, placeholder(title))
            else:
                print("  [=] %s lama dipertahankan" % fname)

    missing = sorted(s for s, d in ICON_CACHE.items() if not d)
    if missing:
        print("  [i] Ikon tidak tersedia (memakai bullet polos):", ", ".join(missing))
    bad = validate()
    print("Selesai." if not bad else "Selesai dengan %d berkas bermasalah." % bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
