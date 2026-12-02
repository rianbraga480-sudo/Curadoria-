# Order Bumps — especificação dos 4 complementos

Os entregáveis estão nas pastas 04 a 07. A copy de checkbox pronta está em `10-checkout/checkout.md`.

| | OB1 | OB2 | OB3 | OB4 |
|---|---|---|---|---|
| **Nome** | Aguas y Tés Ligeros | Postres Ligeros | Lonchera Ligera | Planificador Mesa Ligera |
| **Arquivo** | `04-order-bump-1/OB1-Aguas-y-Tes-Ligeros.pdf` (8 pág.) | `05-order-bump-2/OB2-Postres-Ligeros.pdf` (6 pág.) | `06-order-bump-3/OB3-Lonchera-Ligera.pdf` (5 pág.) | `07-order-bump-4/OB4-Planificador-Mesa-Ligera.xlsx` |
| **Formato** | PDF, 20 receitas | PDF, 15 receitas | PDF, fórmula + 30 combinações + checklist + planejador | Planilha Excel/Google Sheets com fórmulas |
| **Preço** | **US$3** | **US$5** | **US$7** | **US$9** |
| **Benefício** | Largar refrigerante e suco de caixa sem sofrer | Matar a vontade de doce sem sair do plano | Levar comida saudável ao trabalho em 5 min | Lista de compras automática a partir do menu |
| **Problema que resolve** | Bebidas açucaradas (objeção "não consigo largar o refri") | Antojo noturno, que derruba dietas | Almoço fora de casa (comida rápida no trabalho) | Trabalho manual de planejar e calcular quantidades / família com N pessoas |
| **Headline (ES)** | "20 bebidas sin azúcar que sí dan ganas de tomar" | "El postre también cabe en tu Mesa Ligera" | "Tu almuerzo del trabajo, listo en 5 minutos" | "Elige tu menú y la lista de compras se arma sola" |
| **Copy curta checkout (ES)** | ¡Sí, quiero agregar Aguas y Tés Ligeros por solo US$3! 20 bebidas sin azúcar + plan de transición de 7 días. | ¡Sí, agrega Postres Ligeros por US$5! 15 postres sin azúcar refinada para el antojo de la tarde y la noche. | ¡Sí, quiero la Lonchera Ligera por US$7! 30 combinaciones para llevar armadas con lo que ya cocinaste. | ¡Sí, agrega el Planificador automático por US$9! Menú con un clic, lista de compras automática, presupuesto y diario. |
| **Motivo para adicionar** | Custa menos que um refrigerante; ataca o hábito mais fácil de mudar | O doce é o principal motivo de abandono | Quem trabalha fora come mal no almoço | Economiza tempo toda semana e escala para a família |
| **Relação com o principal** | Expande a seção "Bebidas" (4 → 24 receitas) | Cobre a lacuna de sobremesas do plano | Reaproveita as receitas base do plano | Usa as 40 receitas do plano como base de dados |

## Por que não são repetitivos
Cada bump resolve um momento diferente do dia (bebida, sobremesa, almoço fora, planejamento) e usa um formato diferente (receitas de bebida, receitas de doce, sistema de montagem, ferramenta). Nenhum repete receitas do produto principal (o OB3 combina receitas base, que é justamente a proposta).

## Planilha OB4 — o que tem dentro
- **Planificador:** 7 dias × desayuno/almuerzo/cena/snack com menu suspenso (40 receitas + "Comida libre", "Ensalada verde", "Sobras"), campo "personas", linhas de acompanhamentos extras. Vem pré-preenchido com a Semana 1.
- **Lista de compras:** 85 ingredientes; quantidade calculada por fórmula (SUMIFS) a partir do menu e do número de pessoas; destaque automático do que precisa comprar; coluna de preço e total estimado.
- **Presupuesto:** 6 semanas, orçamento × gasto real, diferença com alerta em vermelho, média semanal.
- **Diario 21 días:** hábitos com "x", energia e leveza 1–5, % de cumprimento automático.
- **Recetas:** base de dados com 240 linhas (receita × ingrediente × quantidade por porção).
- Validado com LibreOffice: 0 erros de fórmula.
