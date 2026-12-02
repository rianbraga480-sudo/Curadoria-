# -*- coding: utf-8 -*-
"""OB4: Planificador Mesa Ligera (Excel / Google Sheets) con lista de compras automática."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from recetas_principal import RECETAS, MENU

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "07-order-bump-4", "OB4-Planificador-Mesa-Ligera.xlsx")

SALVIA, CLARO, CREMA, CURCUMA, TERRA = "2F5D50", "DCEBDF", "FBF6EE", "E8A33D", "D9653B"
H = Font(name="Arial", bold=True, color="FFFFFF", size=10)
B = Font(name="Arial", size=10)
BB = Font(name="Arial", size=10, bold=True)
T = Font(name="Arial", size=18, bold=True, color=SALVIA)
INPUT = Font(name="Arial", size=10, color="0000FF")
FILL_H = PatternFill("solid", fgColor=SALVIA)
FILL_C = PatternFill("solid", fgColor=CLARO)
FILL_IN = PatternFill("solid", fgColor="FFF6DD")
thin = Side(style="thin", color="D5DDD8")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)

def header(ws, row, cols):
    for i, c in enumerate(cols, 1):
        x = ws.cell(row=row, column=i, value=c); x.font = H; x.fill = FILL_H
        x.alignment = Alignment(vertical="center", wrap_text=True)

wb = Workbook()
# ---------- Instrucciones ----------
ws = wb.active; ws.title = "Empieza aquí"
ws["A1"] = "Planificador Mesa Ligera"; ws["A1"].font = T
lines = [
 "Cómo usarlo en 3 pasos:",
 "1) En la hoja 'Planificador' escribe cuántas personas comen (celda C3, en azul) y elige una receta en cada casilla con el menú desplegable.",
 "2) Ve a la hoja 'Lista de compras': las cantidades se calculan solas según tu menú. Solo aparecen resaltados los ingredientes que necesitas.",
 "3) (Opcional) Anota el precio estimado de cada ingrediente para conocer el costo de tu semana y regístralo en 'Presupuesto'.",
 "",
 "Hojas incluidas:",
 "• Planificador — menú de 7 días (desayuno, almuerzo, cena y snack). Viene precargado con la Semana 1 del plan.",
 "• Lista de compras — se genera automáticamente y está organizada por sección del súper.",
 "• Presupuesto — compara lo que planeaste gastar con lo que gastaste, semana a semana.",
 "• Diario 21 días — marca tus hábitos diarios y ve tu porcentaje de cumplimiento.",
 "• Recetas — base de datos con las 40 recetas de Mesa Ligera y sus ingredientes por porción.",
 "",
 "Notas:",
 "• Las celdas con fondo amarillo y texto azul son para que tú escribas. No borres las fórmulas (texto negro).",
 "• Funciona en Microsoft Excel y en Google Sheets (Archivo > Importar o abrir directamente desde Google Drive).",
 "• Las recetas 'base' rinden varias porciones: la lista calcula proporcionalmente; redondea al comprar.",
 "• Para tener varias semanas, duplica la hoja 'Planificador' o guarda una copia del archivo por semana.",
]
for i, l in enumerate(lines, 3):
    ws.cell(row=i, column=1, value=l).font = BB if l.endswith(":") else B
ws.column_dimensions["A"].width = 120

# ---------- Lista de recetas (para desplegable) ----------
wl = wb.create_sheet("Lista recetas")
header(wl, 1, ["Receta", "Código", "Categoría"])
nombres = [r["nombre"] for r in RECETAS] + ["Comida libre consciente", "Ensalada verde", "Sobras"]
for i, r in enumerate(RECETAS, 2):
    wl.cell(row=i, column=1, value=r["nombre"]); wl.cell(row=i, column=2, value=r["id"]); wl.cell(row=i, column=3, value=r["cat"])
for j, extra in enumerate(["Comida libre consciente", "Ensalada verde", "Sobras"], len(RECETAS) + 2):
    wl.cell(row=j, column=1, value=extra); wl.cell(row=j, column=3, value="Otro")
LAST_L = len(nombres) + 1
wl.column_dimensions["A"].width = 52; wl.column_dimensions["C"].width = 18

# ---------- Planificador ----------
wp = wb.create_sheet("Planificador", 1)
wp["A1"] = "Mi menú de la semana"; wp["A1"].font = T
wp["A3"] = "Personas que comen:"; wp["A3"].font = BB
wp["C3"] = 1; wp["C3"].font = INPUT; wp["C3"].fill = FILL_IN; wp["C3"].border = BOX
wp["E3"] = "Semana del:"; wp["E3"].font = BB; wp["F3"].fill = FILL_IN; wp["F3"].font = INPUT
header(wp, 5, ["Día", "", "Desayuno", "Almuerzo", "Cena", "Snack / bebida"])
dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
by_id = {r["id"]: r["nombre"] for r in RECETAS}
import re
def first(txt):
    m = re.search(r"\b(S-B\d|[DASB]\d+)\b", txt)
    return by_id[m.group(1)] if m else "Comida libre consciente"
dv = DataValidation(type="list", formula1=f"='Lista recetas'!$A$2:$A${LAST_L}", allow_blank=True)
wp.add_data_validation(dv)
for i, d in enumerate(dias):
    r = 6 + i
    wp.cell(row=r, column=1, value=d).font = BB
    for j, txt in enumerate(MENU[1][i]):
        c = wp.cell(row=r, column=3 + j, value=first(txt)); c.font = INPUT; c.fill = FILL_IN; c.border = BOX
        c.alignment = Alignment(wrap_text=True, vertical="top"); dv.add(c)
    wp.row_dimensions[r].height = 32
# fila extra para segundas recetas (acompañamientos)
wp.cell(row=14, column=1, value="Acompañamientos extra de la semana (opcional, uno por casilla):").font = BB
for r in (15, 16):
    for col in range(3, 7):
        c = wp.cell(row=r, column=col); c.fill = FILL_IN; c.font = INPUT; c.border = BOX; dv.add(c)
wp["C15"] = by_id["A2"]; wp["D15"] = by_id["A2"]; wp["E15"] = by_id["A1"]
wp["A18"] = "Consejo: el plan usa recetas base (pollo, arroz, legumbres). Si un día comes 'A1 + A2', pon A1 en el día y A2 en 'Acompañamientos extra'."
wp["A18"].font = Font(name="Arial", size=9, italic=True, color="6B7A72")
for col, w in zip("ABCDEF", (12, 2, 34, 34, 34, 30)): wp.column_dimensions[col].width = w
PLAN = "Planificador!$C$6:$F$16"

# ---------- Recetas (base de datos larga) ----------
wr = wb.create_sheet("Recetas")
header(wr, 1, ["Código", "Receta", "Categoría", "Porciones que rinde", "Ingrediente", "Cantidad (receta)", "Unidad", "Sección del súper", "Veces en el menú", "Cantidad necesaria"])
row = 2
ingr_keys = []
for r in RECETAS:
    for c, u, n, cat, nota in r["ing"]:
        if n in ("Agua",): continue
        u = {"tazas": "taza"}.get(u, u)
        wr.cell(row=row, column=1, value=r["id"]); wr.cell(row=row, column=2, value=r["nombre"]); wr.cell(row=row, column=3, value=r["cat"])
        wr.cell(row=row, column=4, value=r["porciones"]); wr.cell(row=row, column=5, value=n); wr.cell(row=row, column=6, value=c)
        wr.cell(row=row, column=7, value=u); wr.cell(row=row, column=8, value=cat)
        wr.cell(row=row, column=9, value=f"=COUNTIF({PLAN},B{row})")
        wr.cell(row=row, column=10, value=f"=IF(I{row}=0,0,F{row}/D{row}*I{row}*Planificador!$C$3)")
        wr.cell(row=row, column=10).number_format = "0.0"
        if (n, u, cat) not in ingr_keys: ingr_keys.append((n, u, cat))
        row += 1
LAST_R = row - 1
for col, w in zip("ABCDEFGHIJ", (8, 44, 18, 10, 36, 10, 9, 20, 10, 12)): wr.column_dimensions[col].width = w
wr.freeze_panes = "A2"; wr.auto_filter.ref = f"A1:J{LAST_R}"

# ---------- Lista de compras ----------
wc = wb.create_sheet("Lista de compras", 2)
wc["A1"] = "Lista de compras automática"; wc["A1"].font = T
wc["A2"] = "Se calcula con tu menú y el número de personas. Las filas resaltadas son las que necesitas comprar."; wc["A2"].font = Font(name="Arial", size=9, italic=True, color="6B7A72")
header(wc, 4, ["✓", "Sección del súper", "Ingrediente", "Cantidad", "Unidad", "Precio estimado (tu moneda)"])
order = ["Verduras", "Frutas", "Proteínas", "Lácteos y huevos", "Granos y legumbres", "Despensa", "Especias y hierbas"]
ingr_keys.sort(key=lambda k: (order.index(k[2]), k[0]))
r0 = 5
for i, (n, u, cat) in enumerate(ingr_keys):
    r = r0 + i
    wc.cell(row=r, column=1).fill = FILL_IN
    wc.cell(row=r, column=2, value=cat); wc.cell(row=r, column=3, value=n)
    c = wc.cell(row=r, column=4, value=f'=ROUND(SUMIFS(Recetas!$J$2:$J${LAST_R},Recetas!$E$2:$E${LAST_R},C{r},Recetas!$G$2:$G${LAST_R},E{r}),1)')
    c.number_format = "0.0"
    wc.cell(row=r, column=5, value=u)
    p = wc.cell(row=r, column=6); p.fill = FILL_IN; p.font = INPUT; p.number_format = "#,##0.00"
LAST_C = r0 + len(ingr_keys) - 1
wc.conditional_formatting.add(f"A{r0}:F{LAST_C}", FormulaRule(formula=[f"$D{r0}>0"], fill=PatternFill("solid", fgColor=CLARO), font=Font(bold=True)))
wc.conditional_formatting.add(f"A{r0}:F{LAST_C}", FormulaRule(formula=[f"$D{r0}=0"], font=Font(color="B5BDB8")))
tr = LAST_C + 2
wc.cell(row=tr, column=5, value="Total estimado:").font = BB
t = wc.cell(row=tr, column=6, value=f"=SUMIFS(F{r0}:F{LAST_C},D{r0}:D{LAST_C},\">0\")"); t.font = BB; t.number_format = "#,##0.00"
wc.cell(row=tr + 1, column=3, value="Ingredientes a comprar:").font = BB
wc.cell(row=tr + 1, column=4, value=f'=COUNTIF(D{r0}:D{LAST_C},">0")').font = BB
for col, w in zip("ABCDEF", (5, 20, 40, 11, 9, 24)): wc.column_dimensions[col].width = w
wc.freeze_panes = "A5"; wc.auto_filter.ref = f"A4:F{LAST_C}"

# ---------- Presupuesto ----------
wb_ = wb.create_sheet("Presupuesto", 3)
wb_["A1"] = "Presupuesto de comida"; wb_["A1"].font = T
header(wb_, 3, ["Semana", "Presupuesto", "Gasto real", "Diferencia", "Comidas fuera de casa", "Notas"])
for i in range(1, 7):
    r = 3 + i
    wb_.cell(row=r, column=1, value=f"Semana {i}").font = BB
    for col in (2, 3, 5):
        c = wb_.cell(row=r, column=col); c.fill = FILL_IN; c.font = INPUT; c.number_format = "#,##0.00"
    d = wb_.cell(row=r, column=4, value=f'=IF(AND(B{r}="",C{r}=""),"",B{r}-C{r})'); d.number_format = "#,##0.00"
wb_["A11"] = "Total"; wb_["A11"].font = BB
for col in "BCDE":
    c = wb_[f"{col}11"]; c.value = f"=SUM({col}4:{col}9)"; c.font = BB; c.number_format = "#,##0.00"
wb_["A13"] = "Promedio semanal (gasto real):"; wb_["A13"].font = BB
wb_["C13"] = '=IFERROR(AVERAGE(C4:C9),0)'; wb_["C13"].number_format = "#,##0.00"
wb_.conditional_formatting.add("D4:D9", CellIsRule(operator="lessThan", formula=["0"], font=Font(color="C0392B", bold=True)))
for col, w in zip("ABCDEF", (14, 16, 16, 16, 22, 40)): wb_.column_dimensions[col].width = w

# ---------- Diario 21 días ----------
wd = wb.create_sheet("Diario 21 días", 4)
wd["A1"] = "Diario de 21 días"; wd["A1"].font = T
wd["A2"] = "Escribe una x en cada hábito cumplido. Energía y ligereza: del 1 (baja) al 5 (excelente)."; wd["A2"].font = Font(name="Arial", size=9, italic=True, color="6B7A72")
cols = ["Día", "Agua 6–8 vasos", "Verdura en 2 comidas", "Sin bebidas azucaradas", "20 min de movimiento", "7 h de sueño", "Energía (1–5)", "Ligereza (1–5)", "Notas"]
header(wd, 4, cols)
for d in range(1, 22):
    r = 4 + d
    wd.cell(row=r, column=1, value=f"Día {d}").font = BB
    for col in range(2, 9):
        c = wd.cell(row=r, column=col); c.fill = FILL_IN; c.font = INPUT; c.alignment = Alignment(horizontal="center")
    wd.cell(row=r, column=9).fill = FILL_IN
dvx = DataValidation(type="list", formula1='"x"', allow_blank=True); wd.add_data_validation(dvx); dvx.add("B5:F25")
dvn = DataValidation(type="whole", operator="between", formula1="1", formula2="5", allow_blank=True); wd.add_data_validation(dvn); dvn.add("G5:H25")
wd["A27"] = "Cumplimiento"; wd["A27"].font = BB
for col in "BCDEF":
    c = wd[f"{col}27"]; c.value = f'=COUNTIF({col}5:{col}25,"x")/21'; c.number_format = "0%"; c.font = BB
for col in "GH":
    c = wd[f"{col}27"]; c.value = f'=IFERROR(AVERAGE({col}5:{col}25),"")'; c.number_format = "0.0"; c.font = BB
wd["A28"] = "Total general"; wd["A28"].font = BB
wd["B28"] = '=COUNTIF(B5:F25,"x")/105'; wd["B28"].number_format = "0%"; wd["B28"].font = Font(bold=True, color=TERRA, size=12)
for col, w in zip("ABCDEFGHI", (10, 14, 16, 18, 18, 12, 12, 12, 36)): wd.column_dimensions[col].width = w

for s in wb.worksheets:
    s.sheet_view.showGridLines = False
wb.save(OUT)
print("ok", OUT, LAST_R, len(ingr_keys))
