import base64
import bisect
import functools
import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROFILE = ROOT / 'profile'
ASSETS = Path(__file__).resolve().parent / 'assets'
FONT_PATH = PROFILE / 'fonts' / 'jetbrains-mono-latin.woff2'
LOGIN = os.environ.get('GITHUB_REPOSITORY_OWNER', 'chr0nzz')
HEADLINE = ['I build apps.', 'All kinds.']
ABOUT = 'Native iOS and Android apps, self-hosted tools, desktop plugins and web apps. Most start as something I wanted and could not find.'
VALUES = ['Simple', 'Private by default', 'No bloat']
BUTTONS = [
    ('btn-xyzlab', 'xyzlab.dev', True),
    ('btn-appstore', 'App Store', False),
    ('btn-play', 'Google Play', False),
    ('btn-kofi', 'Ko-fi', False),
]
APPS = [
    {'repo': 'traefik-manager', 'name': 'Traefik Manager', 'platform': 'Web · Docker', 'tagline': 'The self-hosted UI for Traefik.', 'color': '#24a1de', 'icon': 'icon-tm.webp', 'decor': 'grid', 'shot': ('tm-web.webp', 212, 70, 300, 168.8, 10)},
    {'repo': 'traefik-manager-mobile', 'name': 'TM Mobile', 'platform': 'iOS · Android', 'tagline': 'Traefik Manager, native on your phone.', 'color': '#a371f7', 'icon': 'icon-tm-mobile.webp', 'decor': 'circles', 'shot': ('tm-phone.webp', 250, 34, 122, 264.9, 20)},
    {'repo': 'gatekeeper', 'name': 'GateKeeper', 'platform': 'Web · Docker', 'tagline': 'One sign-in for everything you self-host.', 'color': '#5ee6c4', 'color_light': '#0b7f66', 'icon': 'icon-gatekeeper.svg', 'decor': 'rings', 'shot': ('gatekeeper.webp', 212, 66, 300, 187.5, 10)},
    {'repo': 'mountpoint', 'name': 'Mountpoint', 'platform': 'iOS · Android', 'tagline': 'Your home server, in your pocket.', 'color': '#4da3ff', 'color_light': '#0a6cff', 'icon': 'mp-icon-{accent}.webp', 'decor': 'mp', 'shot': [('mp-browse-{accent}.webp', 214, 58, 104, 226.3, 17), ('mp-player-{accent}.webp', 270, 30, 116, 252.3, 19)], 'accents': [('blue', '#4da3ff', '#0a6cff'), ('indigo', '#8b9bff', '#4f46e5'), ('violet', '#c3a3ff', '#7c3aed'), ('coral', '#ff8f80', '#e5484d'), ('amber', '#ffc53d', '#b45309'), ('lime', '#b8e65a', '#4d7c0f'), ('graphite', '#e4e6ea', '#1f2328'), ('mint', '#5eead4', '#0d9488')]},
    {'repo': 'omarchy-omafile', 'name': 'Omafile', 'platform': 'Omarchy', 'tagline': 'A file manager for the Omarchy shell.', 'color': '#7aa2f7', 'icon': 'icon-omafile.webp', 'decor': 'tiles', 'shot': ('omafile.webp', 212, 66, 290, 190.2, 10)},
    {'repo': 'tm-cli', 'name': 'tm-cli', 'platform': 'Linux', 'tagline': 'Traefik and Traefik Manager in one command.', 'color': '#22c55e', 'icon': None, 'decor': 'dots', 'shot': [('tmcli-review.webp', 212, 26, 280, 138.5, 10), ('tmcli-banner.webp', 232, 88, 160, 136, 10)]},
]
TOOLS = ['SwiftUI', 'Jetpack Compose', 'Astro', 'Qt Quick', 'Docker', 'Traefik', 'Cloudflare', 'Tailscale', 'Linux']
RELEASE_COUNT = 5
LANG_COUNT = 6
STAR_REPO = 'traefik-manager'
STAR_NAME = 'Traefik Manager'
STAR_COLORS = ['#24a1de', '#a371f7', '#f0883e']
WAVE_COLORS = ['#22c55e', '#2dd4bf', '#24a1de']
GREEN = '#22c55e'

PALETTE = {
    'dark': {
        'bg': '#0a0b0d',
        'card': '#14171b',
        'ink': '#eef0f2',
        'muted': '#9aa3ad',
        'line': '#23272c',
        'accent': '#22c55e',
        'accent_ink': '#04140b',
        'dot': '#ffffff14',
        'frame': '#1b1f24',
        'glow': 0.42,
        'tile_tint': 0.07,
        'tile_glow': 0.38,
    },
    'light': {
        'bg': '#f7f9fa',
        'card': '#ffffff',
        'ink': '#0a0b0d',
        'muted': '#5b6570',
        'line': '#dde2e7',
        'accent': '#15803d',
        'accent_ink': '#ffffff',
        'dot': '#0a0b0d18',
        'frame': '#14171b',
        'glow': 0.34,
        'tile_tint': 0.08,
        'tile_glow': 0.3,
    },
}
FONTS = {
    'sg': ('SG', 700, 'space-grotesk-700.woff2'),
    'in': ('IN', 400, 'inter-400.woff2'),
    'ib': ('IN', 600, 'inter-600.woff2'),
}
WIDTHS = json.loads((ASSETS / 'fonts' / 'widths.json').read_text())

