#!/usr/bin/env python3
"""Write the themed README SVG sources into assets/src/.

Every asset is generated twice, once per GitHub theme (-dark / -light),
from the same layout code. Run this, then scripts/build_assets.py to embed
the subsetted fonts:

    python scripts/make_sources.py && python scripts/build_assets.py
"""
from __future__ import annotations

import re
import textwrap
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets" / "src"

THEMES = {
    "dark": dict(
        bg="#0E0E0D", panel="#161615", panel2="#1C1C1A", line="#2A2A27", line2="#3A3935",
        text="#FAFAF9", text2="#E7E5E4", muted="#A8A29E", faint="#57534E",
        accent="#FB923C", accent2="#FDBA74", accentInk="#FED7AA",
        green="#4ADE80", greenInk="#86EFAC", dot="#FFFFFF", dotOp=".06", glowOp=".16",
    ),
    "light": dict(
        bg="#FFFFFF", panel="#FAFAF9", panel2="#F5F5F4", line="#E7E5E4", line2="#D6D3D1",
        text="#1C1917", text2="#292524", muted="#57534E", faint="#A8A29E",
        accent="#EA580C", accent2="#F97316", accentInk="#9A3412",
        green="#16A34A", greenInk="#15803D", dot="#000000", dotOp=".05", glowOp=".10",
    ),
}

FONT_CSS = (
    '.sans{font-family:"Geist",-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif}'
    '.mono{font-family:"Geist Mono",ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}'
)
REDUCED = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def e(s: str) -> str:
    return escape(s)


def frame(w: int, h: int, t: dict, title: str, desc: str, body: str, css: str = "", glow=(0.85, 0.3)) -> str:
    gx, gy = glow
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-labelledby="t d"><title id="t">{e(title)}</title><desc id="d">{e(desc)}</desc>'
        f'<defs><pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse">'
        f'<circle cx="2" cy="2" r="1" fill="{t["dot"]}" fill-opacity="{t["dotOp"]}"/></pattern>'
        f'<radialGradient id="glow" cx="{gx*100:.0f}%" cy="{gy*100:.0f}%" r="55%">'
        f'<stop offset="0" stop-color="{t["accent"]}" stop-opacity="{t["glowOp"]}"/>'
        f'<stop offset="1" stop-color="{t["accent"]}" stop-opacity="0"/></radialGradient>'
        f'<clipPath id="card"><rect width="{w}" height="{h}" rx="20"/></clipPath></defs>'
        f'<style>{FONT_CSS}{css}{REDUCED}</style>'
        f'<g clip-path="url(#card)"><rect width="{w}" height="{h}" fill="{t["bg"]}"/>'
        f'<rect width="{w}" height="{h}" fill="url(#dots)"/><rect width="{w}" height="{h}" fill="url(#glow)"/></g>'
        f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="19.5" fill="none" stroke="{t["line"]}"/>'
        f'<g stroke="{t["accent"]}" stroke-opacity=".55" stroke-width="1.5" fill="none">'
        f'<path d="M20 38V20h18"/><path d="M{w-38} 20h18v18"/><path d="M{w-20} {h-38}v18h-18"/><path d="M38 {h-20}H20v-18"/></g>'
        f"{body}</svg>"
    )


def mono_w(s: str, size: float) -> float:
    return len(s) * size * 0.6


