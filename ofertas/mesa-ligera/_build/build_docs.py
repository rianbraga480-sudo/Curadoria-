# -*- coding: utf-8 -*-
"""Genera el HTML de todos los PDFs de Mesa Ligera y un jobs.json para render.mjs."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from estilo import cover, doc
from recetas_principal import RECETAS, MENU, PREP, COMPRAS
from extras import OB1_BEBIDAS, OB2_POSTRES, OB3_FORMULA, OB3_COMBOS, UP_RECETAS, UP_MENU, UP_COMPRAS

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
HTML_DIR = os.path.join(os.path.dirname(__file__), "html")
os.makedirs(HTML_DIR, exist_ok=True)
JOBS = []

FR = {0.25: "¼", 0.33: "⅓", 0.5: "½", 0.75: "¾", 1.5: "1½", 2.5: "2½", 3.5: "3½"}
def q(x):
    if x in FR: return FR[x]
    return str(int(x)) if float(x).is_integer() else str(x)

BY_ID = {r["id"]: r for r in RECETAS}
UP_BY_ID = {r[0]: r for r in UP_RECETAS}

def menu_cell(txt, ref=BY_ID, up=False):
    def rep(m):
        i = m.group(0)
        if up and i in UP_BY_ID: return f"<b>{UP_BY_ID[i][2]}</b>"
        if i in ref: return f"<b>{ref[i]['nombre'].split(' (')[0]}</b>"
        return i
    return re.sub(r"\b(S-B\d|U\d+|[DASB]\d+)\b", rep, txt)

def emit(name, folder, html):
    p = os.path.join(HTML_DIR, name + ".html")
    open(p, "w", encoding="utf-8").write(html)
    JOBS.append({"type": "pdf", "html": p, "out": os.path.join(ROOT, folder, name + ".pdf")})

def receta_html(r):
    def unidad(c, u):
        if u == "unidad": return ""
        if c > 1 and u in ("diente", "hoja", "rama", "filete", "lata", "trozo", "pizca", "litro"): return u + "s"
        return u
    ing = "".join(f"<li><b>{n}</b>: {q(c)} {unidad(c,u)}{' <span class=nota>('+nota+')</span>' if nota else ''}</li>"
                  for c, u, n, _, nota in r["ing"])
    pasos = "".join(f"<li>{p}</li>" for p in r["pasos"])
    return f"""<div class="receta"><h3><span><span class="id">{r['id']}</span>{r['nombre']}</span></h3>
<div class="meta">⏱ {r['min']} min · 🍽 {r['porciones']} porciones</div>
<div class="cols"><div><b>Ingredientes</b><ul>{ing}</ul></div><div><b>Preparación</b><ol>{pasos}</ol></div></div>
<div class="tip">💡 {r['tip']}</div></div>"""

def receta_simple(nombre, mins, rinde, ing, pasos, tip, rid=None):
    idh = f'<span class="id">{rid}</span>' if rid else ""
    return f"""<div class="receta"><h3><span>{idh}{nombre}</span></h3><div class="meta">⏱ {mins} min · 🍽 Rinde: {rinde}</div>
<div class="cols"><div><b>Ingredientes</b><ul>{''.join(f'<li>{i}</li>' for i in ing)}</ul></div>
<div><b>Preparación</b><ol>{''.join(f'<li>{p}</li>' for p in pasos)}</ol></div></div><div class="tip">💡 {tip}</div></div>"""

AVISO = """<div class="box borde nota avoid"><b>Aviso importante.</b> Este material es educativo y está pensado para ayudarte a organizar una alimentación casera, sencilla y basada en alimentos naturales. No es un tratamiento médico ni sustituye la orientación de un profesional de la salud. Si tienes una condición médica, estás embarazada, tomas medicamentos o tienes alergias o intolerancias alimentarias, consulta a tu médico o nutricionista antes de cambiar tu alimentación. Los resultados varían de persona a persona.</div>"""

# ======================================================================
# 01 PRODUCTO PRINCIPAL
# ======================================================================
def producto_principal():
    b = [cover("Mesa Ligera", "Plan de 21 días de comida antiinflamatoria fácil, económica y con ingredientes que encuentras en cualquier mercado latino.",
               "Menús · Listas de compras · 40 recetas", "🥑🍋<br>🥕🌿")]
    b.append("""<section class="break"><div class="kicker">Contenido</div><h1>Lo que hay en esta guía</h1>
<table><tr><th>Sección</th><th>Para qué sirve</th></tr>
<tr><td>1. Bienvenida</td><td>Qué vas a lograr en 21 días y qué no prometemos.</td></tr>
<tr><td>2. El Método del Plato Ligero</td><td>La regla simple para armar cualquier comida sin contar calorías.</td></tr>
<tr><td>3. Tu despensa ligera</td><td>Qué priorizar, qué moderar y qué tener siempre a mano.</td></tr>
<tr><td>4. Cocina 2 veces, come 7 días</td><td>Cómo funciona la preparación del domingo y del miércoles.</td></tr>
<tr><td>5. Semana 1, 2 y 3</td><td>Menú día por día, lista de compras y lista de preparación.</td></tr>
<tr><td>6. Las 40 recetas</td><td>Desayunos, almuerzos y cenas, snacks, bebidas, bases y salsas.</td></tr>
<tr><td>7. Plan B</td><td>Qué hacer si fallas un día, comes fuera o no tienes un ingrediente.</td></tr>
<tr><td>8. Día 22 en adelante</td><td>Cómo seguir sin volver a empezar de cero.</td></tr></table>
<div class="box verde"><b>¿Tienes prisa?</b> Lee primero el documento <b>“Empieza Aquí”</b> (5 minutos) y luego ve directo a la <b>Semana 1</b>.</div>
<h2 style="margin-top:14pt">1. Bienvenida</h2>
<p>Si estás leyendo esto, probablemente ya sabes que <i>quieres</i> comer mejor. El problema casi nunca es la falta de información. El problema es que son las 7 de la noche, estás cansada o cansado, abres la nevera y no hay nada listo. Ahí es donde gana el pan, la comida rápida o lo primero que aparezca.</p>
<p><b>Mesa Ligera no es otra colección gigante de recetas.</b> Es un plan: te dice qué comer cada día durante 21 días, qué comprar cada semana y qué cocinar el domingo para que el resto de la semana sea fácil. Con 40 recetas bien combinadas comes variado sin pensar.</p>
<div class="grid2"><div class="box"><b>Lo que sí puedes esperar</b><ul><li>Saber qué vas a comer mañana (y pasado).</li><li>Comidas caseras con más verduras, fibra y proteína.</li><li>Menos ultraprocesados, azúcar y frituras sin sentir que estás a dieta.</li><li>Gastar menos al comprar con lista.</li><li>Cocinar 2 veces por semana en lugar de todos los días.</li></ul></div>
<div class="box"><b>Lo que no prometemos</b><ul><li>Bajar un número exacto de kilos.</li><li>Curar enfermedades.</li><li>Resultados idénticos para todas las personas.</li><li>Que nunca vuelvas a comer un antojo (y está bien).</li></ul></div></div>
<p>Una alimentación con muchos vegetales, legumbres, granos enteros, frutas, pescado y grasas como el aceite de oliva y el aguacate —y con menos azúcar, harinas refinadas y ultraprocesados— es la base de lo que se conoce como patrón de alimentación “antiinflamatorio”. Mesa Ligera lo traduce a la cocina latina de todos los días.</p>
""" + AVISO + "</section>")

    b.append("""<section style="margin-top:14pt"><div class="kicker">Paso 2</div><h1>El Método del Plato Ligero</h1>