THEMES = {
    'dark': {
        'accent': '#22c55e',
        'accent_dim': 'rgba(34,197,94,0.12)',
        'accent_border': 'rgba(34,197,94,0.3)',
        'warn': '#fbbf24',
        'warn_dim': 'rgba(251,191,36,0.12)',
        'warn_border': 'rgba(251,191,36,0.3)',
        'info': '#60a5fa',
        'bg2': '#111316',
        'bg3': '#181b1f',
        'text': '#e8eaed',
        'text2': '#8b9199',
        'text3': '#7d8590',
        'border': 'rgba(255,255,255,0.07)',
        'seg_ring': 'rgba(255,255,255,0.16)',
        'btn_text': '#052e16',
        'heat': [
            'rgba(34,197,94,0.08)',
            'rgba(34,197,94,0.22)',
            'rgba(34,197,94,0.45)',
            'rgba(34,197,94,0.72)',
            '#22c55e',
        ],
    },
    'light': {
        'accent': '#16a34a',
        'accent_dim': 'rgba(22,163,74,0.1)',
        'accent_border': 'rgba(22,163,74,0.3)',
        'warn': '#b45309',
        'warn_dim': 'rgba(180,83,9,0.1)',
        'warn_border': 'rgba(180,83,9,0.3)',
        'info': '#1d4ed8',
        'bg2': '#ffffff',
        'bg3': '#f1f3f5',
        'text': '#0b0d0f',
        'text2': '#4b5563',
        'text3': '#667080',
        'border': 'rgba(0,0,0,0.08)',
        'seg_ring': 'rgba(0,0,0,0.18)',
        'btn_text': '#052e16',
        'heat': [
            'rgba(22,163,74,0.07)',
            'rgba(22,163,74,0.25)',
            'rgba(22,163,74,0.45)',
            'rgba(22,163,74,0.7)',
            '#15803d',
        ],
    },
}

QUERY = '''
query($login: String!, $cursor: String) {
  user(login: $login) {
    createdAt
    followers { totalCount }
    contributionsCollection {
      totalCommitContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
    repositories(first: 100, after: $cursor, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false) {
      totalCount
      pageInfo { hasNextPage endCursor }
      nodes {
        name
        description
        url
        stargazerCount
        isArchived
        releases { totalCount }
        latestRelease { tagName publishedAt url isPrerelease }
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
      }
    }
  }
}
'''

STAR = 'M5 0.4 6.46 3.36 9.73 3.83 7.36 6.14 7.92 9.39 5 7.85 2.08 9.39 2.64 6.14 0.27 3.83 3.54 3.36Z'


class GqlError(RuntimeError):
    pass


def gql(query, variables, token):
    body = json.dumps({'query': query, 'variables': variables}).encode()
    req = urllib.request.Request(
        'https://api.github.com/graphql',
        data=body,
        headers={
            'Authorization': f'bearer {token}',
            'Content-Type': 'application/json',
            'User-Agent': f'{LOGIN}-profile-builder',
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.load(resp)
    if payload.get('errors'):
        raise GqlError(f'graphql errors: {payload["errors"]}')
    return payload['data']


STARS_QUERY = '''
query($owner: String!, $name: String!, $cursor: String) {
  repository(owner: $owner, name: $name) {
    stargazers(first: 100, after: $cursor, orderBy: {field: STARRED_AT, direction: ASC}) {
      totalCount
      pageInfo { hasNextPage endCursor }
      edges { starredAt }
    }
  }
}
'''


def get_token():
    token = os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')
    if not token:
        raise SystemExit('GITHUB_TOKEN is not set')
    return token


def fetch_stars(name, token):
    times = []
    cursor = None
    while True:
        try:
            data = gql(STARS_QUERY, {'owner': LOGIN, 'name': name, 'cursor': cursor}, token)
        except GqlError as e:
            if 'FORBIDDEN' in str(e) or 'not accessible' in str(e):
                print(f'warning: token cannot read stargazers for {name}; add a GH_PAT repo secret to enable the star chart')
                return None
            raise
        conn = data['repository']['stargazers']
        times += [e['starredAt'] for e in conn['edges'] if e.get('starredAt')]
        if not conn['pageInfo']['hasNextPage']:
            total = conn['totalCount']
            if total and not times:
                print(
                    f'warning: {name} reports {total} stars but the stargazer list came back empty; '
                    'the token cannot list stargazers (use a classic PAT), skipping chart'
                )
                return None
            print(f'{name}: {len(times)} of {total} stargazers fetched')
            return times
        cursor = conn['pageInfo']['endCursor']


def fetch(token):
    data = gql(QUERY, {'login': LOGIN, 'cursor': None}, token)
    user = data['user']
    repos = user['repositories']['nodes']
    page = user['repositories']['pageInfo']
    while page['hasNextPage']:
        more = gql(QUERY, {'login': LOGIN, 'cursor': page['endCursor']}, token)
        repos += more['user']['repositories']['nodes']
        page = more['user']['repositories']['pageInfo']
    user['repositories']['nodes'] = repos
    return user


def esc(s):
    return (
        str(s)
        .replace('&', '&amp;')
        .replace('<', '&lt;')
        .replace('>', '&gt;')
        .replace('"', '&quot;')
    )


def fmt(n):
    return f'{n:,}'


def rel_time(iso, now):
    then = datetime.fromisoformat(iso.replace('Z', '+00:00'))
    days = (now - then).days
    if days <= 0:
        return 'today'
    if days < 7:
        return f'{days}d ago'
    if days < 60:
        return f'{days // 7}w ago'
    if days < 360:
        return f'{days // 30}mo ago'
    return f'{max(days // 365, 1)}y ago'


def uptime(iso, now):
    then = datetime.fromisoformat(iso.replace('Z', '+00:00'))
    months = (now.year - then.year) * 12 + now.month - then.month
    if (now.day - then.day) < 0:
        months -= 1
    years, rem = divmod(max(months, 0), 12)
    if years and rem:
        return f'{years}y {rem}m'
    if years:
        return f'{years}y'
    return f'{rem}m'


def hex_rgb(color):
    c = (color or '#7d8590').lstrip('#')
    if len(c) == 3:
        c = ''.join(ch * 2 for ch in c)
    return tuple(int(c[i : i + 2], 16) for i in (0, 2, 4))


def mix(a, c, p):
    return '#%02x%02x%02x' % tuple(round(i * p + j * (1 - p)) for i, j in zip(hex_rgb(a), hex_rgb(c)))


def shade(color, theme):
    return color if theme == 'dark' else mix(color, '#000000', 0.68)


def text_w(font, text, size):
    table = WIDTHS[font]
    return sum(table.get(ch, 0.65) for ch in str(text)) * size


def wrap_px(font, text, size, limit, max_lines):
    lines, cur = [], ''
    for word in text.split():
        cand = f'{cur} {word}'.strip()
        if cur and text_w(font, cand, size) > limit:
            lines.append(cur)
            cur = word
        else:
            cur = cand
    lines.append(cur)
    return lines[:max_lines]


def fit(font, text, size, limit):
    if text_w(font, text, size) <= limit:
        return text
    while text and text_w(font, text + '…', size) > limit:
        text = text[:-1]
    return text + '…'


def txt(x, y, text, font, size, fill, anchor='start', spacing=None):
    family, weight, _ = FONTS[font]
    ls = f' letter-spacing="{spacing}"' if spacing else ''
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-family="{family},system-ui,sans-serif" font-weight="{weight}" '
        f'font-size="{size}" fill="{fill}" text-anchor="{anchor}"{ls}>{esc(text)}</text>'
    )


@functools.lru_cache(maxsize=None)
def asset_uri(name):
    data = base64.b64encode((ASSETS / 'img' / name).read_bytes()).decode()
    return f'data:image/webp;base64,{data}'


@functools.lru_cache(maxsize=None)
def face(key):
    family, weight, name = FONTS[key]
    data = base64.b64encode((ASSETS / 'fonts' / name).read_bytes()).decode()
    return (
        f'@font-face{{font-family:{family};font-weight:{weight};'
        f"src:url(data:font/woff2;base64,{data}) format('woff2')}}"
    )


def svg_doc(w, h, label, body, css=''):
    faces = ''
    for key, (family, weight, _) in FONTS.items():
        if f'font-family="{family},system-ui,sans-serif" font-weight="{weight}"' in body:
            faces += face(key)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}"><style>{faces}{css}'
        '@media (prefers-reduced-motion:reduce){*{animation:none!important}'
        '.mv{display:none}.st{display:block!important}}'
        f'</style>{body}</svg>'
    )