# ---------------------------------------------------------------- hero
def hero(t: dict) -> str:
    W, H = 1200, 440
    spans = [
        ("client.request", 0.00, 1.00, "GET /krrish"),
        ("gateway.auth", 0.04, 0.10, "jwt verify"),
        ("service.handle", 0.14, 0.18, "express"),
        ("redis.geo", 0.32, 0.08, "georadius"),
        ("queue.publish", 0.40, 0.06, "bullmq"),
        ("worker.sandbox", 0.46, 0.38, "docker 256 MB"),
        ("socket.push", 0.86, 0.12, "verdict"),
    ]
    px, py, pw = 712, 112, 432
    bx, bw = px + 150, pw - 170
    rows = []
    for i, (name, start, dur, note) in enumerate(spans):
        y = py + 62 + i * 30
        delay = 0.25 + i * 0.35
        rows.append(
            f'<text x="{px+20}" y="{y+4}" class="mono" font-size="12" fill="{t["muted"]}">{"  "*(1 if i else 0)}{e(name)}</text>'
            f'<rect x="{bx}" y="{y-7}" width="{bw}" height="14" rx="3" fill="{t["panel2"]}"/>'
            f'<g style="transform-origin:{bx+start*bw:.1f}px {y}px;animation-delay:{delay:.2f}s" class="bar">'
            f'<rect x="{bx+start*bw:.1f}" y="{y-7}" width="{max(dur*bw,6):.1f}" height="14" rx="3" fill="{t["accent"]}" '
            f'fill-opacity="{1 if i in (0,5) else .7}"/></g>'
        )
    trace = (
        f'<rect x="{px}" y="{py}" width="{pw}" height="290" rx="14" fill="{t["panel"]}" stroke="{t["line"]}"/>'
        f'<text x="{px+20}" y="{py+30}" class="mono" font-size="12" letter-spacing="1"><tspan fill="{t["faint"]}">TRACE </tspan>'
        f'<tspan fill="{t["text2"]}">GET /krrish</tspan><tspan fill="{t["green"]}">  200</tspan>'
        f'<tspan fill="{t["faint"]}">  7 spans</tspan></text>'
        f'<line x1="{px+16}" y1="{py+44}" x2="{px+pw-16}" y2="{py+44}" stroke="{t["line"]}"/>'
        + "".join(rows)
        + f'<g class="scan"><line x1="{bx}" y1="{py+50}" x2="{bx}" y2="{py+262}" stroke="{t["accent"]}" stroke-opacity=".5" stroke-dasharray="2 4"/></g>'
        f'<text x="{px+20}" y="{py+278}" class="mono" font-size="11" fill="{t["faint"]}">the layer users never see</text>'
    )
    status = [("parivar-ai:", "muted"), (" redeploying", "accent"), (" · ", "faint"), ("npm:", "muted"),
              (" 9 packages", "green"), (" · ", "faint"), ("rag:", "muted"), (" in progress", "text2")]
    status_svg = "".join(f'<tspan fill="{t[c]}">{e(s)}</tspan>' for s, c in status)
    body = (
        f'<text x="64" y="62" class="mono" font-size="13" letter-spacing="2"><tspan fill="{t["text2"]}">KRRISH.KUMAR</tspan>'
        f'<tspan fill="{t["faint"]}"> / BACKEND.TRACE</tspan></text>'
        f'<g transform="translate(884 40)"><rect width="260" height="32" rx="16" fill="{t["green"]}" fill-opacity=".08" '
        f'stroke="{t["green"]}" stroke-opacity=".4"/><circle cx="20" cy="16" r="4" fill="{t["green"]}" class="led"/>'
        f'<text x="34" y="20.5" class="mono" font-size="11" fill="{t["greenInk"]}" letter-spacing="1">OPEN TO BACKEND &amp; AI ROLES</text></g>'
        f'<text x="64" y="176" class="sans" font-size="78" font-weight="600" fill="{t["text"]}" letter-spacing="-2.5">Krrish Kumar</text>'
        f'<text x="64" y="222" class="sans" font-size="25" font-weight="500" fill="{t["text2"]}">Backend &amp; AI Engineer</text>'
        f'<text x="64" y="254" class="sans" font-size="19" fill="{t["muted"]}">I build the systems behind intelligent products.</text>'
        f'<rect x="64" y="282" width="604" height="78" rx="12" fill="{t["panel"]}" stroke="{t["line"]}"/>'
        f'<text x="86" y="312" class="mono" font-size="15"><tspan fill="{t["faint"]}">~ </tspan><tspan fill="{t["accent"]}">$ </tspan>'
        f'<tspan fill="{t["text2"]}">krrish --status</tspan></text>'
        f'<clipPath id="tl"><rect x="86" y="324" width="570" height="26"/></clipPath>'
        f'<text x="86" y="341" class="mono" font-size="15">{status_svg}</text>'
        f'<g clip-path="url(#tl)"><g class="type"><rect x="86" y="324" width="590" height="26" fill="{t["panel"]}"/>'
        f'<rect x="87" y="328" width="9" height="17" fill="{t["accent"]}" class="caret"/></g></g>'
        f'<text x="64" y="398" class="mono" font-size="12" letter-spacing="1.5" fill="{t["faint"]}">NODE.JS · TYPESCRIPT · REDIS · QUEUES · LLM APIS</text>'
        + trace
    )
    css = (
        ".led{animation:led 2s ease-in-out infinite}@keyframes led{50%{opacity:.3}}"
        ".type{animation:type 10s steps(62,end) infinite}@keyframes type{0%{transform:translateX(0)}40%,100%{transform:translateX(560px)}}"
        ".caret{animation:caret 1s step-end infinite}@keyframes caret{50%{opacity:0}}"
        ".bar{animation:grow 8s cubic-bezier(.3,.7,.2,1) infinite both}"
        "@keyframes grow{0%{transform:scaleX(0);opacity:1}12%,88%{transform:scaleX(1);opacity:1}100%{transform:scaleX(1);opacity:.25}}"
        f".scan{{animation:scan 8s linear infinite}}@keyframes scan{{0%{{transform:translateX(0)}}100%{{transform:translateX({bw}px)}}}}"
    )
    return frame(W, H, t, "Krrish Kumar, Backend and AI Engineer",
                 "I build the systems behind intelligent products. Status: Parivar AI being redeployed, 9 npm packages shipped, RAG in progress. Open to backend and AI roles.",
                 body, css, glow=(0.8, 0.35))


