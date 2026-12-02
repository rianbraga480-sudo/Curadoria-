# -*- coding: utf-8 -*-
"""Identidad visual Mesa Ligera compartida por PDFs e imágenes."""

PALETA = {
    "salvia": "#2F5D50",      # primario
    "salvia_osc": "#1E3F36",
    "salvia_claro": "#DCEBDF",
    "curcuma": "#E8A33D",     # acento
    "terracota": "#D9653B",   # CTA
    "crema": "#FBF6EE",       # fondo
    "tinta": "#1F2A24",       # texto
    "gris": "#6B7A72",
}

CSS_BASE = """
:root{--salvia:#2F5D50;--salvia-osc:#1E3F36;--salvia-claro:#DCEBDF;--curcuma:#E8A33D;--terracota:#D9653B;--crema:#FBF6EE;--tinta:#1F2A24;--gris:#6B7A72;}
*{box-sizing:border-box;margin:0;padding:0}
@page{size:A4;margin:16mm 15mm 16mm 15mm}
@page :first{margin:0}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:'Inter',sans-serif;color:var(--tinta);font-size:10.5pt;line-height:1.5;background:#fff}
h1,h2,h3,h4{font-family:'Inter Display','Inter',sans-serif;color:var(--salvia-osc);line-height:1.15}
h1{font-size:26pt;font-weight:800;letter-spacing:-.02em;margin-bottom:8pt}
h2{font-size:17pt;font-weight:800;margin:4pt 0 8pt}
h3{font-size:12.5pt;font-weight:700;margin:10pt 0 4pt}
p{margin:0 0 6pt}
ul,ol{margin:0 0 8pt 16pt}
li{margin-bottom:2pt}
.serif{font-family:'Caladea','Bitstream Charter',serif;font-style:italic;font-weight:400}
.kicker{font-size:8.5pt;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--terracota);margin-bottom:4pt}
.break{break-before:page}
.avoid{break-inside:avoid}
.cover{width:210mm;height:297mm;background:var(--salvia);color:var(--crema);position:relative;overflow:hidden;padding:24mm 20mm;display:flex;flex-direction:column}
.cover .brand{font-family:'Inter Display';font-weight:800;font-size:13pt;letter-spacing:.18em;text-transform:uppercase;color:var(--curcuma)}
.cover h1{color:var(--crema);font-size:46pt;line-height:1.02;margin-top:38mm}
.cover .sub{font-size:15pt;color:var(--salvia-claro);margin-top:10pt;max-width:140mm}
.cover .tag{display:inline-block;background:var(--curcuma);color:var(--tinta);font-weight:800;padding:6pt 12pt;border-radius:30pt;font-size:11pt;margin-top:16pt}
.cover .circle{position:absolute;border-radius:50%}
.cover .foot{margin-top:auto;font-size:9pt;color:var(--salvia-claro);opacity:.85}
.cover .emoji{position:absolute;right:18mm;bottom:40mm;font-size:72pt;line-height:1.1;text-align:right}
.box{background:var(--crema);border-radius:10pt;padding:10pt 12pt;margin:8pt 0}
.box.verde{background:var(--salvia-claro)}
.box.borde{background:#fff;border:1.5pt solid var(--salvia-claro)}
.nota{font-size:8.5pt;color:var(--gris)}
table{width:100%;border-collapse:collapse;margin:6pt 0 10pt;font-size:9pt}
th{background:var(--salvia);color:#fff;text-align:left;padding:5pt 6pt;font-weight:700}
td{padding:5pt 6pt;border-bottom:.6pt solid #E3E8E4;vertical-align:top}
tr:nth-child(even) td{background:#F7F9F7}
.receta{break-inside:avoid;border:1.2pt solid var(--salvia-claro);border-radius:10pt;padding:10pt 12pt;margin:0 0 10pt}
.receta h3{margin-top:0;display:flex;justify-content:space-between;gap:8pt}
.receta .id{font-family:'JetBrains Mono';font-size:8pt;background:var(--salvia);color:#fff;border-radius:4pt;padding:1pt 5pt;margin-right:6pt;vertical-align:2pt}
.receta .meta{font-size:8.5pt;color:var(--gris);margin-bottom:4pt}
.receta .cols{display:grid;grid-template-columns:42% 58%;gap:12pt}
.receta ul,.receta ol{margin-left:13pt;font-size:9.4pt}
.receta .tip{font-size:9pt;background:var(--crema);border-left:3pt solid var(--curcuma);padding:4pt 8pt;margin-top:6pt;border-radius:0 6pt 6pt 0}
.check li{list-style:none;margin-left:-14pt}
.check li:before{content:'☐  ';color:var(--salvia)}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:10pt}
.grid3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8pt}
.pill{display:inline-block;background:var(--salvia-claro);color:var(--salvia-osc);border-radius:20pt;padding:1pt 8pt;font-size:8.5pt;font-weight:700;margin:0 3pt 3pt 0}
.sec{background:var(--salvia);color:#fff;border-radius:12pt;padding:18pt 18pt;margin-bottom:12pt}
.sec h1,.sec h2{color:#fff}
.sec .kicker{color:var(--curcuma)}
.linea{height:18pt;border-bottom:.8pt solid #C9D3CC}
"""

def cover(titulo, sub, tag, emoji, brand="Mesa Ligera", foot="© Mesa Ligera · Uso personal. Prohibida su reventa o distribución.", bg=None):
    style = f' style="background:{bg}"' if bg else ""
    return f"""<section class="cover"{style}>
<div class="circle" style="width:150mm;height:150mm;right:-55mm;top:-45mm;background:rgba(232,163,61,.18)"></div>
<div class="circle" style="width:90mm;height:90mm;left:-30mm;bottom:-25mm;background:rgba(220,235,223,.10)"></div>
<div class="brand">{brand}</div>
<h1>{titulo}</h1>
<div class="sub">{sub}</div>
<div><span class="tag">{tag}</span></div>
<div class="emoji">{emoji}</div>
<div class="foot">{foot}</div>
</section>"""

def doc(title, body):
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{title}</title><style>{CSS_BASE}</style></head><body>{body}</body></html>"""