<p>Una sola regla para armar el almuerzo y la cena, en casa o fuera. Sin pesar, sin contar calorías:</p>
<div class="grid2"><div class="box verde avoid"><h3>½ plato: verduras de colores</h3><p>Crudas, asadas, en sopa o salteadas. Mientras más colores, mejor: verde, rojo, naranja, morado.</p></div>
<div class="box avoid"><h3>¼ plato: proteína</h3><p>Pollo, pescado, huevo, atún, sardinas, frijoles, lentejas o garbanzos.</p></div>
<div class="box avoid"><h3>¼ plato: carbohidrato entero</h3><p>Arroz integral, quinoa, tortilla de maíz, camote, papa con piel, avena.</p></div>
<div class="box verde avoid"><h3>+1 grasa buena y +1 toque dorado</h3><p>Aguacate, aceite de oliva o nueces. Y un toque de especia: cúrcuma, jengibre, ajo, canela, orégano o comino.</p></div></div>
<h3>Las 5 reglas de la Mesa Ligera</h3>
<ol><li><b>Agua primero.</b> 6 a 8 vasos al día. El agua de pepino o jamaica sin azúcar cuenta.</li>
<li><b>Verdura en 2 comidas.</b> Mínimo en el almuerzo y en la cena.</li>
<li><b>Bebidas sin azúcar.</b> Cambia refrescos y jugos de caja por aguas frescas caseras.</li>
<li><b>Cocina 2 veces, come 7 días.</b> Domingo (grande) y miércoles (rápido, 30 min).</li>
<li><b>80/20, no 100/0.</b> Una comida libre consciente por semana ya está incluida en el plan.</li></ol>
<h2 style="margin-top:12pt">3. Tu despensa ligera</h2>
<table><tr><th style="width:34%">Prioriza</th><th style="width:33%">Modera</th><th>Reduce al mínimo</th></tr>
<tr><td>Verduras de todos los colores, hojas verdes, tomate, cebolla, ajo</td><td>Pan blanco, arroz blanco, pasta refinada</td><td>Refrescos y jugos de caja</td></tr>
<tr><td>Frijoles, lentejas, garbanzos</td><td>Carnes rojas (1–2 veces por semana)</td><td>Embutidos y carnes procesadas</td></tr>
<tr><td>Pescado, sardinas, atún en agua, pollo, huevo</td><td>Queso amarillo y crema</td><td>Frituras y comida rápida</td></tr>
<tr><td>Avena, arroz integral, quinoa, tortilla de maíz, camote</td><td>Miel y panela (poquito)</td><td>Pan dulce, galletas y pasteles industriales</td></tr>
<tr><td>Aguacate, aceite de oliva, nueces, linaza, chía</td><td>Café (1–2 tazas sin azúcar)</td><td>Snacks de bolsa, salsas y aderezos de botella</td></tr>
<tr><td>Fruta entera: papaya, piña, fresas, manzana, plátano</td><td>Alcohol</td><td>Margarina y aceites reutilizados</td></tr>
<tr><td>Cúrcuma, jengibre, canela, comino, orégano, cilantro</td><td></td><td></td></tr></table>
<h3>Kit básico de especias (una sola compra para las 3 semanas)</h3>
<p><span class="pill">Cúrcuma</span><span class="pill">Canela</span><span class="pill">Pimienta negra</span><span class="pill">Comino</span><span class="pill">Orégano</span><span class="pill">Paprika</span><span class="pill">Laurel</span><span class="pill">Jengibre fresco</span><span class="pill">Ajo</span><span class="pill">Cilantro</span></p>
<h2 style="margin-top:12pt">4. Cocina 2 veces, come 7 días</h2>
<p>El secreto del plan son las <b>recetas base</b>: preparas pollo, arroz, legumbres y una salsa una vez, y los combinas de formas diferentes durante la semana. Por eso los menús repiten ingredientes a propósito: así compras menos, desperdicias menos y cocinas menos.</p>
<div class="grid2"><div class="box"><b>Domingo (60–90 min)</b><br>Cocinas las bases de la semana: proteína, grano, legumbre, desayuno horneado, salsa y snack.</div>
<div class="box"><b>Miércoles (20–30 min)</b><br>Recargas: una sopa o crema, verduras asadas y lo que se esté acabando.</div></div>
<p class="nota">El bono “Domingo de Preparación” tiene el paso a paso con horarios para cada semana.</p></section>""")

    nombres = {1: "Semana 1 · Arranque", 2: "Semana 2 · Ritmo", 3: "Semana 3 · Hábito"}
    frases = {1: "Esta semana el objetivo no es la perfección: es tener comida lista en la nevera.",
              2: "Ya conoces las bases. Ahora sumamos sopas, cremas y snacks nuevos.",
              3: "La semana del hábito: repites lo que más te gustó y cierras con tu propio plan."}
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
    for s in (1, 2, 3):
        rows = "".join(f"<tr><td><b>Día {(s-1)*7+i+1}</b><br><span class='nota'>{dias[i]}</span></td>" +
                       "".join(f"<td>{menu_cell(c)}</td>" for c in d) + "</tr>" for i, d in enumerate(MENU[s]))
        prep = "".join(f"<li><span class='pill'>{p.split(' ',1)[0]}</span> {p.split(' ',1)[1]}</li>" for p in PREP[s])
        compras = "".join(f"<div class='avoid'><h3>{cat}</h3><ul class='check'>{''.join(f'<li>{x}</li>' for x in items)}</ul></div>" for cat, items in COMPRAS[s].items())
        b.append(f"""<section class="break"><div class="sec"><div class="kicker">Días {(s-1)*7+1} a {s*7}</div><h1>{nombres[s]}</h1><p>{frases[s]}</p></div>
