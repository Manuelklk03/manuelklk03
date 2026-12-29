#!/usr/bin/env python3
"""Genera las tarjetas SVG (dark/light) del README de perfil de Manuel.
Editar los datos aquí y ejecutar: python3 tools/build.py
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(parents=True, exist_ok=True)

THEMES = {
    "dark": dict(bg="#0b1110", card="#101816", line="#22332c", text="#edf5f0", muted="#9db4a8", accent="#2fbf71", orange="#f2994a"),
    "light": dict(bg="#f7f8f7", card="#ffffff", line="#d9e2dc", text="#14201a", muted="#5b6f64", accent="#0b7a45", orange="#c96a1e"),
}

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;")

def card(name, height, body, title):
    for theme, c in THEMES.items():
        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 {height}" width="1200" height="{height}" role="img" aria-label="{esc(title)}">
<rect width="1200" height="{height}" rx="24" fill="{c['bg']}"/>
{body(c)}
</svg>
'''
        (OUT / f"{name}-{theme}.svg").write_text(svg)

def hero(c):
    return f'''
<rect x="36" y="36" width="1128" height="248" rx="20" fill="{c['card']}" stroke="{c['line']}"/>
<circle cx="92" cy="84" r="8" fill="#ff5f57"/><circle cx="120" cy="84" r="8" fill="#febc2e"/><circle cx="148" cy="84" r="8" fill="#28c840"/>
<text x="72" y="152" font-family="Consolas,Menlo,monospace" font-size="30" fill="{c['accent']}">$ manuel --full-stack</text>
<text x="72" y="212" font-family="system-ui,sans-serif" font-size="54" font-weight="800" fill="{c['text']}">Manuel Casinos Pérez</text>
<text x="74" y="252" font-family="system-ui,sans-serif" font-size="25" fill="{c['muted']}">Desarrollador Full Stack Junior · Valencia · remoto donde acepten residentes en España</text>
<text x="900" y="150" font-family="Consolas,Menlo,monospace" font-size="92" font-weight="700" fill="{c['orange']}">λ</text>
<text x="872" y="205" font-family="system-ui,sans-serif" font-size="21" font-weight="700" fill="{c['muted']}">VALVEDEX · v1.0</text>'''

def stack(c):
    rows = [
        ("Backend", "Java · Spring Boot · APIs REST · JPA · PostgreSQL"),
        ("Frontend", "Angular · React · Next.js · TypeScript · Vue"),
        ("Producto", "Identidad visual · UX · documentación · estado honesto"),
        ("Entrega", "Git/GitHub · Docker · CI/CD · DevOps · automatización con IA"),
    ]
    out = [f'<rect x="36" y="24" width="1128" height="216" rx="20" fill="{c["card"]}" stroke="{c["line"]}"/>',
           f'<text x="72" y="78" font-family="system-ui,sans-serif" font-size="24" font-weight="800" letter-spacing="3" fill="{c["accent"]}">STACK</text>']
    y = 122
    for label, value in rows:
        out.append(f'<text x="72" y="{y}" font-family="system-ui,sans-serif" font-size="23" font-weight="700" fill="{c["text"]}">{label}</text>')
        out.append(f'<text x="250" y="{y}" font-family="system-ui,sans-serif" font-size="23" fill="{c["muted"]}">{esc(value)}</text>')
        y += 38
    return "\n".join(out)

def valvedex(c):
    return f'''
<rect x="36" y="24" width="1128" height="232" rx="20" fill="{c['card']}" stroke="{c['orange']}" stroke-width="2"/>
<text x="72" y="92" font-family="system-ui,sans-serif" font-size="42" font-weight="800" fill="{c['text']}">λ ValveDex</text>
<text x="74" y="138" font-family="system-ui,sans-serif" font-size="25" fill="{c['muted']}">Enciclopedia interactiva de Valve: cinco sagas, intro y mapa 3D,</text>
<text x="74" y="174" font-family="system-ui,sans-serif" font-size="25" fill="{c['muted']}">dossieres por juego e identidad propia por universo.</text>
<text x="74" y="222" font-family="Consolas,Menlo,monospace" font-size="22" fill="{c['orange']}">Next.js · React · TypeScript · Three.js · GSAP · v1.0 en curso</text>'''

def projects(c):
    items = [
        ("Digital Fit", "Angular + Spring Boot · mapa · desplegado", c["accent"]),
        ("Furniro", "React + NestJS · checkout · equipo · CI/CD", c["accent"]),
        ("PulseWatch", "FastAPI + React · incidencias · seguridad SSRF", "#64c8ef"),
        ("PartePro", "Vue 3 · avisos y partes para técnicos", "#c6b3ff"),
        ("Cerrajería NOA", "Web cliente real · Next.js · 3 idiomas", c["orange"]),
        ("Portfolio", "Astro + Three.js · terminal Matrix · CV", c["accent"]),
    ]
    out = [f'<rect x="36" y="24" width="1128" height="292" rx="20" fill="{c["card"]}" stroke="{c["line"]}"/>',
           f'<text x="72" y="78" font-family="system-ui,sans-serif" font-size="24" font-weight="800" letter-spacing="3" fill="{c["accent"]}">PROYECTOS</text>']
    for i, (name, desc, color) in enumerate(items):
        x = 72 + (i % 2) * 552
        y = 116 + (i // 2) * 66
        out.append(f'<circle cx="{x+8}" cy="{y-8}" r="7" fill="{color}"/>')
        out.append(f'<text x="{x+30}" y="{y}" font-family="system-ui,sans-serif" font-size="25" font-weight="700" fill="{c["text"]}">{esc(name)}</text>')
        out.append(f'<text x="{x+30}" y="{y+30}" font-family="system-ui,sans-serif" font-size="20" fill="{c["muted"]}">{esc(desc)}</text>')
    return "\n".join(out)

def contact(c):
    return f'''
<rect x="36" y="24" width="1128" height="132" rx="20" fill="{c['card']}" stroke="{c['line']}"/>
<text x="72" y="86" font-family="system-ui,sans-serif" font-size="30" font-weight="800" fill="{c['text']}">Primera oportunidad Full Stack Junior</text>
<text x="74" y="126" font-family="system-ui,sans-serif" font-size="23" fill="{c['muted']}">Portfolio y CV · LinkedIn · GitHub — manuelcasinos.es</text>'''

card("hero", 320, hero, "Manuel Casinos Pérez, desarrollador Full Stack Junior en Valencia")
card("stack", 264, stack, "Stack: Java, Spring Boot, Angular, React, Next.js, TypeScript, Docker y CI/CD")
card("valvedex", 280, valvedex, "ValveDex, enciclopedia interactiva de Valve, v1.0 en curso")
card("projects", 340, projects, "Proyectos: Digital Fit, Furniro, PulseWatch, PartePro, Cerrajería NOA y Portfolio")
card("contact", 180, contact, "Contacto: portfolio, LinkedIn y GitHub")
print("Tarjetas generadas en", OUT)
