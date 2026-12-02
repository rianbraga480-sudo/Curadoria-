# 10 — Checkout (copy pronta, em espanhol LATAM)

**Banner:** `12-images/banner-checkout-960x288.png`
**Imagem do produto:** `12-images/capa-producto-principal.png`

---

## Headline
**Estás a un paso de tu Mesa Ligera**

## Subheadline
21 días de menús, listas de compras y 40 recetas fáciles. Acceso inmediato en tu correo.

## Resumen de tu compra
| | |
|---|---|
| **Mesa Ligera — Plan de 21 días** (PDF) | **US$10** |
| + Empieza Aquí | Incluido |
| + Bono 1 · Guía del Súper Ligero | Incluido |
| + Bono 2 · Domingo de Preparación | Incluido |
| + Bono 3 · Diario de 21 Días | Incluido |
| **Total** | **US$10 · pago único** |

---

## Order bumps (checkbox) — na ordem em que aparecem

### ☐ OB1 — Aguas y Tés Ligeros · US$3
**¡Sí, quiero agregar Aguas y Tés Ligeros por solo US$3!**
20 bebidas sin azúcar (aguas frescas, tés e infusiones) para dejar los refrescos y jugos de caja sin sufrir. Incluye plan de transición de 7 días. *Precio exclusivo de esta página.*

### ☐ OB2 — Postres Ligeros · US$5
**¡Sí, agrega Postres Ligeros por US$5!**
15 postres sin azúcar refinada (mousse de cacao, nice cream, brownie de frijol, paletas de mango…) para el antojo de la tarde y la noche, sin salirte del plan.

### ☐ OB3 — Lonchera Ligera · US$7
**¡Sí, quiero la Lonchera Ligera por US$7!**
30 combinaciones para llevar al trabajo o a la escuela, armadas en 5 minutos con lo que ya cocinaste, más la fórmula de 4 pasos y el checklist de la noche anterior.

### ☐ OB4 — Planificador Mesa Ligera (Excel + Google Sheets) · US$9
**¡Sí, agrega el Planificador automático por US$9!**
Elige tu menú con un clic y la lista de compras se arma sola, con cantidades para el número de personas que comen. Incluye presupuesto semanal y diario de 21 días.

---

## Garantía
🛡️ **Garantía de 7 días.** Si Mesa Ligera no es para ti, te devolvemos el 100% de tu dinero. Sin preguntas.

## Elementos de confianza
- 🔒 Pago 100% seguro y encriptado
- ⚡ Acceso inmediato: recibes todo en tu correo apenas se confirme el pago
- 💳 Pago único · sin suscripciones ni cobros mensuales
- 🌎 Pagas en tu moneda local (la plataforma convierte automáticamente)
- 📱 Funciona en celular, tableta y computadora
- ✉️ Soporte por correo: [correo de soporte]

## CTA (botão)
**QUIERO MI ACCESO AHORA**

Texto pequeño bajo el botón: *Al completar tu compra recibirás el acceso en tu correo. Revisa también la carpeta de spam o promociones.*

---

## Configuração recomendada na plataforma (Hotmart / Kiwify / Cakto / Eduzz)
- Produto principal: US$10 (ou moeda local equivalente se a plataforma exigir), pagamento único, cartão + métodos locais (OXXO/SPEI no México, PSE/Efecty na Colômbia, etc. — **conferir quais métodos a plataforma escolhida oferece em cada país; NÃO CONFIRMADO aqui**).
- 4 order bumps ativos, desmarcados por padrão, nesta ordem (do mais barato ao mais caro).
- Página de obrigado com redirect para a página de upsell (`08-upsell/pagina-upsell.md`), oferta one-click.
- Campos mínimos: nome, e-mail, (telefone opcional para recuperação de carrinho via WhatsApp).
- Pixel/Conversions API da Meta: eventos `InitiateCheckout`, `AddPaymentInfo`, `Purchase` (com valor total incluindo bumps).