def panel(w, h, t, label, body, css='', bg=None, stroke=None):
    return svg_doc(
        w,
        h,
        label,
        f'<clipPath id="c"><rect width="{w}" height="{h}" rx="22"/></clipPath>'
        f'<g clip-path="url(#c)"><rect width="{w}" height="{h}" fill="{bg or t["bg"]}"/>{body}</g>'
        f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="21.5" fill="none" '
        f'stroke="{stroke or t["line"]}"/>',
        css,
    )


def dots(w, h, t):
    return (
        '<pattern id="d" width="26" height="26" patternUnits="userSpaceOnUse">'
        f'<circle cx="2" cy="2" r="1" fill="{t["dot"]}"/></pattern>'
        f'<rect width="{w}" height="{h}" fill="url(#d)"/>'
    )


def kicker(text, t):
    return txt(32, 44, text.upper(), 'ib', 11, t['accent'], spacing=1.2)


def chip(x, y, h, label, font, size, pad, t, color):
    w = text_w(font, label, size) + pad
    return (
        f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="10" '
        f'fill="{t["card"]}" stroke="{t["line"]}"/>'
        + txt(x + w / 2, y + h / 2 + size * 0.36, label, font, size, color, 'middle')
    ), w


def image(name, x, y, w, h, extra=''):
    return f'<image href="{asset_uri(name)}" x="{x}" y="{y}" width="{w}" height="{h}"{extra}/>'


def morph(attr, *vals):
    n = len(vals)
    times = ';'.join(f'{i / n:.3f};{(i + 0.81) / n:.3f}' for i in range(n))
    values = ';'.join(f'{v};{v}' for v in vals)
    return (
        f'<animate attributeName="{attr}" dur="{5 * n}s" begin="0s" repeatCount="indefinite" calcMode="spline" '
        f'keyTimes="{times};1" keySplines="{";".join(["0 0 1 1;.65 0 .35 1"] * n)}" '
        f'values="{values};{vals[0]}"/>'
    )