<h3>Menú de la semana</h3><table><tr><th style="width:11%">Día</th><th>Desayuno</th><th>Almuerzo</th><th>Cena</th><th>Snack / bebida</th></tr>{rows}</table>
<p class="nota">“Ensalada verde” = lechuga o mezcla de hojas + pepino + tomate + limón y aceite de oliva. La “comida libre consciente” se explica en el Plan B.</p>
<div class="box verde avoid"><b>Preparación del domingo — Semana {s}</b><ul>{prep}</ul></div></section>
<section class="break"><div class="kicker">Semana {s}</div><h2>Lista de compras (para 1 persona — duplica para 2)</h2>
<div class="grid2">{compras}</div><p class="nota">Las cantidades son aproximadas. Revisa tu despensa antes de salir: lo que te sobró de la semana anterior no se vuelve a comprar.</p></section>""")

    cats = ["Desayunos", "Almuerzos y cenas", "Snacks", "Bebidas", "Bases y salsas"]
    for c in cats:
        rs = [r for r in RECETAS if r["cat"] == c]
        b.append(f'<section class="break"><div class="sec"><div class="kicker">Recetas</div><h1>{c}</h1><p>{len(rs)} recetas. Cantidades para el número de porciones indicado.</p></div>' +
                 "".join(receta_html(r) for r in rs) + "</section>")

    b.append("""<section class="break"><div class="kicker">Paso 7</div><h1>Plan B: cuando la vida pasa</h1>
<h3>Si fallas un día</h3><p>No “empiezas de nuevo el lunes”. La siguiente comida vuelve al plan. Un día no arruina 21; abandonar sí.</p>
<h3>Comida libre consciente (1 por semana)</h3><ul><li>Elige con anticipación qué vas a comer: lo disfrutas más y evitas el “ya que estoy…”.</li><li>Come sentado, sin pantallas y despacio.</li><li>Acompaña con agua y, si puedes, con verduras.</li><li>La siguiente comida es normal: sin castigos ni ayunos de compensación.</li></ul>
<h3>Si comes fuera</h3><table><tr><th>Lugar</th><th>Mejor opción</th></tr>
<tr><td>Taquería</td><td>Tacos de pollo o pescado a la plancha, con cebolla, cilantro, salsa y limón. Agua natural.</td></tr>
<tr><td>Comida corrida / menú del día</td><td>Sopa o caldo + guisado con verduras + arroz pequeño. Agua del día sin azúcar o natural.</td></tr>
<tr><td>Pollería / asadero</td><td>Pollo sin piel + ensalada + papa o yuca hervida en lugar de fritas.</td></tr>
<tr><td>Comida rápida</td><td>Ensalada con proteína o hamburguesa sencilla sin papas; bebida sin azúcar.</td></tr>
<tr><td>Cumpleaños / reunión</td><td>Come un plato normal de comida antes del pastel. Disfruta una porción y sigue.</td></tr></table>
<h3>Si no tienes un ingrediente</h3><table><tr><th>Si no tienes…</th><th>Usa…</th></tr>
<tr><td>Quinoa</td><td>Arroz integral o cuscús</td></tr><tr><td>Camote / batata</td><td>Papa con piel o calabaza</td></tr>
<tr><td>Pescado blanco</td><td>Atún en agua o sardinas</td></tr><tr><td>Calabacita / zucchini</td><td>Chayote, ejotes o berenjena</td></tr>
<tr><td>Espinaca</td><td>Acelga, kale o lechuga (en crudo)</td></tr><tr><td>Leche</td><td>Bebida de avena, almendra o soya sin azúcar</td></tr>
<tr><td>Garbanzos</td><td>Frijoles blancos o lentejas</td></tr><tr><td>Champiñones</td><td>Calabacita o pimiento</td></tr></table>
<h2 style="margin-top:12pt">8. Día 22 en adelante</h2>
<ol><li>Elige tus 10 recetas favoritas del plan (márcalas con una estrella).</li><li>Repite el ciclo de 3 semanas cambiando 2 recetas por semana.</li>
<li>Mantén las 5 reglas y la preparación del domingo: son el 80% del resultado.</li><li>Usa el Método del Plato Ligero cuando cocines algo nuevo o comas fuera.</li></ol>
<div class="box verde"><b>Tu compromiso:</b> durante 21 días voy a seguir el plan lo mejor que pueda, sin buscar la perfección.<br><br>Firma: ______________________ &nbsp;&nbsp; Fecha de inicio: ____ / ____ / ______</div>""" + AVISO + "</section>")
    emit("Mesa-Ligera-Plan-21-Dias", "01-producto-principal", doc("Mesa Ligera — Plan de 21 días", "".join(b)))

# ======================================================================
# 02 EMPIEZA AQUÍ
# ======================================================================
def empieza_aqui():
    body = cover("Empieza Aquí", "Todo lo que necesitas saber para arrancar hoy, en 5 minutos.", "Lectura: 5 minutos", "👋🥗", bg="#1E3F36") + """