# ---------------------------------------------------------------- stack strip
STACK = {
    "PRODUCTION": ["Node.js", "TypeScript", "Express", "Fastify", "Redis", "BullMQ", "RabbitMQ", "MongoDB",
                   "MySQL", "Socket.IO", "Docker", "JWT", "Zod", "Microservices", "LLM APIs"],
    "HANDS-ON": ["Python", "FastAPI", "RAG", "Embeddings", "Vector search", "Tool calling", "AWS EC2/S3",
                 "Nginx", "Next.js", "React"],
}


def stack(t: dict) -> str:
    W = 1200
    x0, maxx = 220, W - 56
    rows_svg, y = [], 64
    for label, items in STACK.items():
        hot = label == "PRODUCTION"
        rows_svg.append(f'<text x="56" y="{y+5}" class="mono" font-size="12" letter-spacing="2" fill="{t["accent"] if hot else t["faint"]}">{label}</text>')
        x = x0
        for i, it in enumerate(items):
            w = mono_w(it, 14) + 28
            if x + w > maxx:
                x, y = x0, y + 44
            rows_svg.append(
                f'<g class="pill" style="animation-delay:{i*0.12:.2f}s"><rect x="{x:.1f}" y="{y-15}" width="{w:.1f}" height="30" rx="15" '
                f'fill="{t["accent"] if hot else t["panel2"]}" fill-opacity="{".1" if hot else "1"}" stroke="{t["accent"] if hot else t["line2"]}" '
                f'stroke-opacity="{".45" if hot else "1"}"/><text x="{x+14:.1f}" y="{y+5}" class="mono" font-size="14" '
                f'fill="{t["accentInk"] if hot else t["muted"]}">{e(it)}</text></g>'
            )
            x += w + 10
        y += 62
    H = y - 8
    body = "".join(rows_svg)
    css = ".pill{animation:in 1s ease-out both}@keyframes in{from{opacity:0}to{opacity:1}}"
    return frame(W, H, t, "Stack",
                 "Production: " + ", ".join(STACK["PRODUCTION"]) + ". Hands-on: " + ", ".join(STACK["HANDS-ON"]) + ".",
                 body, css, glow=(0.1, 0.5))