def render_hero(theme):
    t = PALETTE[theme]
    w, h, cx, cy = 830, 430, 626, 215
    states = [(166, 352, 32), (360, 236, 14), (330, 312, 14), (360, 226, 16), (166, 352, 32)]

    def frame(pad, fill, extra='', fixed=None):
        vals = [
            (cx - sw / 2 - pad, cy - sh / 2 - pad, sw + 2 * pad, sh + 2 * pad, r + pad)
            for sw, sh, r in states
        ]
        x, y, fw, fh, r = vals[fixed or 0]
        out = f'<rect x="{x}" y="{y}" width="{fw}" height="{fh}" rx="{r}" fill="{fill}" {extra}>'
        if fixed is None:
            for i, attr in enumerate(('x', 'y', 'width', 'height', 'rx')):
                out += morph(attr, *[v[i] for v in vals])
        return out + '</rect>'

    phone = image('tm-phone.webp', cx - 83, cy - 180, 166, 360.5)
    browser = (
        f'<rect x="{cx - 180}" y="{cy - 118}" width="360" height="236" fill="#0d1117"/>'
        f'<g fill="#3a424c"><circle cx="{cx - 164}" cy="{cy - 102}" r="4"/>'
        f'<circle cx="{cx - 151}" cy="{cy - 102}" r="4"/><circle cx="{cx - 138}" cy="{cy - 102}" r="4"/></g>'
        f'<rect x="{cx - 112}" y="{cy - 111}" width="224" height="18" rx="9" fill="#1b212a"/>'
        + txt(cx, cy - 98, 'tm.home.lab', 'in', 10, '#8b949e', 'middle')
        + image('tm-web.webp', cx - 180, cy - 86, 360, 202.5)
    )
    desktop = (
        image('desktop.webp', cx - 201, cy - 113, 402, 226)
        + image('omafile.webp', cx - 166, cy - 62, 216, 141.7)
        + image('pigeon.webp', cx + 18, cy - 84, 140, 165.9)
    )
    terminal = (
        f'<rect x="{cx - 165}" y="{cy - 156}" width="330" height="312" fill="#0d1117"/>'
        f'<g fill="#3a424c"><circle cx="{cx - 149}" cy="{cy - 140}" r="4"/>'
        f'<circle cx="{cx - 136}" cy="{cy - 140}" r="4"/><circle cx="{cx - 123}" cy="{cy - 140}" r="4"/></g>'
        + txt(cx, cy - 136, 'tm install', 'in', 10, '#8b949e', 'middle')
        + image('tmcli-hero.webp', cx - 165, cy - 124, 330, 280.5)
    )
    mountpoint = image('mp-hero.webp', cx - 83, cy - 180, 166, 361)
    glow = morph('stop-color', '#24a1de', GREEN, '#2dd4bf', '#a371f7', '#4da3ff')
    body = (
        f'<radialGradient id="g"><stop offset="0" stop-color="#24a1de" stop-opacity="{t["glow"]}">{glow}</stop>'
        f'<stop offset="1" stop-color="#24a1de" stop-opacity="0">{glow}</stop></radialGradient>'
        '<g class="mv"><g class="f"><circle cx="640" cy="215" r="330" fill="url(#g)"/></g></g>'
        + dots(w, h, t)
        + '<g transform="translate(40 38) scale(1.12)"><rect width="32" height="32" rx="8" fill="#0b0d0f" '
        f'stroke="#ffffff1f"/><g fill="{GREEN}"><rect x="6" y="10" width="8" height="3" rx="1"/>'
        '<rect x="6" y="16" width="14" height="3" rx="1" opacity="0.5"/>'
        '<rect x="6" y="22" width="18" height="3" rx="1" opacity="0.25"/></g></g>'
        + txt(88, 61, LOGIN, 'ib', 17, t['ink'])
        + txt(92 + text_w('ib', LOGIN, 17), 61, ' / xyzlab.dev', 'in', 15, t['muted'])
        + txt(38, 164, HEADLINE[0], 'sg', 54, t['ink'], spacing=-1.6)
        + txt(38, 220, HEADLINE[1], 'sg', 54, t['muted'], spacing=-1.6)
    )
    for i, line in enumerate(wrap_px('in', ABOUT, 15.5, 350, 3)):
        body += txt(40, 264 + i * 25, line, 'in', 15.5, t['muted'])
    x = 40
    for label in VALUES:
        out, cw = chip(x, 356, 32, label, 'ib', 12, 24, t, t['ink'])
        body += out
        x += cw + 8
    body += (
        '<g class="mv">' + frame(8, t['frame'], 'stroke="#ffffff22"')
        + '<clipPath id="s">' + frame(0, '#000') + '</clipPath><g clip-path="url(#s)">' + frame(0, '#0d1117')
    )
    shots = (phone, browser, terminal, desktop, mountpoint)
    for i, shot in enumerate(shots):
        vals = [1 if j == i else 0 for j in range(len(shots))]
        body += f'<g opacity="{vals[0]}">{morph("opacity", *vals)}{shot}</g>'
    body += (
        '</g></g><g class="st" style="display:none">' + frame(8, t['frame'], fixed=1)
        + '<clipPath id="s2">' + frame(0, '#000', fixed=1)
        + f'</clipPath><g clip-path="url(#s2)">{browser}</g></g>'
    )
    css = '.f{animation:f 9s ease-in-out infinite}@keyframes f{50%{transform:translate(-22px,16px)}}'
    return panel(w, h, t, f'{LOGIN}. {" ".join(HEADLINE)} {ABOUT}', body, css)


def render_button(theme, label, primary):
    t = PALETTE[theme]
    w, h = 198, 48
    fill, stroke, color = (
        (t['accent'], 'none', t['accent_ink']) if primary else (t['card'], t['line'], t['ink'])
    )
    return svg_doc(
        w,
        h,
        label,
        f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="{fill}" stroke="{stroke}"/>'
        + txt(w / 2, 29.5, label, 'ib', 15, color, 'middle'),
    )


def tile_decor(kind, color, w, h, t):
    if kind == 'grid':
        return (
            '<pattern id="q" width="34" height="34" patternUnits="userSpaceOnUse">'
            f'<path d="M34 0H0V34" fill="none" stroke="{color}" stroke-opacity="0.13"/></pattern>'
            f'<rect width="{w}" height="{h}" fill="url(#q)"/>'
        )
    if kind == 'circles':
        return ''.join(
            f'<circle cx="311" cy="130" r="{r}" fill="none" stroke="{color}" stroke-opacity="0.18"/>'
            for r in (90, 130, 170, 210)
        )
    if kind == 'rings':
        return ''.join(
            f'<rect class="p" style="animation-delay:-{i * 2}s" x="{320 - r}" y="{130 - r}" width="{r * 2}" '
            f'height="{r * 2}" rx="{r * 0.65:.1f}" fill="none" stroke="{color}" stroke-opacity="0.35" '
            'stroke-width="4" pathLength="72" stroke-dasharray="1.8 1.2"/>'
            for i, r in enumerate((80, 125, 170))
        )
    if kind == 'tiles':
        return f'<path d="M202 0V232M0 116H404M303 0V116" fill="none" stroke="{color}" stroke-opacity="0.2"/>'
    if kind == 'mp':
        return (
            f'<radialGradient id="w"><stop offset="0" stop-color="{"#a78bfa" if t is PALETTE["dark"] else "#7c3aed"}" '
            'stop-opacity="0.22"/><stop offset="1" stop-color="#a78bfa" stop-opacity="0"/></radialGradient>'
            '<circle cx="40" cy="250" r="170" fill="url(#w)"/>'
            '<radialGradient id="r" cx="0.75"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/>'
            f'</radialGradient><mask id="n"><rect width="{w}" height="{h}" fill="url(#r)"/></mask><g class="kr" mask="url(#n)" stroke="{color}" stroke-opacity="0.16">'
            + ''.join(f'<path d="M0 {y}.5H{w}"/>' for y in range(18, h, 28))
            + '</g>'
        )
    if kind == 'waves':
        return ''.join(
            f'<path d="M{-20 + i * 8} {250 - i * 34} C120 {150 - i * 30} 240 {290 - i * 34} 440 {120 - i * 26}" '
            f'fill="none" stroke="{color}" stroke-opacity="0.16"/>'
            for i in range(6)
        )
    return dots(w, h, t)


