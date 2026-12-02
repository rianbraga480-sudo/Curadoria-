# -*- coding: utf-8 -*-
"""Genera capas 500x500, banner 960x288 y 3 creativos (1080x1350 y 1080x1080) en HTML para render.cjs."""
import json, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
HTML = os.path.join(os.path.dirname(__file__), "html_img"); os.makedirs(HTML, exist_ok=True)
JOBS = []

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
:root{--salvia:#2F5D50;--osc:#1E3F36;--claro:#DCEBDF;--curcuma:#E8A33D;--terra:#D9653B;--crema:#FBF6EE;--tinta:#1F2A24}
body{font-family:'Inter',sans-serif;color:var(--tinta);overflow:hidden}
.disp{font-family:'Inter Display','Inter',sans-serif;font-weight:800;letter-spacing:-.02em;line-height:1.02}
.serif{font-family:'Caladea',serif;font-style:italic;font-weight:400}
.canvas{position:relative;overflow:hidden}
.blob{position:absolute;border-radius:50%}
.book{position:relative;border-radius:4px 10px 10px 4px;box-shadow:18px 22px 40px rgba(0,0,0,.28),2px 2px 0 rgba(255,255,255,.15) inset;overflow:hidden;display:flex;flex-direction:column;justify-content:space-between}
.book:before{content:'';position:absolute;left:0;top:0;bottom:0;width:7%;background:linear-gradient(90deg,rgba(0,0,0,.28),rgba(255,255,255,.12) 60%,rgba(0,0,0,0));z-index:2}
.book .bk-brand{font-weight:800;letter-spacing:.16em;text-transform:uppercase;color:var(--curcuma)}
.book .bk-title{color:#fff}
.book .bk-sub{color:var(--claro)}
.book .bk-emo{text-align:right}
.chip{display:inline-block;border-radius:999px;font-weight:800}
.sheet{background:#fff;border-radius:10px;box-shadow:18px 22px 40px rgba(0,0,0,.25);overflow:hidden}
.sheet table{border-collapse:collapse;width:100%}
.sheet td,.sheet th{border:1px solid #E1E7E3;font-size:11px;padding:4px 6px;text-align:left}
.sheet th{background:var(--salvia);color:#fff}
"""

def page(name, folder, w, h, body, extra_css=""):
    p = os.path.join(HTML, name + ".html")
    open(p, "w", encoding="utf-8").write(f"<!doctype html><html lang='es'><head><meta charset='utf-8'><style>{CSS}{extra_css}</style></head><body style='width:{w}px;height:{h}px'>{body}</body></html>")
    JOBS.append({"type": "png", "html": p, "out": os.path.join(ROOT, folder, name + ".png"), "w": w, "h": h})

def book(w, h, bg, brand, title, sub, emoji, rot=-6, ts=None, extra=""):
    ts = ts or int(w * 0.16)
    return f"""<div class="book" style="width:{w}px;height:{h}px;background:{bg};padding:{int(w*.1)}px {int(w*.09)}px {int(w*.09)}px {int(w*.13)}px;transform:perspective(900px) rotateY({rot}deg)">
<div><div class="bk-brand" style="font-size:{max(8,int(w*.055))}px">{brand}</div>
<div class="bk-title disp" style="font-size:{ts}px;margin-top:{int(h*.06)}px">{title}</div>
<div class="bk-sub" style="font-size:{max(8,int(w*.065))}px;margin-top:{int(h*.03)}px;line-height:1.25">{sub}</div></div>
{extra}<div class="bk-emo" style="font-size:{int(w*.2)}px;line-height:1">{emoji}</div></div>"""

# ---------------------------------------------------------------- CAPAS 500x500
COVERS = [
 dict(file="capa-producto-principal", bg="#FBF6EE", bookbg="#2F5D50", brand="Mesa Ligera", btitle="Plan de<br>21 días", bsub="Comida antiinflamatoria fácil", emoji="🥑🍋",
      title="Mesa Ligera", tag="Plan de 21 días", line="Menús + listas de compras + 40 recetas", accent="#E8A33D", feats=["Menú día por día","Cocina 2 veces por semana","Ingredientes del súper"]),
 dict(file="capa-order-bump-1", bg="#EAF4F3", bookbg="#2B6A6E", brand="Mesa Ligera", btitle="Aguas y Tés<br>Ligeros", bsub="20 bebidas sin azúcar", emoji="🍹🫖",
      title="Aguas y Tés Ligeros", tag="Complemento", line="20 bebidas sin azúcar, frías y calientes", accent="#E8A33D", feats=["10 aguas frescas","10 tés e infusiones","Plan de 7 días"]),
 dict(file="capa-order-bump-2", bg="#FBEFE9", bookbg="#8A3F2A", brand="Mesa Ligera", btitle="Postres<br>Ligeros", bsub="15 postres sin azúcar refinada", emoji="🍫🍓",
      title="Postres Ligeros", tag="Complemento", line="15 postres sin azúcar refinada", accent="#E8A33D", feats=["Fríos y tibios","Con fruta y cacao","Listos en minutos"]),
 dict(file="capa-order-bump-3", bg="#EFF3E8", bookbg="#3E5A2F", brand="Mesa Ligera", btitle="Lonchera<br>Ligera", bsub="30 combinaciones para llevar", emoji="🍱🥗",
      title="Lonchera Ligera", tag="Complemento", line="30 combinaciones para llevar en 5 minutos", accent="#E8A33D", feats=["Fórmula de 4 pasos","Checklist nocturno","Planificador semanal"]),
 dict(file="capa-upsell", bg="#1E3F36", bookbg="#D9653B", brand="Mesa Ligera", btitle="Semanas<br>4 a 6", bsub="+ Edición Familiar", emoji="🍲🍽️",
      title="Semanas 4 a 6", tag="Edición Familiar", line="21 días más · 20 recetas nuevas · para toda la familia", accent="#E8A33D", dark=True, feats=["Platos latinos ligeros","Porciones para 2, 4 o 6","Plan 80/20"]),
]
for c in COVERS:
    dark = c.get("dark")
    tc = "#FBF6EE" if dark else "#1E3F36"
    sc = "#DCEBDF" if dark else "#41564C"
    bk = book(230, 300, c["bookbg"], c["brand"], c["btitle"], c["bsub"], c["emoji"], ts=36)
    body = f"""<div class="canvas" style="width:500px;height:500px;background:{c['bg']}">
<div class="blob" style="width:420px;height:420px;right:-150px;top:-120px;background:{c['accent']};opacity:.22"></div>
<div class="blob" style="width:220px;height:220px;left:-80px;bottom:-90px;background:{c['bookbg']};opacity:.12"></div>
<div style="position:absolute;left:34px;top:36px;width:200px">
 <span class="chip" style="background:{c['accent']};color:#1F2A24;font-size:13px;padding:6px 12px">{c['tag']}</span>
 <div class="disp" style="font-size:{40 if len(c['title'])<16 else 34}px;color:{tc};margin-top:16px">{c['title']}</div>
 <div style="font-size:15px;color:{sc};margin-top:12px;line-height:1.35">{c['line']}</div>
 <div style="margin-top:18px;font-size:12px;font-weight:700;color:{tc};opacity:.8">Acceso inmediato · PDF</div>
</div>
<div style="position:absolute;left:34px;bottom:34px;width:440px;display:flex;gap:8px">{''.join(f'<span style="flex:1;background:{"rgba(255,255,255,.1)" if dark else "#fff"};color:{tc};border-radius:10px;padding:9px 8px;font-size:11.5px;font-weight:700;text-align:center;box-shadow:0 4px 12px rgba(0,0,0,.06)">✓ {f}</span>' for f in c['feats'])}</div>
<div style="position:absolute;right:34px;top:60px">{bk}</div></div>"""
    page(c["file"], "12-images", 500, 500, body)

# Capa OB4: planilla
rows = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{x}</td></tr>" for a, b, x in [("Tomate","8","unid."),("Pollo","700","g"),("Avena","2","tazas"),("Lentejas","1½","tazas"),("Aguacate","3","unid."),("Limón","10","unid."),("Huevo","12","unid.")])
sheet = f"""<div class="sheet" style="width:250px;transform:perspective(900px) rotateY(-8deg)"><div style="background:#2F5D50;color:#fff;padding:10px 12px;font-weight:800;font-size:13px">🛒 Lista de compras <span style="color:#E8A33D">· automática</span></div>
<table><tr><th>Ingrediente</th><th>Cant.</th><th>Unidad</th></tr>{rows}</table>
<div style="display:flex;gap:6px;padding:8px 10px;background:#DCEBDF;font-size:10px;font-weight:700;color:#1E3F36"><span>Planificador</span>·<span>Presupuesto</span>·<span>Diario</span></div></div>"""
page("capa-order-bump-4", "12-images", 500, 500, f"""<div class="canvas" style="width:500px;height:500px;background:#FFF6E3">
<div class="blob" style="width:420px;height:420px;right:-150px;top:-120px;background:#2F5D50;opacity:.14"></div>
<div style="position:absolute;left:34px;top:36px;width:190px">
 <span class="chip" style="background:#E8A33D;color:#1F2A24;font-size:13px;padding:6px 12px">Excel + Google Sheets</span>
 <div class="disp" style="font-size:31px;color:#1E3F36;margin-top:16px">Planificador<br>Mesa<br>Ligera</div>
 <div style="font-size:15px;color:#41564C;margin-top:12px;line-height:1.35">Elige tu menú y la lista de compras se arma sola</div>
 <div style="margin-top:18px;font-size:12px;font-weight:700;color:#1E3F36;opacity:.8">Acceso inmediato · Editable</div></div>
<div style="position:absolute;right:26px;top:70px">{sheet}</div>
<div style="position:absolute;left:34px;bottom:34px;width:440px;display:flex;gap:8px">{''.join(f'<span style="flex:1;background:#fff;color:#1E3F36;border-radius:10px;padding:9px 8px;font-size:11.5px;font-weight:700;text-align:center;box-shadow:0 4px 12px rgba(0,0,0,.06)">✓ {f}</span>' for f in ["Menú desplegable","Lista automática","Presupuesto + diario"])}</div></div>""")

# ---------------------------------------------------------------- BANNER 960x288
bk = book(150, 196, "#2F5D50", "Mesa Ligera", "Plan de<br>21 días", "Comida antiinflamatoria fácil", "🥑🍋", ts=24, rot=-8)
page("banner-checkout-960x288", "12-images", 960, 288, f"""<div class="canvas" style="width:960px;height:288px;background:#FBF6EE">
<div class="blob" style="width:380px;height:380px;left:-90px;top:-60px;background:#DCEBDF"></div>
<div class="blob" style="width:260px;height:260px;right:-70px;bottom:-140px;background:#E8A33D;opacity:.25"></div>
<div style="position:absolute;left:70px;top:44px">{bk}</div>
<div style="position:absolute;left:300px;top:44px;width:620px">
 <div style="font-size:14px;font-weight:800;letter-spacing:.16em;color:#D9653B;text-transform:uppercase">Estás a un paso</div>
 <div class="disp" style="font-size:52px;color:#1E3F36;margin-top:6px">Mesa Ligera</div>
 <div style="font-size:21px;color:#41564C;margin-top:8px">21 días de menús listos para comer ligero y sin pensar</div>
 <div style="display:flex;gap:10px;margin-top:22px;align-items:center">
  <span class="chip" style="background:#2F5D50;color:#fff;font-size:15px;padding:8px 16px">⚡ Acceso inmediato</span>
  <span class="chip" style="background:#DCEBDF;color:#1E3F36;font-size:15px;padding:8px 16px">✓ Pago único</span>
  <span class="chip" style="background:#E8A33D;color:#1F2A24;font-size:18px;padding:7px 18px">US$10</span>
 </div></div></div>""")

# ---------------------------------------------------------------- CREATIVOS
def creativo1(w, h):
    s = h / 1350
    notes = [("😩", "¿Otra vez pan con café para cenar?"), ("🤷", "¿Qué hago de comer hoy?"), ("🍕", "Mejor pido algo…")]
    big = h > 1200
    cards = "".join(f"""<div style="background:#fff;border-radius:22px;padding:{30 if big else 22}px 26px;margin-bottom:{30 if big else 18}px;display:flex;gap:18px;align-items:center;box-shadow:0 10px 30px rgba(0,0,0,.08);transform:rotate({r}deg)">
<span style="font-size:{60 if big else 46}px">{e}</span><span style="font-size:{38 if big else 32}px;font-weight:700;color:#1F2A24">{t}</span></div>""" for (e, t), r in zip(notes, (-2, 1.5, -1)))
    bk = book(280 if big else 250, 370 if big else 330, "#2F5D50", "Mesa Ligera", "Plan de<br>21 días", "Comida antiinflamatoria fácil", "🥑🍋", ts=44 if big else 40, rot=-10)
    return f"""<div class="canvas" style="width:{w}px;height:{h}px;background:#F4EFE6">
<div class="blob" style="width:700px;height:700px;right:-300px;top:-260px;background:#E8A33D;opacity:.18"></div>
<div style="position:absolute;left:70px;top:{int(80*s)}px;right:70px">
 <div style="font-size:26px;font-weight:800;letter-spacing:.14em;color:#D9653B;text-transform:uppercase">Son las 8 p. m.</div>
 <div class="disp" style="font-size:{int(84*min(1,s*1.05))}px;color:#1E3F36;margin-top:14px">Y otra vez no sabes qué cenar.</div>
</div>
<div style="position:absolute;left:70px;top:{440 if big else 380}px;width:{640 if big else 620}px">{cards}</div>
<div style="position:absolute;right:70px;top:{int(500*s)}px">{bk}</div>
<div style="position:absolute;left:0;right:0;bottom:0;height:{int(300*s)}px;background:#2F5D50;padding:{int(46*s)}px 70px">
 <div class="disp" style="font-size:{int(54*min(1,s*1.1))}px;color:#fff">Deja de improvisar: 21 días de menús ya resueltos.</div>
 <div style="display:flex;gap:14px;margin-top:{int(24*s)}px;align-items:center">
  <span class="chip" style="background:#E8A33D;color:#1F2A24;font-size:30px;padding:12px 26px">Solo US$10</span>
  <span style="color:#DCEBDF;font-size:26px;font-weight:600">Menús · listas de compras · 40 recetas</span></div></div></div>"""

def creativo2(w, h):
    s = h / 1350
    dias = [("Lun", "🍗🍚"), ("Mar", "🌮🥬"), ("Mié", "🥣🥕"), ("Jue", "🐟🍅"), ("Vie", "🥗🫘"), ("Sáb", "🍠🥑")]
    big = h > 1200
    cont = "".join(f"""<div style="background:#fff;border-radius:22px;padding:{36 if big else 18}px 18px;text-align:center;box-shadow:0 10px 26px rgba(0,0,0,.12);border:3px solid #DCEBDF">
<div style="font-size:{76 if big else 58}px;line-height:1.1">{e}</div><div style="font-size:{30 if big else 24}px;font-weight:800;color:#2F5D50;margin-top:6px">{d}</div></div>""" for d, e in dias)
    return f"""<div class="canvas" style="width:{w}px;height:{h}px;background:#2F5D50">
<div class="blob" style="width:760px;height:760px;left:-260px;bottom:-360px;background:#DCEBDF;opacity:.12"></div>
<div class="blob" style="width:520px;height:520px;right:-200px;top:-200px;background:#E8A33D;opacity:.25"></div>
<div style="position:absolute;left:70px;right:70px;top:{int(84*s)}px">
 <div style="font-size:26px;font-weight:800;letter-spacing:.14em;color:#E8A33D;text-transform:uppercase">Imagina abrir la nevera y…</div>
 <div class="disp" style="font-size:{int(88*min(1,s*1.05))}px;color:#FBF6EE;margin-top:14px">…que tu semana ya esté lista.</div>
 <div style="font-size:32px;color:#DCEBDF;margin-top:{int(22*s)}px">Cocina 2 veces. Come ligero 7 días.</div></div>
<div style="position:absolute;left:70px;right:70px;top:{int(500*s)}px;display:grid;grid-template-columns:repeat(3,1fr);gap:{int(22*s)}px;background:rgba(255,255,255,.08);padding:{int(28*s)}px;border-radius:30px">{cont}</div>
<div style="position:absolute;left:70px;right:70px;bottom:{int(66*s)}px;display:flex;justify-content:space-between;align-items:center">
 <div><div class="disp" style="font-size:52px;color:#fff">Mesa Ligera</div><div style="font-size:24px;color:#DCEBDF;margin-top:6px">Plan de 21 días de comida antiinflamatoria fácil</div></div>
 <span class="chip" style="background:#E8A33D;color:#1F2A24;font-size:34px;padding:16px 30px">US$10</span></div></div>"""

def creativo3(w, h):
    s = h / 1350
    items = [("Plan de 21 días: menús, listas de compras y 40 recetas", "US$37"), ("Bono 1 · Guía del Súper Ligero", "US$9"),
             ("Bono 2 · Domingo de Preparación", "US$9"), ("Bono 3 · Diario de 21 días imprimible", "US$7")]
    big = h > 1200
    li = "".join(f"""<div style="display:flex;justify-content:space-between;align-items:center;padding:{30 if big else 16}px 0;border-bottom:2px dashed #DCEBDF">
<span style="font-size:{int(31*min(1,s*1.1))}px;font-weight:700;color:#1F2A24;max-width:690px"><span style="color:#2F5D50">✓</span> {t}</span>
<span style="font-size:28px;color:#8A968F;text-decoration:line-through;font-weight:700">{v}</span></div>""" for t, v in items)
    bk = book(190, 250, "#2F5D50", "Mesa Ligera", "Plan de<br>21 días", "Comida antiinflamatoria", "🥑", ts=30, rot=-10)
    return f"""<div class="canvas" style="width:{w}px;height:{h}px;background:#FBF6EE">
<div class="blob" style="width:600px;height:600px;right:-240px;top:-240px;background:#E8A33D;opacity:.22"></div>
<div style="position:absolute;left:70px;top:{int(80*s)}px;width:640px">
 <div style="font-size:26px;font-weight:800;letter-spacing:.14em;color:#D9653B;text-transform:uppercase">Todo esto por</div>
 <div class="disp" style="font-size:{int(150*min(1,s*1.08))}px;color:#1E3F36;margin-top:4px">US$10</div>
 <div style="font-size:30px;color:#41564C;margin-top:6px">Pago único · Acceso inmediato</div></div>
<div style="position:absolute;right:80px;top:{int(70*s)}px">{bk}</div>
<div style="position:absolute;left:70px;right:70px;top:{int(450*s)}px;background:#fff;border-radius:28px;padding:{int(20*s)}px 40px {int(30*s)}px;box-shadow:0 16px 40px rgba(0,0,0,.08)">{li}
 <div style="display:flex;justify-content:space-between;align-items:center;margin-top:{int(22*s)}px">
  <span style="font-size:30px;font-weight:800;color:#1F2A24">Valor total</span><span style="font-size:34px;font-weight:800;color:#8A968F;text-decoration:line-through">US$62</span></div>
 <div style="display:flex;justify-content:space-between;align-items:center;margin-top:{int(12*s)}px;background:#2F5D50;border-radius:18px;padding:{int(18*s)}px 26px">
  <span style="font-size:34px;font-weight:800;color:#fff">Hoy</span><span class="disp" style="font-size:54px;color:#E8A33D">US$10</span></div></div>
<div style="position:absolute;left:70px;right:70px;bottom:{int(56*s)}px;font-size:26px;color:#41564C;text-align:center">Mesa Ligera · Garantía de 7 días · Acceso inmediato</div></div>"""

for fn, name in ((creativo1, "creativo-1-dolor"), (creativo2, "creativo-2-deseo"), (creativo3, "creativo-3-oferta")):
    page(name + "-1080x1350", "11-creatives", 1080, 1350, fn(1080, 1350))
    page(name + "-1080x1080", "11-creatives", 1080, 1080, fn(1080, 1080))

json.dump(JOBS, open(os.path.join(os.path.dirname(__file__), "jobs_img.json"), "w"), indent=1)
print(len(JOBS), "imgs")