# ---------------------------------------------------------------- projects
def project(t: dict, idx: str, kicker: str, name: str, lines: list[str], stackline: str,
            metrics: list[tuple[str, str]], diagram: str, css: str, desc: str) -> str:
    W, H = 1200, 320
    m = ""
    for i, (big, small) in enumerate(metrics):
        x = 56 + i * 230
        m += (f'<text x="{x}" y="262" class="sans" font-size="26" font-weight="600" fill="{t["text"]}">{e(big)}</text>'
              f'<text x="{x}" y="286" class="mono" font-size="11" letter-spacing="1" fill="{t["faint"]}">{e(small)}</text>')
    body = (
        f'<text x="56" y="62" class="mono" font-size="13" letter-spacing="2"><tspan fill="{t["faint"]}">{idx} </tspan>'
        f'<tspan fill="{t["accent"]}">{e(kicker)}</tspan></text>'
        f'<text x="56" y="120" class="sans" font-size="46" font-weight="600" fill="{t["text"]}" letter-spacing="-1">{e(name)}</text>'
        + "".join(f'<text x="56" y="{156+i*27}" class="sans" font-size="18" fill="{t["muted"]}">{e(l)}</text>' for i, l in enumerate(lines))
        + f'<text x="56" y="224" class="mono" font-size="12" letter-spacing="1" fill="{t["text2"]}">{e(stackline)}</text>'
        + m
        + f'<rect x="740" y="36" width="404" height="248" rx="16" fill="{t["panel"]}" stroke="{t["line"]}"/>'
        + diagram
        + f'<text x="1144" y="306" class="mono" font-size="11" letter-spacing="1" fill="{t["accent"]}" text-anchor="end">VIEW SOURCE →</text>'
    )
    return frame(W, H, t, f"{name}: {kicker.lower()}", desc, body, css, glow=(0.78, 0.4))


def node(t, x, y, w, label, hot=False):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="34" rx="8" fill="{t["accent"] if hot else t["panel2"]}" '
            f'fill-opacity="{".12" if hot else "1"}" stroke="{t["accent"] if hot else t["line2"]}" stroke-opacity="{".6" if hot else "1"}"/>'
            f'<text x="{x+w/2}" y="{y+22}" class="mono" font-size="12" text-anchor="middle" fill="{t["accentInk"] if hot else t["text2"]}">{e(label)}</text>')


def algoforge(t):
    d = (
        f'<text x="764" y="68" class="mono" font-size="11" letter-spacing="1" fill="{t["faint"]}">SUBMISSION PATH</text>'
        + node(t, 764, 86, 104, "submit") + node(t, 892, 86, 112, "BullMQ") + node(t, 1028, 86, 96, "evaluator")
        + f'<rect x="892" y="150" width="232" height="72" rx="10" fill="none" stroke="{t["accent"]}" stroke-dasharray="4 4" stroke-opacity=".7"/>'
        f'<text x="908" y="172" class="mono" font-size="11" fill="{t["accent"]}">docker sandbox</text>'
        f'<text x="908" y="196" class="mono" font-size="12" fill="{t["text2"]}">256 MB · 2 s · fresh per run</text>'
        f'<text x="908" y="212" class="mono" font-size="11" fill="{t["faint"]}">python · java · c++</text>'
        + node(t, 764, 238, 120, "socket push", True)
        + f'<path d="M868 103h24M1004 103h24M1076 120v30M892 186h-70v52" fill="none" stroke="{t["line2"]}" class="flow"/>'
        f'<circle r="4" fill="{t["accent"]}" class="pk"><animateMotion dur="4s" repeatCount="indefinite" path="M816 103H1076V186H822V255"/></circle>'
    )
    css = ".flow{stroke-dasharray:4 5;animation:dash 1.2s linear infinite}@keyframes dash{to{stroke-dashoffset:-18}}"
    return project(t, "02 / 04", "CODE EXECUTION", "AlgoForge",
                   ["A LeetCode-style judge that runs untrusted code in a fresh", "Docker sandbox and pushes the verdict live."],
                   "TYPESCRIPT · FASTIFY · BULLMQ · DOCKER · SOCKET.IO",
                   [("256 MB · 2 s", "SANDBOX CAP PER RUN"), ("3 runtimes", "PYTHON · JAVA · C++")], d, css,
                   "A LeetCode-style judge: each submission runs in a fresh Docker container capped at 256 MB with a 2 second output timeout, in Python, Java or C++, and the verdict is pushed over Socket.IO. TypeScript, Fastify, BullMQ, Docker.")