ACCENT_STEP = 4
ACCENT_FADE = 1


def accent_keyframes(name, prop, values):
    period = ACCENT_STEP * len(values)
    frames = ''.join(
        f'{100 * ACCENT_STEP * i / period:g}%,{100 * (ACCENT_STEP * (i + 1) - ACCENT_FADE) / period:g}%{{{prop}:{v}}}'
        for i, v in enumerate(values)
    )
    return f'.{name}{{animation:{name} {period}s linear infinite}}@keyframes {name}{{{frames}100%{{{prop}:{values[0]}}}}}'


def accent_layer_css(count):
    period = ACCENT_STEP * count
    hold = 100 * ACCENT_STEP / period
    fade = 100 * ACCENT_FADE / period
    return (
        f'.al{{animation:al {period}s linear infinite}}.am{{animation:am {period}s linear infinite}}'
        f'@keyframes al{{0%,{hold:g}%{{opacity:1}}{hold + 0.01:g}%,{100 - fade:g}%{{opacity:0}}100%{{opacity:1}}}}'
        f'@keyframes am{{0%,{hold - fade:g}%{{opacity:1}}{hold:g}%,{100 - fade:g}%{{opacity:0}}100%{{opacity:1}}}}'
    )


def layered(names, x, y, w, h, clip):
    count = len(names)
    out = ''
    for i, name in enumerate(names):
        extra = f' clip-path="url(#{clip})"'
        if i:
            cls = 'am' if i == count - 1 else 'al'
            extra += f' class="{cls}" opacity="0" style="animation-delay:-{ACCENT_STEP * (count - i)}s"'
        out += image(name, x, y, w, h, extra)
    return out


def tile_icon(app, accents):
    out = '<rect x="20" y="20" width="46" height="46" rx="13" fill="#0d1117" stroke="#ffffff22"/>'
    name = app['icon']
    if not name:
        return out + (
            f'<path d="M34 35 l8 8 l-8 8 M46 52 h7" fill="none" stroke="{app["color"]}" stroke-width="3.2" '
            'stroke-linecap="round" stroke-linejoin="round"/>'
        )
    if name.endswith('.svg'):
        inner = re.sub(r'</?svg[^>]*>', '', (ASSETS / 'img' / name).read_text())
        return out + f'<svg x="20" y="20" width="46" height="46" viewBox="0 0 32 32">{inner}</svg>'
    size = app.get('icon_size', 46)
    pos = 20 + (46 - size) / 2
    radius = 13 if size == 46 else 8
    return out + (
        f'<clipPath id="k"><rect x="{pos}" y="{pos}" width="{size}" height="{size}" rx="{radius}"/></clipPath>'
        + layered([name.format(accent=a) for a in accents], pos, pos, size, size, 'k')
    )


def render_app(theme, app, repo):
    t = PALETTE[theme]
    w, h = 404, 232
    accents = app.get('accents') or [(None, app['color'], app.get('color_light'))]
    names = [a for a, _, _ in accents]
    lights = theme == 'light'
    cols = [lc if lights and lc else dc for _, dc, lc in accents]
    texts = [lc if lights and lc else shade(dc, theme) for _, dc, lc in accents]
    tints = [mix(c, '#0a0b0d' if theme == 'dark' else '#ffffff', t['tile_tint']) for c in cols]
    borders = [mix(c, t['line'], 0.28) for c in cols]
    color, accent = cols[0], texts[0]
    body = (
        f'<radialGradient id="g"><stop class="ka" offset="0" stop-color="{color}" stop-opacity="{t["tile_glow"]}"/>'
        f'<stop class="ka" offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>'
        '<circle cx="330" cy="130" r="230" fill="url(#g)"/>' + tile_decor(app['decor'], color, w, h, t)
    )
    shots = app.get('shot') or []
    for i, (name, x, y, iw, ih, r) in enumerate(shots if isinstance(shots, list) else [shots]):
        body += (
            f'<g class="u" style="animation-delay:-{i * 3}s"><rect x="{x - 5}" y="{y - 5}" width="{iw + 10}" height="{ih + 10}" rx="{r + 5}" '
            'fill="#0d1117" stroke="#ffffff22"/>'
            f'<clipPath id="i{i}"><rect x="{x}" y="{y}" width="{iw}" height="{ih}" rx="{r}"/></clipPath>'
            + layered([name.format(accent=a) for a in names], x, y, iw, ih, f'i{i}') + '</g>'
        )
    body += (
        tile_icon(app, names)
        + txt(20, 97, app['platform'].upper(), 'ib', 10, accent, spacing=1).replace('<text ', '<text class="kf" ', 1)
        + txt(20, 124, app['name'], 'sg', 21, t['ink'], spacing=-0.4)
    )
    for i, line in enumerate(wrap_px('in', app['tagline'], 13, 168, 2)):
        body += txt(20, 146 + i * 18, line, 'in', 13, t['muted'])
    stars = fmt(repo['stargazerCount'])
    body += f'<path class="kf" d="{STAR}" transform="translate(20 199) scale(1.2)" fill="{accent}"/>'
    body += txt(37, 209.5, stars, 'ib', 13, t['ink'])
    label = f'{app["name"]}: {app["tagline"]} {stars} stars'
    release = repo.get('latestRelease')
    if release and release.get('tagName'):
        tag = re.sub(r'^[a-z]+-', '', release['tagName'])
        if release.get('isPrerelease') or re.match(r'v?0\.', tag):
            tag += ' pre'
        x = 49 + text_w('ib', stars, 13)
        body += txt(x, 209.5, fit('in', tag, 13, 196 - x), 'in', 13, t['muted'])
        label += f', {tag}'
    css = (
        '.p{transform-box:fill-box;transform-origin:center;animation:p 6s ease-out infinite}'
        '@keyframes p{0%{opacity:0;transform:scale(.8)}30%{opacity:1}100%{opacity:0;transform:scale(1.2)}}'
        '.u{animation:u 7s ease-in-out infinite}@keyframes u{50%{transform:translateY(-5px)}}'
    )
    if len(accents) > 1:
        body = f'<rect class="kb" width="{w}" height="{h}" fill="{tints[0]}"/>' + body
        css += (
            accent_layer_css(len(accents))
            + accent_keyframes('ka', 'stop-color', cols)
            + accent_keyframes('kr', 'stroke', cols)
            + accent_keyframes('kf', 'fill', texts)
            + accent_keyframes('kb', 'fill', tints)
            + accent_keyframes('ks', 'stroke', borders)
            + 'svg>rect{animation:ks ' + f'{ACCENT_STEP * len(accents)}s linear infinite}}'
        )
    return panel(w, h, t, label, body, css, tints[0], borders[0])


