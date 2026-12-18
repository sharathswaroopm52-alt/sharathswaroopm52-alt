"""Builds every SVG panel in assets/ from the data below. Run: python build.py"""
from pathlib import Path
from html import escape as e

OUT = Path(__file__).with_name("assets")
W = 1200
BG, INK, MUTED, FAINT, ACC, TEAL = "#0b0f14", "#e6edf3", "#8b98a5", "#1c232c", "#ff9f1c", "#2ec4b6"
SANS = "'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "'Cascadia Code', Consolas, 'SFMono-Regular', Menlo, monospace"

BASE_CSS = f"""
.s {{ font-family: {SANS}; }} .m {{ font-family: {MONO}; }}
.up {{ }}
@keyframes up {{ from {{ opacity: 0; transform: translateY(14px) }} to {{ opacity: 1; transform: none }} }}
.grow {{ }}
@keyframes grow {{ to {{ transform: scaleX(1) }} }}
.pulse {{ animation: pulse 2.4s ease-in-out infinite; }}
@keyframes pulse {{ 0%,100% {{ opacity: .35 }} 50% {{ opacity: 1 }} }}
"""


def svg(h, body, css="", top=False, bottom=False):
    r = 22
    # rounded only where the panel starts/ends the poster
    tl = r if top else 0
    bl = r if bottom else 0
    path = (f"M{tl} 0H{W-tl}" + (f"A{tl} {tl} 0 0 1 {W} {tl}" if tl else "")
            + f"V{h-bl}" + (f"A{bl} {bl} 0 0 1 {W-bl} {h}" if bl else "")
            + f"H{bl}" + (f"A{bl} {bl} 0 0 1 0 {h-bl}" if bl else "")
            + f"V{tl}" + (f"A{tl} {tl} 0 0 1 {tl} 0" if tl else "") + "Z")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}">'
            f'<defs><clipPath id="c"><path d="{path}"/></clipPath><style>{BASE_CSS}{css}</style></defs>'
            f'<g clip-path="url(#c)"><rect width="{W}" height="{h}" fill="{BG}"/>{body}</g></svg>')


def write(name, text):
    (OUT / name).write_text(text, encoding="utf-8")


def d(i):  # stagger delay
    return f'style="animation-delay:{i:.2f}s"'


# ---------- numbers ----------
NUMBERS = [
    ("17,318", "places mapped in Sanchari"),
    ("10+", "apps built end to end"),
    ("5", "ERP portals, 5 industries"),
    ("3.7k", "lines in my voice agent"),
]


def numbers():
    h, col = 190, W // 4
    b = [f'<path d="M72 0.5H{W-72}" stroke="{FAINT}"/>']
    for i, (n, label) in enumerate(NUMBERS):
        x = 72 + i * (W - 144) // 4
        if i:
            b.append(f'<path d="M{x-28} 44V146" stroke="{FAINT}"/>')
        b.append(f'<g class="up" {d(.1+i*.12)}>'
                 f'<text class="s" x="{x}" y="108" fill="{ACC if i == 0 else INK}" font-size="58" font-weight="800" letter-spacing="-2">{e(n)}</text>'
                 f'<text class="m" x="{x+2}" y="140" fill="{MUTED}" font-size="14">{e(label)}</text></g>')
    return svg(h, "".join(b))


# ---------- work index ----------
WORK = [
    dict(name="Sanchari ಸಂಚಾರಿ", kind="Travel platform · Web", live=True,
         desc="Travel app for all of Karnataka: 31 districts, guides, trip planner",
         tags="Supabase · Postgres · Vercel · Google Maps"),
    dict(name="Buddy", kind="AI agent · Desktop",
         desc="Voice assistant that reads, writes and sends my WhatsApp",
         tags="Python · Gemini · UI Automation · TTS"),
    dict(name="ERP Suite", kind="Business software · Web",
         desc="Admin portals for schools, restaurants, clinics, stores, companies",
         tags="React · Vite · Supabase · RBAC"),
    dict(name="Success Academy", kind="School app · Android + Windows",
         desc="Student, parent, teacher and admin apps for one school",
         tags="React · Capacitor · Electron · Supabase"),
    dict(name="AI Money Tracker", kind="Finance · Android",
         desc="Plans budgets by chat, audits your month, encrypted sync",
         tags="Flutter · Supabase · E2E encryption"),
    dict(name="IronPulse", kind="Fitness · Android",
         desc="Gym app with QR attendance, for members and owners",
         tags="Flutter · QR"),
    dict(name="RaceIQ", kind="Motorsport · Android",
         desc="Phone on a rental kart in, F1-style lap report out",
         tags="Python · Flutter · telemetry"),
    dict(name="Spark Code", kind="Community · Web",
         desc="Rooms, coding contests and hiring for developers",
         tags="Web · realtime"),
    dict(name="Momenza", kind="Events · Web",
         desc="Guests scan a QR and drop photos into one event album",
         tags="Web · QR"),
]


def work_head():
    h = 150
    b = [f'<text class="m up" x="72" y="70" fill="{ACC}" font-size="14" letter-spacing="3">SELECTED WORK</text>',
         f'<text class="s up" {d(.15)} x="70" y="118" fill="{INK}" font-size="44" font-weight="800" letter-spacing="-1.5">Things I\'ve shipped</text>',
         f'<text class="m up" {d(.3)} x="{W-72}" y="118" text-anchor="end" fill="{MUTED}" font-size="14">{len(WORK):02d} projects · 2025 → now</text>',
         f'<path d="M72 149.5H{W-72}" stroke="{FAINT}"/>']
    return svg(h, "".join(b))