def ridewave(t):
    cx, cy = 942, 166
    drivers = [(-120, -60), (-70, 60), (40, -80), (110, 30), (150, -50), (-150, 20), (70, 85)]
    near = {1, 2, 3}
    dots = ""
    for i, (dx, dy) in enumerate(drivers):
        hot = i in near
        dots += (f'<circle cx="{cx+dx}" cy="{cy+dy}" r="{6 if hot else 4}" fill="{t["accent"] if hot else t["faint"]}"'
                 f'{" class=\"ping\"" if hot else ""} style="animation-delay:{i*0.4:.1f}s"/>')
        if hot:
            dots += f'<line x1="{cx}" y1="{cy}" x2="{cx+dx}" y2="{cy+dy}" stroke="{t["accent"]}" stroke-opacity=".5" class="flow"/>'
    d = (
        f'<text x="764" y="68" class="mono" font-size="11" letter-spacing="1" fill="{t["faint"]}">GEORADIUS 3 KM</text>'
        f'<circle cx="{cx}" cy="{cy}" r="100" fill="{t["accent"]}" fill-opacity=".05" stroke="{t["accent"]}" stroke-opacity=".35" stroke-dasharray="3 5"/>'
        f'<circle cx="{cx}" cy="{cy}" r="100" fill="none" stroke="{t["accent"]}" class="sweep"/>'
        + dots
        + f'<circle cx="{cx}" cy="{cy}" r="9" fill="{t["text"]}"/><circle cx="{cx}" cy="{cy}" r="4" fill="{t["bg"]}"/>'
        f'<text x="1124" y="270" class="mono" font-size="11" text-anchor="end" fill="{t["muted"]}">3 offers · 0 broadcasts</text>'
    )
    css = (f".sweep{{transform-origin:{cx}px {cy}px;animation:sw 3s ease-out infinite}}@keyframes sw{{0%{{transform:scale(.1);opacity:.8}}100%{{transform:scale(1);opacity:0}}}}"
           ".ping{animation:led 2s ease-in-out infinite}@keyframes led{50%{opacity:.35}}"
           ".flow{stroke-dasharray:3 5;animation:dash 1s linear infinite}@keyframes dash{to{stroke-dashoffset:-16}}")
    return project(t, "03 / 04", "REAL-TIME BACKEND", "RideWave",
                   ["Finds nearby drivers the moment you book and sends the", "offer only to their sockets."],
                   "REDIS GEO · SOCKET.IO · MONGODB · EXPRESS",
                   [("1 query", "GEORADIUS FOR NEARBY DRIVERS"), ("0 broadcasts", "OFFERS TO ADDRESSED SOCKETS")], d, css,
                   "RideWave, real-time ride matching. One GEORADIUS query finds every nearby driver; offers go only to addressed sockets, with zero broadcasts. Redis GEO, Socket.IO, MongoDB, Express.")