def smooth_path(pts):
    n = len(pts)
    dx = [pts[i + 1][0] - pts[i][0] for i in range(n - 1)]
    m = [(pts[i + 1][1] - pts[i][1]) / dx[i] for i in range(n - 1)]
    grad = [m[0]]
    for i in range(1, n - 1):
        grad.append(0 if m[i - 1] * m[i] <= 0 else 2 * m[i - 1] * m[i] / (m[i - 1] + m[i]))
    grad.append(m[-1])
    out = f'M{pts[0][0]:.1f} {pts[0][1]:.1f}'
    for i in range(n - 1):
        (x, y), (x2, y2) = pts[i], pts[i + 1]
        d = dx[i] / 3
        out += (
            f' C{x + d:.1f} {y + grad[i] * d:.1f} {x2 - d:.1f} {y2 - grad[i + 1] * d:.1f} {x2:.1f} {y2:.1f}'
        )
    return out


def render_curve(theme, title, value, unit, values, colors, side):
    t = PALETTE[theme]
    w, h = 830, 250
    top = max(values) or 1
    last = len(values) - 1
    path = smooth_path([(w * i / last, 228 - v / top * 105) for i, v in enumerate(values)])
    stops = ''.join(f'<stop offset="{i / (len(colors) - 1)}" stop-color="{c}"/>' for i, c in enumerate(colors))
    body = (
        dots(w, h, t)
        + f'<linearGradient id="a" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{w}" y2="0">{stops}'
        '</linearGradient><linearGradient id="v" x2="0" y2="1"><stop offset="0" stop-color="#fff" '
        'stop-opacity="0.5"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
        f'<mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="{w}" height="{h}">'
        f'<rect width="{w}" height="{h}" fill="url(#v)"/></mask>'
        f'<path d="{path} L{w} {h} L0 {h} Z" fill="url(#a)" mask="url(#m)"/>'
        f'<path d="{path}" fill="none" stroke="url(#a)" stroke-width="3" stroke-linecap="round"/>'
        + kicker(title, t)
        + txt(31, 92, value, 'sg', 44, t['ink'], spacing=-1.2)
        + txt(43 + text_w('sg', value, 44) - 1.2 * len(value), 92, unit, 'in', 15, t['muted'])
    )
    x = 798
    for val, label in side:
        body += txt(x, 50, val, 'sg', 20, t['ink'], 'end') + txt(x, 70, label, 'in', 12, t['muted'], 'end')
        x -= max(text_w('sg', val, 20), text_w('in', label, 12)) + 30
    return panel(w, h, t, f'{title}: {value} {unit}', body)


def render_stars(theme, times, now):
    stamps = sorted(datetime.fromisoformat(x.replace('Z', '+00:00')).timestamp() for x in times)
    end = now.timestamp()
    start = min(stamps[0], end - 86400)
    values = [bisect.bisect_right(stamps, start + (end - start) * i / 40) for i in range(41)]
    recent = len(stamps) - bisect.bisect_right(stamps, end - 30 * 86400)
    return render_curve(
        theme, STAR_NAME, fmt(len(stamps)), 'stars', values, STAR_COLORS, [(f'+{fmt(recent)}', 'last 30 days')]
    )


def streaks(counts):
    trimmed = counts[:-1] if counts and counts[-1] == 0 else counts
    current = 0
    for c in reversed(trimmed):
        if not c:
            break
        current += 1
    best = run = 0
    for c in counts:
        run = run + 1 if c else 0
        best = max(best, run)
    return current, best


def plural(n):
    return f'{n} day' if n == 1 else f'{n} days'


def render_activity(theme, calendar):
    weeks = calendar['weeks']
    days = sorted((d['date'], d['contributionCount']) for wk in weeks for d in wk['contributionDays'])
    current, best = streaks([c for _, c in days])
    full = [wk for wk in weeks if len(wk['contributionDays']) == 7][-52:]
    values = [sum(d['contributionCount'] for d in wk['contributionDays']) for wk in full]
    date, count = max(days, key=lambda d: d[1])
    when = datetime.fromisoformat(date)
    side = [
        (f'{when.strftime("%b")} {when.day}', f'busiest day, {count}'),
        (plural(best), 'best streak'),
        (plural(current), 'current streak'),
    ]
    return render_curve(
        theme, 'Activity', fmt(calendar['totalContributions']), 'contributions, 12 months', values, WAVE_COLORS, side
    )