<section class="break"><div class="kicker">Minuto 1</div><h1>¿Qué recibiste?</h1>
<table><tr><th>Archivo</th><th>Qué es</th><th>Cuándo usarlo</th></tr>
<tr><td><b>Mesa Ligera — Plan de 21 días</b> (PDF)</td><td>El plan completo: menús, listas de compras, 40 recetas y Plan B.</td><td>Todos los días.</td></tr>
<tr><td><b>Bono 1 · Guía del Súper Ligero</b> (PDF)</td><td>Cómo comprar, leer etiquetas y ahorrar. Glosario de ingredientes por país.</td><td>Antes de ir al súper.</td></tr>
<tr><td><b>Bono 2 · Domingo de Preparación</b> (PDF)</td><td>La preparación de cada semana con horarios, en 90 minutos.</td><td>Cada domingo.</td></tr>
<tr><td><b>Bono 3 · Diario de 21 Días</b> (PDF imprimible)</td><td>Registro diario de agua, verduras, sueño, movimiento y cómo te sientes.</td><td>Cada noche, 1 minuto.</td></tr></table>
<p class="nota">Si agregaste algún complemento en tu compra (bebidas, postres, loncheras, planificador en Excel o semanas extra), lo encontrarás en el mismo correo de acceso.</p>
<div class="kicker" style="margin-top:12pt">Minutos 2 y 3</div><h2>Tu primer resultado en 3 pasos</h2>
<div class="grid3"><div class="box verde avoid"><h3>1. Hoy</h3><p>Abre el plan en la <b>Semana 1</b>, revisa la lista de compras y tacha lo que ya tienes en casa.</p></div>
<div class="box avoid"><h3>2. Mañana (o el fin de semana)</h3><p>Ve al súper con la lista y haz la <b>preparación del domingo</b> (60–90 min) con el Bono 2.</p></div>
<div class="box verde avoid"><h3>3. Día 1</h3><p>Sigue el menú. Por la noche, llena tu <b>Diario</b> en 1 minuto. Repite.</p></div></div>
<div class="kicker" style="margin-top:10pt">Minuto 4</div><h2>Cómo leer el plan</h2>
<ul><li>Cada receta tiene un código: <b>D</b> = desayuno, <b>A</b> = almuerzo y cena, <b>S</b> = snack, <b>B</b> = bebida, <b>S-B</b> = bases y salsas.</li>
<li>El menú usa los nombres de las recetas; si ves “A1 + A2” significa que sirves las dos recetas juntas en el mismo plato.</li>
<li>Las recetas marcadas como “base” se cocinan una vez y se usan en varios días.</li>
<li>Las listas de compras son para 1 persona. Para 2, duplica. Para familias, el complemento “Semanas 4 a 6 + Edición Familiar” trae la tabla de ajuste.</li></ul>
<div class="kicker" style="margin-top:10pt">Minuto 5</div><h2>Glosario rápido de ingredientes</h2>
<table><tr><th>En el plan decimos</th><th>También se llama</th></tr>
<tr><td>Aguacate</td><td>Palta</td></tr><tr><td>Frijoles</td><td>Porotos, caraotas, habichuelas</td></tr>
<tr><td>Calabacita (zucchini)</td><td>Zapallito, calabacín, zucchini</td></tr><tr><td>Calabaza</td><td>Ahuyama, zapallo, auyama</td></tr>
<tr><td>Camote</td><td>Batata, boniato</td></tr><tr><td>Arvejas</td><td>Chícharos, guisantes</td></tr>
<tr><td>Elote</td><td>Choclo, mazorca, maíz tierno</td></tr><tr><td>Cacahuate</td><td>Maní</td></tr>
<tr><td>Ejotes</td><td>Vainitas, habichuelas, porotos verdes</td></tr><tr><td>Plátano (maduro)</td><td>Banana, cambur, guineo</td></tr>
<tr><td>Fresas</td><td>Frutillas</td></tr><tr><td>Piña</td><td>Ananá</td></tr></table>
<div class="box"><b>¿Dudas o problemas con tu acceso?</b> Escríbenos a <b>[correo de soporte]</b>. Respondemos en días hábiles. Tienes <b>7 días de garantía</b>.</div>""" + AVISO + "</section>"
    emit("Empieza-Aqui", "02-empieza-aqui", doc("Empieza Aquí — Mesa Ligera", body))

# ======================================================================
# 03 BONOS
# ======================================================================
def bono1():
    body = cover("Guía del Súper Ligero", "Compra mejor, lee etiquetas en 10 segundos y gasta menos.", "Bono 1", "🛒🥬") + """