def work_row(i, p, last):
    h = 116
    live = (f'<circle class="pulse" cx="{W-80}" cy="40" r="4.5" fill="{TEAL}"/>'
            f'<text class="m" x="{W-92}" y="45" text-anchor="end" fill="{TEAL}" font-size="13" letter-spacing="2">LIVE</text>'
            if p.get("live") else "")
    kind_x = W - 72 - (64 if p.get("live") else 0)
    b = [f'<rect class="grow" x="72" y="0" width="56" height="2" fill="{ACC}" style="transform-origin:72px 0"/>',
         f'<g class="up" {d(.05)}>',
         f'<text class="m" x="72" y="52" fill="{ACC}" font-size="15">{i:02d}</text>',
         f'<text class="s" x="140" y="56" fill="{INK}" font-size="32" font-weight="800" letter-spacing="-1">{e(p["name"])}</text>',
         f'<text class="s" x="140" y="88" fill="{MUTED}" font-size="17">{e(p["desc"])}</text>',
         f'<text class="m" x="{kind_x}" y="45" text-anchor="end" fill="{MUTED}" font-size="13" letter-spacing="1">{e(p["kind"].upper())}</text>',
         f'<text class="m" x="{W-72}" y="87" text-anchor="end" fill="{INK}" fill-opacity=".72" font-size="13">{e(p["tags"])}</text>',
         live, '</g>']
    if not last:
        b.append(f'<path d="M72 {h-.5}H{W-72}" stroke="{FAINT}"/>')
    return svg(h, "".join(b))


# ---------- freelance ----------
SERVICES = [
    ("Websites & web apps", "landing pages to full platforms, deployed"),
    ("Mobile apps", "Android APKs and Flutter apps, Play Store ready"),
    ("ERP & admin portals", "billing, inventory, staff, roles, reports"),
    ("AI agents & automation", "chatbots, voice agents, WhatsApp workflows"),
    ("Backends", "Supabase / Postgres, auth, row-level security"),
]


def freelance():
    h = 470
    b = [f'<path d="M72 0.5H{W-72}" stroke="{FAINT}"/>',
         f'<circle class="pulse" cx="78" cy="72" r="5" fill="{TEAL}"/>',
         f'<text class="m up" x="94" y="77" fill="{TEAL}" font-size="14" letter-spacing="3">TAKING FREELANCE WORK</text>',
         f'<text class="s up" {d(.15)} x="70" y="150" fill="{INK}" font-size="56" font-weight="800" letter-spacing="-2">Got an idea?</text>',
         f'<text class="s up" {d(.25)} x="70" y="214" fill="{ACC}" font-size="56" font-weight="800" letter-spacing="-2">I\'ll build it.</text>',
         f'<text class="s up" {d(.35)} x="72" y="262" fill="{MUTED}" font-size="18">Design, code, database and deployment,</text>',
         f'<text class="s up" {d(.4)} x="72" y="288" fill="{MUTED}" font-size="18">handled by one person, start to finish.</text>']
    x0, y0, rh = 600, 70, 68
    for i, (t, sub) in enumerate(SERVICES):
        y = y0 + i * rh
        b.append(f'<g class="up" {d(.2+i*.1)}>'
                 f'<text class="m" x="{x0}" y="{y+30}" fill="{ACC}" font-size="13">{i+1:02d}</text>'
                 f'<text class="s" x="{x0+44}" y="{y+30}" fill="{INK}" font-size="21" font-weight="700">{e(t)}</text>'
                 f'<text class="m" x="{x0+44}" y="{y+52}" fill="{MUTED}" font-size="13">{e(sub)}</text></g>'
                 f'<path d="M{x0} {y+rh-.5}H{W-72}" stroke="{FAINT}"/>')
    b.append(f'<text class="m up" {d(.6)} x="72" y="400" fill="{INK}" font-size="15">→ start a project: link below</text>')
    return svg(h, "".join(b))


# ---------- stack ----------
STACK = [
    ("LANGUAGES", "Python · JavaScript · TypeScript · Dart · SQL"),
    ("FRONTEND", "React · Vite · Tailwind · Three.js · HTML/CSS"),
    ("MOBILE", "Flutter · Capacitor · Electron (desktop)"),
    ("BACKEND", "Supabase · PostgreSQL · Node · Vercel serverless"),
    ("AI", "Gemini · Claude · speech-to-text · TTS · agents"),
    ("ALSO", "Unreal Engine 5 · Git · Playwright · Windows automation"),
]


def stack():
    h = 120 + len(STACK) * 44 + 40
    b = [f'<path d="M72 0.5H{W-72}" stroke="{FAINT}"/>',
         f'<text class="m up" x="72" y="70" fill="{ACC}" font-size="14" letter-spacing="3">STACK</text>']
    for i, (k, v) in enumerate(STACK):
        y = 124 + i * 44
        b.append(f'<g class="up" {d(.1+i*.07)}>'
                 f'<text class="m" x="72" y="{y}" fill="{MUTED}" font-size="13" letter-spacing="2">{k}</text>'
                 f'<text class="s" x="260" y="{y}" fill="{INK}" font-size="19">{e(v)}</text></g>'
                 f'<path d="M72 {y+17.5}H{W-72}" stroke="{FAINT}"/>')
    return svg(h, "".join(b), bottom=True)


if __name__ == "__main__":
    write("numbers.svg", numbers())
    write("work.svg", work_head())
    for i, p in enumerate(WORK, 1):
        write(f"work-{i:02d}.svg", work_row(i, p, i == len(WORK)))
    write("freelance.svg", freelance())
    write("stack.svg", stack())
    print("built", len(list(OUT.glob("*.svg"))), "svgs")