def render_shipped(theme, releases, now):
    t = PALETTE[theme]
    apps = {a['repo']: a for a in APPS}
    rows = [r for r in releases if r[1] in apps][:RELEASE_COUNT]
    w, h = 830, 74 + max(len(rows), 1) * 38
    body = kicker('Recently shipped', t)
    for i, (published, name, rel) in enumerate(rows):
        app, y = apps[name], 86 + i * 38
        if i:
            body += f'<path d="M32 {y - 24}H798" stroke="{t["line"]}"/>'
        body += (
            f'<rect x="32" y="{y - 7}" width="{18 if i else 34}" height="4" rx="2" fill="{app["color"]}"/>'
            + txt(82, y, app['name'], 'ib', 15, t['ink'])
            + txt(300, y, fit('sg', re.sub(r'^[a-z]+-', '', rel['tagName']), 15, 120), 'sg', 15, shade(app['color'], theme))
            + txt(430, y, app['platform'], 'in', 14, t['muted'])
            + txt(798, y, rel_time(published, now), 'in', 14, t['muted'], 'end')
        )
    label = 'Recently shipped: ' + ', '.join(f'{apps[n]["name"]} {r["tagName"]}' for _, n, r in rows)
    return panel(w, h, t, label, body)


def render_numbers(theme, items):
    t = PALETTE[theme]
    w, h = 830, 118
    col = (w - 24) / len(items)
    body = ''
    for i, (value, label) in enumerate(items):
        left = 12 + col * i
        if i:
            body += f'<path d="M{left:.1f} 34V84" stroke="{t["line"]}"/>'
        body += txt(left + col / 2, 62, value, 'sg', 28, t['ink'], 'middle', -0.6)
        body += txt(left + col / 2, 84, label, 'in', 12, t['muted'], 'middle')
    return panel(w, h, t, 'GitHub stats: ' + ', '.join(f'{v} {k}' for v, k in items), body)


def render_built(theme, langs):
    t = PALETTE[theme]
    w, h = 830, 178
    langs = list(langs)

    def legend_w():
        return sum(
            41 + text_w('ib', n, 13) + text_w('in', f'{p}%', 13)
            for (n, _, _), p in zip(langs, lang_shares(langs))
        )

    while len(langs) > 1 and legend_w() - 20 > 766:
        langs.pop()
    shares = lang_shares(langs)
    body = (
        kicker('Built with', t)
        + '<clipPath id="r"><rect x="32" y="62" width="766" height="16" rx="8"/></clipPath><g clip-path="url(#r)">'
    )
    x, avail = 32, 766 - 2 * (len(langs) - 1)
    for (_, color, _), share in zip(langs, shares):
        seg = avail * share / 100
        body += f'<rect x="{x:.1f}" y="62" width="{seg:.1f}" height="16" fill="{color}"/>'
        x += seg + 2
    body += '</g>'
    x = 32
    for (name, color, _), share in zip(langs, shares):
        nw = text_w('ib', name, 13)
        body += (
            f'<circle cx="{x + 5:.1f}" cy="101" r="5" fill="{color}"/>'
            + txt(x + 16, 105.5, name, 'ib', 13, t['ink'])
            + txt(x + 21 + nw, 105.5, f'{share}%', 'in', 13, t['muted'])
        )
        x += 41 + nw + text_w('in', f'{share}%', 13)
    x = 32
    for label in TOOLS:
        out, cw = chip(x, 124, 30, label, 'in', 12.5, 22, t, t['muted'])
        body += out
        x += cw + 7
    label = 'Built with ' + ', '.join(f'{n} {p}%' for (n, _, _), p in zip(langs, shares))
    return panel(w, h, t, label, body)


def lang_shares(langs):
    total = sum(s for _, _, s in langs) or 1
    pcts = [round(100 * s / total) for _, _, s in langs]
    drift = 100 - sum(pcts)
    if pcts:
        pcts[pcts.index(max(pcts))] += drift
    return pcts


def collect_langs(repos):
    sizes, colors = {}, {}
    for r in repos:
        for e in (r.get('languages') or {}).get('edges', []):
            name = e['node']['name']
            sizes[name] = sizes.get(name, 0) + e['size']
            colors[name] = e['node']['color']
    top = sorted(sizes.items(), key=lambda kv: -kv[1])[:LANG_COUNT]
    return [(name, colors.get(name) or '#7d8590', size) for name, size in top]


def collect_releases(repos):
    entries = []
    for r in repos:
        rel = r.get('latestRelease')
        if rel and rel.get('publishedAt'):
            entries.append((rel['publishedAt'], r['name'], rel))
    entries.sort(reverse=True)
    return entries


def write_if_changed(path, content):
    if path.exists() and path.read_text() == content:
        return False
    path.write_text(content)
    return True


def font_face():
    b64 = base64.b64encode(FONT_PATH.read_bytes()).decode()
    return (
        "@font-face{font-family:'JBM';"
        f"src:url(data:font/woff2;base64,{b64}) format('woff2');"
        'font-weight:100 800;}'
    )


def svg_open(w, h, t, label):
    css = (
        font_face()
        + "text{font-family:'JBM',ui-monospace,monospace;}"
        + '.cur{animation:b 1.1s step-end infinite;}'
        + '@keyframes b{50%{opacity:0;}}'
        + '@media (prefers-reduced-motion: reduce){.cur{animation:none;}}'
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">'
        f'<style>{css}</style>'
        f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" '
        f'fill="{t["bg2"]}" stroke="{t["border"]}"/>'
    )


def win_bar(w, h, t, prefix, title, bar_h=32):
    return (
        f'<path d="M0.5 12.5 A12 12 0 0 1 12.5 0.5 H{w - 12.5} A12 12 0 0 1 {w - 0.5} 12.5 '
        f'V{bar_h - 0.5} H0.5 Z" fill="{t["bg3"]}"/>'
        f'<line x1="0.5" y1="{bar_h - 0.5}" x2="{w - 0.5}" y2="{bar_h - 0.5}" stroke="{t["border"]}"/>'
        f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="none" stroke="{t["border"]}"/>'
        f'<text x="12" y="{bar_h / 2 + 4}" font-size="11" letter-spacing="0.02em">'
        f'<tspan fill="{t["accent"]}" font-weight="500">{esc(prefix)}</tspan>'
        f'<tspan fill="{t["text2"]}">{esc(title)}</tspan></text>'
    )