<section class="break"><div class="kicker">Bono 1</div><h1>Cómo comprar para la Mesa Ligera</h1>
<h3>La regla de las 3 zonas del súper</h3>
<div class="grid3"><div class="box verde avoid"><b>Zona verde — llena el carrito</b><br>Frutas y verduras, legumbres secas o en lata, huevo, pescado, pollo, avena, arroz integral, especias.</div>
<div class="box avoid"><b>Zona amarilla — compra con lista</b><br>Lácteos, pan, tortillas, aceites, frutos secos, enlatados. Revisa etiquetas.</div>
<div class="box borde avoid"><b>Zona roja — pasa de largo</b><br>Refrescos, jugos de caja, galletas, cereales azucarados, snacks de bolsa, embutidos.</div></div>
<h3>Leer una etiqueta en 10 segundos</h3>
<ol><li><b>Mira la lista de ingredientes, no el frente del empaque.</b> Mientras más corta y reconocible, mejor.</li>
<li><b>¿El azúcar está entre los 3 primeros ingredientes?</b> Déjalo en el estante.</li>
<li><b>Busca los nombres escondidos del azúcar:</b> jarabe de maíz, jarabe de glucosa, fructosa, dextrosa, maltodextrina, sacarosa, azúcar invertido, concentrado de jugo.</li>
<li><b>Sellos de advertencia</b> (en los países que los usan): “exceso de azúcares”, “exceso de sodio”, “exceso de grasas saturadas”. Mientras menos sellos, mejor.</li>
<li><b>“Light”, “natural” o “fit”</b> en el frente no significa nada si la lista de ingredientes es larga.</li></ol>
<h3>Cambios inteligentes (y casi siempre más baratos)</h3>
<table><tr><th>En lugar de…</th><th>Compra…</th><th>Por qué</th></tr>
<tr><td>Yogur de sabor</td><td>Yogur natural + fruta</td><td>Sin azúcar añadida; tú controlas el dulzor.</td></tr>
<tr><td>Cereal de caja</td><td>Avena en hojuelas</td><td>Más fibra, rinde el triple.</td></tr>
<tr><td>Jugo de caja</td><td>Fruta entera o agua fresca casera</td><td>Conservas la fibra.</td></tr>
<tr><td>Aderezo de botella</td><td>Aceite de oliva + limón + mostaza</td><td>Sin aditivos; se hace en 1 minuto.</td></tr>
<tr><td>Embutidos</td><td>Pollo cocido deshebrado o huevo</td><td>Menos sodio y aditivos.</td></tr>
<tr><td>Pan blanco de caja</td><td>Tortilla de maíz</td><td>Más simple y económica.</td></tr>
<tr><td>Snack de bolsa</td><td>Palomitas caseras o garbanzos crujientes</td><td>Mucho más económico por porción.</td></tr>
<tr><td>Salmón fresco</td><td>Sardinas o atún en lata</td><td>Omega-3 a una fracción del precio.</td></tr></table></section>
<section class="break"><h2>10 trucos para gastar menos</h2>
<ol><li>Compra con la lista del plan y no vayas con hambre.</li><li>Las legumbres secas cuestan mucho menos por porción que las de lata.</li>
<li>Fruta y verdura de temporada: siempre más barata y más sabrosa.</li><li>Mercado o tianguis para verduras; súper para despensa.</li>
<li>Verduras congeladas (arvejas, brócoli, mezcla) son tan nutritivas como las frescas y no se echan a perder.</li>
<li>Compra pollo entero o muslos y aprovecha el caldo.</li><li>Marca propia en avena, arroz, legumbres y enlatados.</li>
<li>Congela plátanos maduros para licuados y postres.</li><li>Usa los tallos del cilantro y el brócoli: también se comen.</li>
<li>Revisa la nevera el sábado: lo que está por echarse a perder va a la sopa del domingo.</li></ol>
<h2>Glosario de ingredientes por país</h2>
<table><tr><th>Plan</th><th>México</th><th>Colombia</th><th>Perú / Chile</th><th>Argentina / Uruguay</th></tr>
<tr><td>Aguacate</td><td>Aguacate</td><td>Aguacate</td><td>Palta</td><td>Palta</td></tr>
<tr><td>Frijoles</td><td>Frijoles</td><td>Fríjoles</td><td>Frejoles / Porotos</td><td>Porotos</td></tr>
<tr><td>Calabacita</td><td>Calabacita</td><td>Zucchini / Calabacín</td><td>Zapallito italiano</td><td>Zucchini / Zapallito</td></tr>
<tr><td>Calabaza</td><td>Calabaza</td><td>Ahuyama</td><td>Zapallo</td><td>Zapallo / Calabaza</td></tr>
<tr><td>Camote</td><td>Camote</td><td>Batata</td><td>Camote</td><td>Batata</td></tr>
<tr><td>Arvejas</td><td>Chícharos</td><td>Arvejas</td><td>Arvejas</td><td>Arvejas</td></tr>
<tr><td>Elote</td><td>Elote</td><td>Mazorca</td><td>Choclo</td><td>Choclo</td></tr>
<tr><td>Ejotes</td><td>Ejotes</td><td>Habichuelas</td><td>Vainitas / Porotos verdes</td><td>Chauchas</td></tr>
<tr><td>Cacahuate</td><td>Cacahuate</td><td>Maní</td><td>Maní</td><td>Maní</td></tr>
<tr><td>Plátano maduro</td><td>Plátano</td><td>Banano</td><td>Plátano</td><td>Banana</td></tr>
<tr><td>Fresas</td><td>Fresas</td><td>Fresas</td><td>Fresas / Frutillas</td><td>Frutillas</td></tr>
<tr><td>Chayote</td><td>Chayote</td><td>Guatila / Cidra</td><td>Caigua (similar)</td><td>Papa del aire (similar)</td></tr>
<tr><td>Jícama</td><td>Jícama</td><td>Pepino o mango verde</td><td>Yacón (similar)</td><td>Pepino o manzana verde</td></tr></table>
<p class="nota">Cuando un ingrediente no se consigue en tu país, el Plan B del producto principal trae sustitutos.</p></section>"""
    emit("Bono-1-Guia-del-Super-Ligero", "03-bonos", doc("Guía del Súper Ligero", body))

def bono2():
    sem = {
     1: [("0:00","Precalienta el horno a 200 °C. Pon a cocinar el arroz integral (A2)."),("0:05","Marina el pollo (A1). Pon las lentejas (A3) a cocinar."),
         ("0:15","Mete el pollo al horno. Arma la avena horneada (D7)."),("0:35","Saca el pollo; mete la avena (180 °C) y los garbanzos crujientes (S1) abajo."),
         ("0:45","Pica verduras para la sopa (A6) y ponla a cocinar."),("0:55","Haz el pico de gallo (S-B1). Lava y seca hojas verdes."),
         ("1:05","Porciona: pollo en 4 recipientes, arroz, lentejas (congela 2), sopa."),("1:20","Lava la cocina. ¡Listo!")],
     2: [("0:00","Pon el caldo de pollo (A14) a hervir."),("0:05","Arroz integral (A2) al fuego. Mezcla el pudín de chía (D3) en 3 frascos."),
         ("0:15","Prepara las albóndigas (A12) y su salsa."),("0:35","Agrega las verduras al caldo. Cocina la calabaza para la crema (A11)."),
         ("0:55","Licúa la crema. Haz el hummus (S2) y las bolitas (S5)."),("1:10","Porciona y congela 2 porciones de albóndigas para la semana 3."),
         ("1:25","Limpieza final.")],
     3: [("0:00","Precalienta horno a 200 °C. Si no tienes frijoles congelados, pon frijoles de olla (A15) en olla de presión."),
         ("0:10","Arroz integral (A2). Marina y hornea el pollo (A1)."),("0:20","Chili de frijol y lenteja (A18)."),
         ("0:35","Avena horneada (D7) al horno. Garbanzos crujientes (S1)."),("0:50","Asa tomates para la salsa verde (S-B2) y licúa."),
         ("1:05","Porciona todo. Saca de congelador las albóndigas para el miércoles."),("1:20","Limpieza final.")],
    }
    rows = ""
    for s, pasos in sem.items():
        rows += f'<div class="avoid"><h2>Semana {s}</h2><table><tr><th style="width:14%">Minuto</th><th>Qué haces</th></tr>' + \
                "".join(f"<tr><td><b>{t}</b></td><td>{menu_cell(x)}</td></tr>" for t, x in pasos) + "</table></div>"
    body = cover("Domingo de Preparación", "La semana lista en 90 minutos: el orden exacto, para que nada se queme y todo esté listo al mismo tiempo.", "Bono 2", "⏱️🍲") + f"""