def airline(t):
    svcs = [("gateway", 764, 86), ("auth", 900, 86), ("flights", 1028, 86), ("booking", 900, 156), ("reminder", 1028, 226)]
    d = f'<text x="764" y="68" class="mono" font-size="11" letter-spacing="1" fill="{t["faint"]}">5 SERVICES · 1 QUEUE</text>'
    for name, x, y in svcs:
        d += node(t, x, y, 96 if x != 764 else 112, name, name == "booking")
    d += (
        node(t, 764, 226, 112, "RabbitMQ")
        + f'<path d="M876 103h24M996 103h32M948 120v36M900 173H820v53M876 243h152" fill="none" stroke="{t["line2"]}" class="flow"/>'
        f'<circle r="4" fill="{t["accent"]}"><animateMotion dur="3.5s" repeatCount="indefinite" path="M900 173H820V243H1028"/></circle>'
        f'<text x="1124" y="190" class="mono" font-size="11" text-anchor="end" fill="{t["muted"]}">responds first,</text>'
        f'<text x="1124" y="206" class="mono" font-size="11" text-anchor="end" fill="{t["muted"]}">emails later</text>'
    )
    css = ".flow{stroke-dasharray:4 5;animation:dash 1.2s linear infinite}@keyframes dash{to{stroke-dashoffset:-18}}"
    return project(t, "04 / 04", "MICROSERVICES", "Airline Booking",
                   ["Five services that each own their data, so a slow email", "server never slows down a booking."],
                   "RABBITMQ · MYSQL · SEQUELIZE · API GATEWAY · JWT",
                   [("5 services", "EACH OWNS ITS MIGRATIONS"), ("async email", "BOOKINGS NEVER WAIT")], d, css,
                   "Airline Booking System: five microservices, each owning its models and migrations; email is asynchronous via RabbitMQ so a booking never waits on it. RabbitMQ, MySQL, Sequelize, API gateway, JWT.")


# ---------------------------------------------------------------- npm cards
PACKAGES = [
    ("webhook-crash-lab", "TESTING", "Crash-test webhook handlers with duplicate, concurrent, out-of-order and forged deliveries."),
    ("webhook-crash-lab-mcp", "MCP", "MCP server that runs the crash lab from your editor and re-runs until the handler survives."),
    ("secret-blast-radius", "SECURITY", "See which credentials a malicious npm install could steal, then get an ordered rotation plan."),
    ("claim-once", "REDIS", "Run a side effect at most once per key across workers: leases, fencing tokens, in_doubt state."),
    ("llm-pacer", "REDIS", "One shared RPM, TPM and concurrency budget for LLM API calls across every worker."),
    ("zod-india", "VALIDATION", "Zod schemas for GSTIN, PAN, Aadhaar, IFSC and UPI, with checksums and lakh/crore."),
    ("create-bullmq-app", "SCAFFOLD", "Scaffold a BullMQ + TypeScript service: Hono, Express or Fastify, workers, Bull Board."),
    ("eslint-plugin-bullmq", "LINT", "Lint rules for BullMQ production pitfalls: error listeners, connections, jobId dedupe."),
    ("eslint-plugin-webhook-safety", "LINT", "Lint rules for webhook handlers: raw body, signature checks and idempotency."),
]


def pkg_card(t: dict, i: int, name: str, tag: str, desc: str) -> str:
    W, H = 400, 236
    lines = textwrap.wrap(desc, 37)
    tw = mono_w(tag, 11) + 22
    size = 21 if len(name) <= 22 else 17
    body = (
        f'<text x="28" y="44" class="mono" font-size="12" fill="{t["faint"]}">{i:02d}</text>'
        f'<rect x="{W-28-tw:.1f}" y="27" width="{tw:.1f}" height="24" rx="12" fill="{t["accent"]}" fill-opacity=".1" stroke="{t["accent"]}" stroke-opacity=".45"/>'
        f'<text x="{W-28-tw/2:.1f}" y="43" class="mono" font-size="11" letter-spacing="1" text-anchor="middle" fill="{t["accentInk"]}">{tag}</text>'
        f'<text x="28" y="94" class="mono" font-size="{size}" font-weight="600" fill="{t["text"]}">{e(name)}</text>'
        + "".join(f'<text x="28" y="{128+j*23}" class="sans" font-size="16" fill="{t["muted"]}">{e(l)}</text>' for j, l in enumerate(lines[:3]))
        + f'<line x1="28" y1="{H-46}" x2="{W-28}" y2="{H-46}" stroke="{t["line"]}"/>'
        f'<text x="28" y="{H-22}" class="mono" font-size="12"><tspan fill="{t["accent"]}">$ </tspan><tspan fill="{t["text2"]}">npm i {e(name)}</tspan></text>'
    )
    return frame(W, H, t, f"{name} on npm", desc, body, "", glow=(1.0, 0.0))