def nice_step(total):
    for s in (10, 25, 50, 100, 250, 500, 1000, 2500, 5000, 10000, 25000, 50000):
        if total / s <= 4:
            return s
    return 100000


def render_star_history(theme, name, times, now):
    t = THEMES[theme]
    w, h = 830, 220
    total = len(times)
    out = svg_open(w, h, t, f'{name} star history')
    out += win_bar(w, h, t, '~/', f'{name} · star history')
    if not times:
        out += f'<text x="16" y="62" font-size="12.5" fill="{t["text3"]}">no stars yet</text>'
        return out + '</svg>'
    px0, px1 = 56, w - 24
    py0, py1 = 52, h - 34
    stamps = sorted(
        datetime.fromisoformat(x.replace('Z', '+00:00')).timestamp() for x in times
    )
    day_end = datetime(now.year, now.month, now.day, tzinfo=timezone.utc).timestamp() + 86400
    t0 = stamps[0]
    span = max(day_end - t0, 86400)
    step = nice_step(total)
    y_max = max(((total + step - 1) // step) * step, step)

    def sx(ts):
        return px0 + (ts - t0) / span * (px1 - px0)

    def sy(v):
        return py1 - v / y_max * (py1 - py0)

    gy = step
    while gy <= y_max:
        yy = sy(gy)
        out += (
            f'<line x1="{px0}" y1="{yy:.1f}" x2="{px1}" y2="{yy:.1f}" stroke="{t["border"]}"/>'
            f'<text x="{px0 - 8}" y="{yy + 3.5:.1f}" font-size="10" fill="{t["text3"]}" '
            f'text-anchor="end">{fmt(gy)}</text>'
        )
        gy += step
    for i, frac in enumerate((0, 1 / 3, 2 / 3, 1)):
        ts = t0 + span * frac
        label = datetime.fromtimestamp(ts, timezone.utc).strftime('%b %Y').lower()
        anchor = 'start' if i == 0 else 'end' if i == 3 else 'middle'
        out += (
            f'<text x="{sx(ts):.1f}" y="{h - 12}" font-size="10" fill="{t["text3"]}" '
            f'text-anchor="{anchor}">{label}</text>'
        )
    n_pts = 120
    pts = []
    for i in range(n_pts + 1):
        ts = t0 + span * i / n_pts
        count = bisect.bisect_right(stamps, ts)
        pts.append((sx(ts), sy(count)))
    line = ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)
    out += f'<path d="M{px0} {py1} L{line} L{px1} {py1} Z" fill="{t["accent_dim"]}"/>'
    out += (
        f'<path d="M{line}" fill="none" stroke="{t["accent"]}" stroke-width="2" '
        'stroke-linejoin="round"/>'
    )
    ex, ey = pts[-1]
    out += f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="4" fill="{t["accent"]}"/>'
    ly = ey - 10 if ey - 10 > 46 else ey + 20
    out += (
        f'<text x="{ex - 10:.1f}" y="{ly:.1f}" font-size="12" font-weight="700" '
        f'fill="{t["text"]}" text-anchor="end">{fmt(total)}</text>'
    )
    return out + '</svg>'


def main():
    now = datetime.now(timezone.utc)
    if len(sys.argv) > 1 and sys.argv[1] == '--data':
        if len(sys.argv) < 3:
            raise SystemExit('--data requires a path')
        payload = json.loads(Path(sys.argv[2]).read_text())
        user = payload.get('data', payload)['user']
        times = payload.get('stars', {}).get(STAR_REPO)
    else:
        token = get_token()
        try:
            user = fetch(token)
            times = fetch_stars(STAR_REPO, token)
        except GqlError as e:
            raise SystemExit(str(e))
    repos = [r for r in user['repositories']['nodes'] if not r['isArchived']]
    contrib = user['contributionsCollection']
    numbers = [
        (fmt(sum(r['stargazerCount'] for r in repos)), 'stars'),
        (fmt(sum(r['releases']['totalCount'] for r in repos)), 'releases'),
        (
            fmt(contrib['totalCommitContributions'] + contrib['restrictedContributionsCount']),
            'commits, 12 months',
        ),
        (fmt(len(repos)), 'public repos'),
        (fmt(user['followers']['totalCount']), 'followers'),
        (uptime(user['createdAt'], now), 'on GitHub'),
    ]
    langs = collect_langs(repos)
    releases = collect_releases(repos)
    by_name = {r['name']: r for r in repos}
    missing = [a['repo'] for a in APPS if a['repo'] not in by_name]
    if missing:
        print(f'warning: app repos missing from fetch: {", ".join(missing)}')
    if not times:
        print(f'warning: no star data for: {STAR_REPO}')
    changed = []
    keep = set()
    for theme in PALETTE:
        cards = {
            'hero': render_hero(theme),
            'activity': render_activity(theme, contrib['contributionCalendar']),
            'shipped': render_shipped(theme, releases, now),
            'numbers': render_numbers(theme, numbers),
            'built': render_built(theme, langs),
            'stars': render_stars(theme, times, now) if times else None,
            f'star-history-{STAR_REPO}': render_star_history(theme, STAR_REPO, times, now) if times else None,
        }
        for key, label, primary in BUTTONS:
            cards[key] = render_button(theme, label, primary)
        for app in APPS:
            repo = by_name.get(app['repo'])
            cards[f'app-{app["repo"]}'] = render_app(theme, app, repo) if repo else None
        for name, content in cards.items():
            path = PROFILE / f'{name}-{theme}.svg'
            keep.add(path.name)
            if content is not None:
                changed.append(write_if_changed(path, content))
    stale = [p for p in PROFILE.glob('*.svg') if p.name not in keep]
    for path in stale:
        path.unlink()
    print(f'{sum(changed)} file(s) updated, {len(stale)} removed')


if __name__ == '__main__':
    main()