<section class="break"><div class="kicker">Bono 2</div><h1>La semana lista en 90 minutos</h1>
<p>El orden importa: primero lo que tarda más (granos, legumbres, horno), después lo rápido (salsas, snacks). Mientras algo se cocina, tú avanzas con otra cosa.</p>
<div class="grid2"><div class="box verde avoid"><b>Antes de empezar</b><ul class="check"><li>Compras hechas con la lista de la semana</li><li>Recipientes limpios (8–10)</li><li>Música o un pódcast</li><li>Cocina despejada</li></ul></div>
<div class="box avoid"><b>Equipo mínimo</b><ul><li>1 olla grande y 1 mediana</li><li>1 sartén</li><li>1 bandeja de horno</li><li>Licuadora</li><li>Cuchillo y tabla</li></ul></div></div>
{rows}</section>
<section class="break"><h2>¿Cuánto dura cada cosa?</h2>
<table><tr><th>Preparación</th><th>Refrigerador</th><th>Congelador</th></tr>
<tr><td>Pollo cocido</td><td>3–4 días</td><td>2–3 meses</td></tr><tr><td>Arroz integral cocido</td><td>4 días</td><td>2 meses</td></tr>
<tr><td>Lentejas, frijoles, chili</td><td>4–5 días</td><td>3 meses</td></tr><tr><td>Sopas y cremas</td><td>4 días</td><td>3 meses</td></tr>
<tr><td>Albóndigas en salsa</td><td>4 días</td><td>3 meses</td></tr><tr><td>Avena horneada</td><td>5 días</td><td>2 meses</td></tr>
<tr><td>Pudín de chía</td><td>3 días</td><td>No recomendado</td></tr><tr><td>Pico de gallo</td><td>3 días</td><td>No recomendado</td></tr>
<tr><td>Salsa verde asada</td><td>5 días</td><td>2 meses</td></tr><tr><td>Hummus</td><td>5 días</td><td>1 mes</td></tr>
<tr><td>Pescado cocido</td><td>2 días</td><td>No recomendado</td></tr></table>
<h3>Reglas de oro de conservación</h3><ul><li>Deja enfriar máximo 1–2 horas antes de refrigerar.</li><li>Etiqueta con cinta y marcador: qué es y qué día lo cocinaste.</li>
<li>Recalienta solo la porción que vas a comer, hasta que esté bien caliente.</li><li>Descongela en el refrigerador la noche anterior, no sobre la mesa.</li></ul>
<h3>Preparación del miércoles (20–30 min)</h3><ol><li>Revisa qué se está acabando.</li><li>Cocina una sopa o crema rápida, o verduras asadas.</li><li>Corta verduras para snacks y ensaladas de 3 días.</li><li>Saca del congelador lo que usarás jueves y viernes.</li></ol></section>"""
    emit("Bono-2-Domingo-de-Preparacion", "03-bonos", doc("Domingo de Preparación", body))

def bono3():
    pages = ""
    for s in (1, 2, 3):
        filas = ""
        for d in range(1, 8):
            n = (s-1)*7 + d
            filas += f"<tr><td><b>Día {n}</b></td><td>○○○○○○○○</td><td>☐ ☐</td><td>☐</td><td>☐</td><td>☐</td><td>1 2 3 4 5</td><td>1 2 3 4 5</td><td style='width:22%'></td></tr>"
        pages += f"""<section class="break"><div class="kicker">Diario · Semana {s}</div><h1>Semana {s}</h1>
<table style="font-size:8.5pt"><tr><th>Día</th><th>Agua (vasos)</th><th>Verdura alm./cena</th><th>Sin bebidas azucaradas</th><th>20 min de movimiento</th><th>7 h de sueño</th><th>Energía</th><th>Ligereza</th><th>Notas</th></tr>{filas}</table>
<p class="nota">Energía y ligereza: 1 = muy baja · 5 = excelente. Es tu percepción, no una medición médica.</p>
<div class="grid2"><div class="box avoid"><b>Lo que mejor me funcionó esta semana</b><div class="linea"></div><div class="linea"></div><div class="linea"></div></div>
<div class="box avoid"><b>Lo que voy a ajustar la próxima semana</b><div class="linea"></div><div class="linea"></div><div class="linea"></div></div></div>
<div class="box verde avoid"><b>Mis 3 recetas favoritas de la semana</b><div class="linea"></div><div class="linea"></div><div class="linea"></div></div></section>"""
    body = cover("Diario de 21 Días", "Un minuto por noche para ver tu avance y mantener la motivación.", "Bono 3 · Imprimible", "📓✨") + f"""
<section class="break"><div class="kicker">Antes de empezar</div><h1>Mi punto de partida</h1>
<p>Responde con sinceridad. Al final de los 21 días volverás a esta página.</p>
<table><tr><th>Pregunta</th><th style="width:30%">Día 1</th><th style="width:30%">Día 21</th></tr>
<tr><td>¿Cómo calificas tu energía en la tarde? (1–5)</td><td></td><td></td></tr>
<tr><td>¿Qué tan pesado(a) te sientes después de comer? (1 = nada, 5 = mucho)</td><td></td><td></td></tr>
<tr><td>¿Cuántos días a la semana comes verdura en 2 comidas?</td><td></td><td></td></tr>
<tr><td>¿Cuántas bebidas azucaradas tomas al día?</td><td></td><td></td></tr>
<tr><td>¿Cuántas veces a la semana pides comida rápida?</td><td></td><td></td></tr>
<tr><td>¿Cuánto gastas en comida a la semana (aprox.)?</td><td></td><td></td></tr>
<tr><td>Medida de cintura (opcional)</td><td></td><td></td></tr></table>
<div class="box verde"><b>¿Por qué quiero hacer esto?</b> (Escríbelo. Lo leerás en los días difíciles.)<div class="linea"></div><div class="linea"></div><div class="linea"></div></div>
<h3>Cómo usar el diario</h3><ol><li>Imprímelo o úsalo en tu tableta con una app para anotar PDFs.</li><li>Cada noche marca lo que cumpliste. Toma 1 minuto.</li><li>El domingo completa la reflexión de la semana.</li><li>No busques 100%: 5 de 7 días ya es un gran resultado.</li></ol></section>
{pages}
<section class="break"><div class="kicker">Día 21</div><h1>Lo lograste</h1><p>Vuelve a la página “Mi punto de partida” y completa la columna del Día 21. Compara.</p>
<div class="box verde avoid"><b>Mis 10 recetas favoritas del plan</b>{''.join('<div class="linea"></div>' for _ in range(10))}</div>
<div class="box avoid"><b>Mi plan para las próximas 3 semanas</b>{''.join('<div class="linea"></div>' for _ in range(5))}</div></section>"""
    emit("Bono-3-Diario-21-Dias", "03-bonos", doc("Diario de 21 Días", body))

# ======================================================================
# ORDER BUMPS
# ======================================================================
def ob1():
    rs = "".join(receta_simple(*r) for r in OB1_BEBIDAS)
    body = cover("Aguas y Tés Ligeros", "20 bebidas sin azúcar para reemplazar refrescos y jugos de caja, frías y calientes.", "Complemento · 20 recetas", "🍹🫖", bg="#2B6A6E") + f"""