# ---------------------------------------------------------------- merged upstream
MERGED = [
    ("changesets", "#2382", "Find the commit that adds a file without git log --follow", "21 DEC 2026", ""),
    ("pg-boss", "#1064", "Wait for a running heartbeat before settling a batch", "18 DEC 2026", ""),
    ("graphile/worker", "#649", "Add a dedicated page for the local queue options", "13 DEC 2026", ""),
    ("psycopg", "#1518", "Add PGconn.ssl_attribute() and ssl_attribute_names", "12 DEC 2026", ""),
    ("h3", "#1705", "Stop sharing a pending lazy handler load between requests", "11 DEC 2026", ""),
    ("datacontract-cli", "#1863", "Run MySQL checks on the server instead of copying the table", "07 DEC 2026", ""),
    ("pg-boss", "#1024", "Wake workers when every racing group fetch gives its job back", "01 DEC 2026", ""),
    ("hol-guard", "#5695", "Add the secret-blast-radius command extension", "17 NOV 2026", "shipped in v3.60.0"),
    ("postgres.js", "#1315", "Reject waiting queries when a connection error has no stack", "11 NOV 2026", ""),
    ("mikro-orm", "#8498", "Keep element type modifiers when introspecting array columns", "04 NOV 2026", ""),
    ("mikro-orm", "#8506", "Resolve inherited columns in TPT child formulas to the parent alias", "04 NOV 2026", ""),
    ("hol-guard", "#6868", "Carry reviewed literals on the unclassified rule", "01 NOV 2026", ""),
    ("mikro-orm", "#8527", "Select the right column in joined loading on a name clash", "31 OCT 2026", ""),
]


def merged(t: dict) -> str:
    W = 1200
    top = 96
    rows = ""
    for i, (repo, num, title, date, note) in enumerate(MERGED):
        y = top + i * 56
        head = i == 0
        rows += (
            f'<circle cx="72" cy="{y}" r="{7 if head else 5}" fill="{t["accent"] if head else t["bg"]}" stroke="{t["accent"]}" stroke-width="2"'
            f'{" class=\"led\"" if head else ""}/>'
            f'<text x="100" y="{y+5}" class="mono" font-size="15" font-weight="600" fill="{t["text"]}">{e(repo)}</text>'
            f'<text x="{100+mono_w(repo,15)+10:.0f}" y="{y+5}" class="mono" font-size="15" fill="{t["accent"]}">{num}</text>'
            f'<text x="330" y="{y+5}" class="sans" font-size="16" fill="{t["muted"]}">{e(title)}</text>'
            f'<text x="{W-56}" y="{y+5}" class="mono" font-size="11" letter-spacing="1" text-anchor="end" fill="{t["faint"]}">{date}</text>'
        )
        if note:
            nw = mono_w(note.upper(), 10) + 20
            rows += (f'<rect x="{W-56-120-nw:.0f}" y="{y-11}" width="{nw:.0f}" height="22" rx="11" fill="{t["green"]}" fill-opacity=".1" stroke="{t["green"]}" stroke-opacity=".45"/>'
                     f'<text x="{W-56-120-nw/2:.0f}" y="{y+4}" class="mono" font-size="10" letter-spacing="1" text-anchor="middle" fill="{t["greenInk"]}">{e(note.upper())}</text>')
    H = top + len(MERGED) * 56 + 8
    body = (
        f'<text x="56" y="56" class="mono" font-size="13" letter-spacing="2"><tspan fill="{t["accent"]}">$ </tspan>'
        f'<tspan fill="{t["text2"]}">git log --author=krrish --merged</tspan><tspan fill="{t["faint"]}">  upstream</tspan></text>'
        f'<line x1="72" y1="{top}" x2="72" y2="{top+(len(MERGED)-1)*56}" stroke="{t["line2"]}" stroke-width="2"/>'
        + rows
    )
    css = ".led{animation:led 2s ease-in-out infinite}@keyframes led{50%{opacity:.35}}"
    desc = "Merged upstream: " + "; ".join(f"{r} {n} {ti} ({d}{', ' + no if no else ''})" for r, n, ti, d, no in MERGED) + "."
    return frame(W, H, t, "Merged upstream pull requests", desc, body, css, glow=(0.95, 0.1))


