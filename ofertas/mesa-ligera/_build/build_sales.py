# -*- coding: utf-8 -*-
"""Convierte pagina-de-ventas.md en una landing HTML estática lista para publicar."""
import os, shutil, markdown
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
D = os.path.join(ROOT, "09-sales-page")
md = open(os.path.join(D, "pagina-de-ventas.md"), encoding="utf-8").read().replace("../12-images/", "img/")
html = markdown.markdown(md, extensions=["tables"])
html = html.replace('<a href="#checkout">', '<a class="cta" href="#checkout">')
os.makedirs(os.path.join(D, "img"), exist_ok=True)
for f in ("capa-producto-principal.png",):
    shutil.copy(os.path.join(ROOT, "12-images", f), os.path.join(D, "img", f))
CSS = """
:root{--salvia:#2F5D50;--osc:#1E3F36;--claro:#DCEBDF;--curcuma:#E8A33D;--terra:#D9653B;--crema:#FBF6EE;--tinta:#1F2A24;--gris:#5d6b64}
*{box-sizing:border-box}body{margin:0;background:var(--crema);color:var(--tinta);font:17px/1.65 Inter,system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif}
main{max-width:760px;margin:0 auto;padding:32px 16px 80px}
h1{font-family:'Inter Display',Inter,system-ui,sans-serif;font-size:clamp(30px,5.4vw,46px);line-height:1.08;letter-spacing:-.02em;color:var(--osc);margin:.2em 0 .4em}
h2{font-size:clamp(24px,3.8vw,32px);line-height:1.15;color:var(--osc);margin:2.2em 0 .6em;letter-spacing:-.01em}
.pre{display:inline-block;background:var(--claro);color:var(--osc);font-weight:700;font-size:14px;padding:6px 12px;border-radius:999px;margin:0}
.sub{font-size:19px;color:#34463d}
a.cta{display:block;text-align:center;background:var(--terra);color:#fff;font-weight:800;text-decoration:none;font-size:19px;padding:18px 20px;border-radius:14px;box-shadow:0 8px 22px rgba(217,101,59,.35);margin:20px 0 8px}
a.cta:hover{filter:brightness(1.05)}
.trust{text-align:center;color:var(--gris);font-size:14px}
img{max-width:100%;display:block;margin:24px auto;border-radius:18px}
ul{padding-left:1.2em}li{margin:.35em 0}
table{width:100%;border-collapse:collapse;background:#fff;border-radius:14px;overflow:hidden;margin:16px 0}
th,td{padding:12px 14px;border-bottom:1px solid #e6ece8;text-align:left}th{background:var(--salvia);color:#fff}
td:last-child,th:last-child{text-align:right;white-space:nowrap}
tr:last-child td{background:var(--claro);font-size:20px}
del{color:#8a968f}
.price{text-align:center;font-weight:700;color:var(--osc)}
hr{border:0;border-top:1px solid #e3e1da;margin:32px 0}
p strong,li strong{color:var(--osc)}
.legal{font-size:12px;color:var(--gris);margin-top:48px;text-align:center}
"""
page = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Mesa Ligera — Plan de 21 días</title><meta name="description" content="21 días de menús antiinflamatorios fáciles, económicos y con ingredientes latinos. Pago único de US$10.">
<style>{CSS}</style></head><body><main>{html}</main></body></html>"""
open(os.path.join(D, "index.html"), "w", encoding="utf-8").write(page)
print("ok")