<section class="break"><div class="kicker">Antes de empezar</div><h1>Por qué las bebidas importan</h1>
<p>Un refresco o un jugo de caja al día puede sumar muchas cucharaditas de azúcar sin que lo notes. Cambiar solo las bebidas es uno de los ajustes más fáciles y con más impacto de toda la Mesa Ligera.</p>
<div class="grid2"><div class="box verde avoid"><b>Plan de transición de 7 días</b><ol><li>Días 1–2: mitad agua fresca casera, mitad tu bebida habitual.</li><li>Días 3–4: agua fresca con un poco de miel o stevia.</li><li>Días 5–7: aguas y tés sin endulzar o casi.</li></ol></div>
<div class="box avoid"><b>Para tomar más agua</b><ul><li>Ten una jarra preparada siempre en la nevera.</li><li>Una botella visible en tu escritorio.</li><li>Un vaso antes de cada comida.</li><li>Usa las combinaciones en botella (receta 20).</li></ul></div></div>
<p class="nota">Las cantidades de endulzante son opcionales. Si tienes alguna condición médica, consulta a tu profesional de salud sobre infusiones y hierbas.</p></section>
<section class="break"><div class="kicker">Aguas frescas</div><h2>Recetas 1 a 10</h2>{''.join(receta_simple(*r, rid=str(i+1)) for i, r in enumerate(OB1_BEBIDAS[:10]))}</section>
<section class="break"><div class="kicker">Tés, infusiones y bebidas calientes</div><h2>Recetas 11 a 20</h2>{''.join(receta_simple(*r, rid=str(i+11)) for i, r in enumerate(OB1_BEBIDAS[10:]))}</section>"""
    emit("OB1-Aguas-y-Tes-Ligeros", "04-order-bump-1", doc("Aguas y Tés Ligeros", body))

def ob2():
    body = cover("Postres Ligeros", "15 postres sin azúcar refinada para el antojo de la tarde y de la noche.", "Complemento · 15 recetas", "🍫🍓", bg="#8A3F2A") + f"""
<section class="break"><div class="kicker">Antes de empezar</div><h1>El antojo no es el enemigo</h1>
<p>Prohibir el dulce casi siempre termina en un atracón. En la Mesa Ligera lo planeamos: un postre ligero, en porción razonable, hecho con fruta, cacao, avena o yogur.</p>
<div class="grid3"><div class="box verde avoid"><b>Endulza con fruta</b><br>Plátano maduro, dátiles, mango y manzana asada.</div>
<div class="box avoid"><b>Suma fibra o proteína</b><br>Avena, chía, yogur o frutos secos: el dulce te dura más.</div>
<div class="box verde avoid"><b>Porción y momento</b><br>Sirve en plato pequeño y siéntate a disfrutarlo.</div></div>
<table><tr><th>Si se te antoja…</th><th>Prueba…</th></tr><tr><td>Chocolate</td><td>Mousse de cacao y aguacate · Mug cake · Brownie de frijol</td></tr>
<tr><td>Algo frío</td><td>Nice cream · Paletas de mango · Yogur helado</td></tr><tr><td>Algo tibio</td><td>Manzana asada · Compota de pera · Piña asada</td></tr>
<tr><td>Algo para llevar</td><td>Galletas de avena · Bolitas de coco y limón</td></tr></table></section>
<section class="break"><h2>Las 15 recetas</h2>{''.join(receta_simple(*r, rid=str(i+1)) for i, r in enumerate(OB2_POSTRES))}</section>"""
    emit("OB2-Postres-Ligeros", "05-order-bump-2", doc("Postres Ligeros", body))

def ob3():
    formula = "".join(f"<div class='box {'verde' if i%2==0 else ''} avoid'><b>{t}</b><ul>{''.join(f'<li>{x}</li>' for x in xs)}</ul></div>" for i, (t, xs) in enumerate(OB3_FORMULA))
    combos = "".join(f"<tr><td><b>{i+1}</b></td><td><b>{n}</b></td><td>{d}</td><td>☐</td></tr>" for i, (n, d) in enumerate(OB3_COMBOS))
    body = cover("Lonchera Ligera", "30 combinaciones para llevar al trabajo o a la escuela, armadas en 5 minutos con lo que ya cocinaste.", "Complemento · 30 loncheras", "🍱🥗", bg="#3E5A2F") + f"""
<section class="break"><div class="kicker">La fórmula</div><h1>Arma cualquier lonchera en 5 minutos</h1>
<p>Escoge una opción de cada columna. Con las recetas base de la Mesa Ligera, ya tienes casi todo cocinado.</p><div class="grid2">{formula}</div>
<h3>Reglas de una lonchera que llega bien</h3><ul><li>Salsas y aderezos siempre en un frasquito aparte.</li><li>Hojas verdes arriba, ingredientes húmedos abajo.</li>
<li>Tortillas o tostadas envueltas aparte para que no se humedezcan.</li><li>Si no tienes refrigerador en el trabajo, usa bolsa térmica con gel frío.</li><li>Sopas y cremas en termo, bien calientes.</li></ul></section>
<section class="break"><h2>30 combinaciones listas</h2><table><tr><th>#</th><th>Lonchera</th><th>Qué lleva</th><th>✓</th></tr>{combos}</table></section>
<section class="break"><h2>Checklist de la noche anterior</h2><ul class="check"><li>Elegí la combinación de mañana</li><li>Porcioné la proteína y la base</li><li>Corté las verduras</li><li>Salsa en frasquito aparte</li><li>Snack listo (fruta, garbanzos o hummus)</li><li>Botella de agua llena en la nevera</li><li>Cubiertos y servilleta en la bolsa</li></ul>
<h3>Planificador de loncheras de la semana</h3><table><tr><th>Día</th><th>Lonchera</th><th>Snack</th><th>Bebida</th></tr>
{''.join(f"<tr><td>{d}</td><td style='height:26pt'></td><td></td><td></td></tr>" for d in ['Lunes','Martes','Miércoles','Jueves','Viernes'])}</table>
<h3>Recipientes recomendados</h3><ul><li>Recipiente de vidrio con divisiones (va al microondas).</li><li>2 frascos pequeños para salsas.</li><li>1 termo para sopas.</li><li>Bolsa térmica + gel frío.</li></ul></section>"""
    emit("OB3-Lonchera-Ligera", "06-order-bump-3", doc("Lonchera Ligera", body))

# ======================================================================
# UPSELL
# ======================================================================
def upsell():
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
    b = [cover("Mesa Ligera: Semanas 4 a 6", "21 días más de menús, 20 recetas nuevas de la cocina latina y la Edición Familiar para cocinar para 2, 4 o 6 personas.", "Edición Familiar + Plan 80/20", "🍲👨‍👩‍👧", bg="#1E3F36")]
    b.append("""<section class="break"><div class="kicker">Bienvenida</div><h1>La siguiente etapa</h1>