# ---------------------------------------------------------------- contact
def contact(t: dict) -> str:
    W, H = 1200, 220
    body = (
        f'<text x="56" y="64" class="mono" font-size="13" letter-spacing="2" fill="{t["faint"]}">// CONTACT</text>'
        f'<text x="56" y="118" class="sans" font-size="38" font-weight="600" fill="{t["text"]}" letter-spacing="-1">Let\'s build something that works at scale.</text>'
        f'<text x="56" y="158" class="mono" font-size="16"><tspan fill="{t["accent"]}">$ </tspan><tspan fill="{t["text2"]}">mail krrishkumar200803@gmail.com</tspan>'
        f'<tspan fill="{t["faint"]}">  # replies within a day</tspan></text>'
        f'<rect x="{56+mono_w("$ mail krrishkumar200803@gmail.com  # replies within a day",16)+8:.0f}" y="144" width="9" height="18" fill="{t["accent"]}" class="caret"/>'
        f'<text x="56" y="194" class="mono" font-size="12" letter-spacing="1.5" fill="{t["green"]}">OPEN TO BACKEND, AI &amp; FOUNDING-ENGINEER ROLES</text>'
    )
    css = ".caret{animation:caret 1s step-end infinite}@keyframes caret{50%{opacity:0}}"
    return frame(W, H, t, "Contact", "Let's build something that works at scale. Email krrishkumar200803@gmail.com; I reply within a day. Open to backend, AI and founding-engineer roles.", body, css, glow=(0.9, 0.9))


PARIVAR_LIGHT = {
    "#121211": "#FFFFFF", 'fill="#fff" fill-opacity=".06"': 'fill="#000" fill-opacity=".05"',
    "#FAFAF9": "#1C1917", "#E7E5E4": "#292524", "#A8A29E": "#57534E", "#57534E": "#A8A29E",
    "#171716": "#FAFAF9", "#2A2A27": "#E7E5E4", "#1F1F1D": "#F5F5F4", "#FB923C": "#EA580C",
    "#FED7AA": "#9A3412", "#4ADE80": "#16A34A", "#86EFAC": "#15803D", "#D6D3D1": "#44403C",
}


def parivar_light() -> str:
    svg = (SRC / "parivar-ai.svg").read_text(encoding="utf-8")
    pattern = re.compile("|".join(re.escape(k) for k in PARIVAR_LIGHT))
    return pattern.sub(lambda m: PARIVAR_LIGHT[m.group(0)], svg)


def main() -> None:
    SRC.mkdir(parents=True, exist_ok=True)
    (SRC / "parivar-ai-light.svg").write_text(parivar_light(), encoding="utf-8")
    for mode, t in THEMES.items():
        out = {
            f"hero-{mode}": hero(t),
            f"stack-{mode}": stack(t),
            f"algoforge-{mode}": algoforge(t),
            f"ridewave-{mode}": ridewave(t),
            f"airline-{mode}": airline(t),
            f"merged-{mode}": merged(t),
            f"contact-{mode}": contact(t),
        }
        for i, (name, tag, desc) in enumerate(PACKAGES, 1):
            out[f"pkg-{name}-{mode}"] = pkg_card(t, i, name, tag, desc)
        for name, svg in out.items():
            (SRC / f"{name}.svg").write_text(svg, encoding="utf-8")
    print("sources written to", SRC)


if __name__ == "__main__":
    main()