<p>Las primeras 3 semanas crearon el hábito. Las semanas 4 a 6 lo vuelven parte de tu vida: platos latinos de siempre (ceviche, ajiaco, pozole, locro, arroz con pollo, chilaquiles) en versión ligera, pensados para toda la familia.</p>
<div class="grid2"><div class="box verde avoid"><b>Qué incluye</b><ul><li>Semanas 4, 5 y 6: menú día por día.</li><li>3 listas de compras nuevas.</li><li>20 recetas nuevas (U1 a U20).</li><li>Edición Familiar: tabla para ajustar porciones.</li><li>Plan 80/20 de mantenimiento.</li><li>Guía de fiestas, reuniones y viajes.</li></ul></div>
<div class="box avoid"><b>Cómo usarlo</b><ol><li>Termina las semanas 1 a 3 (o empieza aquí si ya tienes la base).</li><li>Usa la tabla familiar para ajustar cantidades.</li><li>Las recetas base del plan principal (pollo, arroz, frijoles, salsas) se siguen usando.</li></ol></div></div>
<h2>Edición Familiar: ajusta cualquier receta</h2>
<p>Las recetas indican sus porciones. Multiplica cada ingrediente por el factor de la tabla. Especias y sal: aumenta poco a poco y prueba.</p>
<table><tr><th>Receta para…</th><th>Cocinar para 1</th><th>Para 2</th><th>Para 4</th><th>Para 6</th></tr>
<tr><td>2 porciones</td><td>× 0.5</td><td>× 1</td><td>× 2</td><td>× 3</td></tr>
<tr><td>4 porciones</td><td>× 0.25 (o congela)</td><td>× 0.5</td><td>× 1</td><td>× 1.5</td></tr>
<tr><td>6 porciones</td><td>Congela 4</td><td>× 0.33 (o congela)</td><td>× 0.67</td><td>× 1</td></tr></table>
<h3>Niños en la Mesa Ligera</h3><ul><li>Sirve la misma comida, con la salsa picante aparte.</li><li>Deja que armen sus tacos o bowls: comen más verdura cuando eligen.</li>
<li>Porción infantil: aproximadamente la mitad de la de un adulto (ajusta según edad y apetito).</li><li>Postres ligeros y paletas de fruta son perfectos para ellos.</li></ul>
<p class="nota">Si un niño tiene alergias o necesidades especiales, sigue las indicaciones de su pediatra.</p></section>""")
    for s in (4, 5, 6):
        rows = "".join(f"<tr><td><b>Día {(s-1)*7+i+1}</b><br><span class='nota'>{dias[i]}</span></td>" + "".join(f"<td>{menu_cell(c, up=True)}</td>" for c in d) + "</tr>" for i, d in enumerate(UP_MENU[s]))
        comp = "".join(f"<li>{x}</li>" for x in UP_COMPRAS[s])
        b.append(f"""<section class="break"><div class="sec"><div class="kicker">Días {(s-1)*7+1} a {s*7}</div><h1>Semana {s}</h1></div>
<table><tr><th style="width:11%">Día</th><th>Desayuno</th><th>Almuerzo</th><th>Cena</th><th>Snack / postre</th></tr>{rows}</table>
<div class="box verde avoid"><b>Lista de compras — Semana {s} (para 2 personas; ajusta con la tabla familiar)</b><ul class="check" style="columns:2">{comp}</ul></div></section>""")
    cats = ["Desayunos", "Almuerzos y cenas", "Snacks", "Postres"]
    for c in cats:
        rs = [r for r in UP_RECETAS if r[1] == c]
        b.append(f'<section class="break"><div class="sec"><div class="kicker">Recetas nuevas</div><h1>{c}</h1></div>' +
                 "".join(receta_simple(r[2], r[3], r[4] + " porciones", r[5], r[6], r[7], rid=r[0]) for r in rs) + "</section>")
    b.append("""<section class="break"><div class="kicker">Mantenimiento</div><h1>El Plan 80/20</h1>
<p>Después de 6 semanas no necesitas un plan rígido. Necesitas un sistema que aguante la vida real.</p>
<div class="grid2"><div class="box verde avoid"><b>El 80% (entre semana)</b><ul><li>Preparación del domingo, siempre.</li><li>Método del Plato Ligero en almuerzo y cena.</li><li>Bebidas sin azúcar.</li><li>Rotación de tus 15 recetas favoritas.</li></ul></div>
<div class="box avoid"><b>El 20% (flexible)</b><ul><li>2–3 comidas libres conscientes por semana.</li><li>Reuniones, salidas y celebraciones.</li><li>Cero culpa: la siguiente comida vuelve al plan.</li></ul></div></div>
<h3>Tu menú rotativo de 4 semanas (hazlo tú)</h3><table><tr><th>Semana</th><th>Proteína base</th><th>Legumbre</th><th>Sopa / crema</th><th>Plato estrella</th></tr>
<tr><td>A</td><td>Pollo al limón</td><td>Lentejas</td><td>Sopa de verduras</td><td>Bowl de quinoa</td></tr><tr><td>B</td><td>Albóndigas</td><td>Frijoles</td><td>Crema de calabaza</td><td>Tacos de pescado</td></tr>
<tr><td>C</td><td>Pollo guisado</td><td>Garbanzos</td><td>Caldo de pollo</td><td>Arroz con pollo</td></tr><tr><td>D</td><td>Pescado</td><td>Chili</td><td>Locro ligero</td><td>Pozole verde</td></tr></table>
<h2>Fiestas, reuniones y viajes</h2>
<table><tr><th>Situación</th><th>Estrategia</th></tr>
<tr><td>Fiesta con buffet</td><td>Primero recorre todo, luego sirve un plato con la regla del Plato Ligero. Un solo plato.</td></tr>
<tr><td>Navidad / fin de año</td><td>Disfruta las cenas especiales; los días entre fiestas, vuelve a sopas, ensaladas y bowls.</td></tr>
<tr><td>Asado o parrillada</td><td>Prioriza pollo o pescado, ensaladas y verduras asadas; una porción de carne roja.</td></tr>
<tr><td>Viaje</td><td>Desayuno con fruta y proteína; agua siempre contigo; una comida “local” al día sin culpa.</td></tr>
<tr><td>Alcohol</td><td>Alterna cada bebida con un vaso de agua; evita mezclas con refresco.</td></tr></table>""" + AVISO + "</section>")
    emit("Upsell-Mesa-Ligera-Semanas-4-a-6-Edicion-Familiar", "08-upsell", doc("Mesa Ligera — Semanas 4 a 6", "".join(b)))

if __name__ == "__main__":
    producto_principal(); empieza_aqui(); bono1(); bono2(); bono3(); ob1(); ob2(); ob3(); upsell()
    json.dump(JOBS, open(os.path.join(os.path.dirname(__file__), "jobs_pdf.json"), "w"), indent=1)
    print(len(JOBS), "docs")
