# 00 — Investigação: mineração de ofertas Low Ticket LATAM

> Data da pesquisa: 02/12/2026. Análise em português; todo material para o consumidor final está em espanhol LATAM.

## 1. Como a pesquisa foi feita (e limitações — leia primeiro)

| Fonte | Status |
|---|---|
| **Meta Ads Library** (facebook.com/ads/library) | **BLOQUEADA neste ambiente.** O proxy de rede da sessão recusou `www.facebook.com` e `graph.facebook.com` (HTTP 403). Nenhum anúncio foi visto diretamente. |
| Landing pages das ofertas (hotmart.com, *.online, *.web.app etc.) | **Bloqueadas para leitura direta** (falha de DNS/proxy). |
| Mecanismo de busca (snippets indexados das páginas de vendas) | **Usado.** Todas as evidências abaixo vêm do texto indexado das próprias páginas de vendas. |

**Consequência prática (Regra de Evidência):**
- *Ads observados*, *anúncio mais antigo*, *volume de criativos*, *hooks* e *países de veiculação* = **NÃO CONFIRMADO** para todas as 5 ofertas.
- Preço, bônus, garantia e plataforma = **CONFIRMADO** apenas quando aparecem literalmente no texto indexado da página (citado abaixo).
- O sinal de "operação ativa" usado aqui foi **repetição de mercado**: várias páginas independentes vendendo o mesmo mecanismo, no mesmo preço, com a mesma estrutura de oferta (INFERÊNCIA — não é prova de vendas).

**Validação recomendada antes de investir em tráfego (10 minutos):** abra as buscas abaixo na Meta Ads Library (Todos os anúncios · Ativos), troque o país (MX, CO, CL, PE, AR, EC) e conte anunciantes, criativos e datas de início:

- `https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=MX&q=recetas%20antiinflamatorias&search_type=keyword_unordered`
- `https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=CO&q=recetario%20pdf&search_type=keyword_unordered`
- `https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=MX&q=1000%20actividades&search_type=keyword_unordered`
- `https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=CO&q=prompts%20emprendedoras&search_type=keyword_unordered`
- `https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=MX&q=men%C3%BA%20semanal%20lista%20de%20compras&search_type=keyword_unordered`

(São URLs de busca montadas por nós, não evidências.)

### Buscas realizadas
1. `recetario PDF "acceso inmediato" "solo $" México` (+ Meta Ads Library)
2. `hotmart "pago único" "acceso inmediato" kit digital plantillas emprendedores $9.90`
3. `"guía digital"/"ebook" "por solo $" "descarga inmediata" mamás niños actividades imprimibles`
4. `pack prompts ChatGPT emprendedores "pago único" "acceso inmediato" USD hotmart`
5. `planilla finanzas personales excel "pago único" USD 9 hotmart`
6. `"menú semanal"/"plan de comidas" PDF "lista de compras" hotmart`
7. Buscas de aprofundamento para as ofertas 1, 2 e 5.

---

## 2. As 5 ofertas encontradas

### Tabela comparativa

| # | Oferta | País | Nicho | Público | Promessa | Preço | Anunciante | Ads observados | Anúncio mais antigo | Página | Tipo de produto | Confiança |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Mi Cocina Antiinflamatoria | LATAM multi-país (INFERÊNCIA: preço em USD, espanhol neutro) | Alimentação / saúde | Adultos (INFERÊNCIA: mulheres 30–60) | +2.500 receitas antiinflamatórias | **US$9,90** (âncora US$79,90) — CONFIRMADO | NÃO CONFIRMADO | NÃO CONFIRMADO | NÃO CONFIRMADO | recetaantiinflamatoria.online | Recetario PDF (4 livros) + 8 bônus | Média |
| 2 | 1000 Actividades — Digital KIDS | LATAM multi-país ("cobro en tu moneda local") | Educação infantil | Mães, avós, professoras | +1.000 atividades imprimíveis | **US$12** (âncora US$24) — CONFIRMADO | NÃO CONFIRMADO | NÃO CONFIRMADO | NÃO CONFIRMADO | mil-actividades.web.app | Pack PDF imprimível + 5 bônus | Média |
| 3 | Packs de prompts IA para empreendedoras (ex.: Creative Queen AI Prompts) | LATAM (INFERÊNCIA) | IA / negócios | Empreendedoras, freelancers | +100 prompts prontos | **≈US$9** — CONFIRMADO no texto ("Aproximadamente $9 USD") | anmaestudioweb.com | NÃO CONFIRMADO | NÃO CONFIRMADO | anmaestudioweb.com/creative-queen-ai-prompts-emprendedoras/ | Pack de prompts | Média-baixa |
| 4 | Planilhas de finanças pessoais (Hotmart) | LATAM (INFERÊNCIA) | Finanças pessoais | Adultos endividados/desorganizados | Controlar gastos e dívidas | **US$9** (Plantilla Premium) / **US$4** (outra) — CONFIRMADO | Vários produtores Hotmart | NÃO CONFIRMADO | NÃO CONFIRMADO | pay.hotmart.com/G82036746F | Planilha Excel/Sheets | Média-baixa |
| 5 | 7 Días de Menús + 60 Viandas: "Come sin planificar" | Argentina/Uruguai (INFERÊNCIA: termo "viandas") | Alimentação / organização | Quem leva marmita / cozinha para a semana | Comer sem planejar | NÃO CONFIRMADO | Marice Gisela Castillo (Hotmart) | NÃO CONFIRMADO | NÃO CONFIRMADO | hotmart.com/es/marketplace/productos/menu-saludable-semanal-y-60-viandas-practicas/V104946959R | Menu semanal + receitas | Baixa |

### Oferta 1 — Mi Cocina Antiinflamatoria
- **Produto:** recetario em 4 livros PDF, "más de 2.500 recetas antiinflamatorias". Nicho: alimentação saudável; subnicho: dieta antiinflamatória. Formato: PDF.
- **Avatar (INFERÊNCIA):** adulto que se sente "inchado", pesado, com desconforto digestivo ou que recebeu recomendação de "comer melhor".
- **Dor:** desconforto, cansaço, não saber o que comer. **Desejo:** sentir-se leve, comer "o certo" sem dieta restritiva. **Mecanismo:** biblioteca gigante de receitas + bônus.
- **Preço (CONFIRMADO no texto indexado):** "$9.90", âncora "$79.90 USD", "pago único" em Hotmart, "acceso inmediato", "última oportunidad a este precio".
- **Bônus (CONFIRMADO):** 8 bônus "valorados en $53 USD", incluídos sem custo. Nomes individuais: NÃO CONFIRMADO.
- **Garantia (CONFIRMADO):** 7 dias. Termos completos: NÃO CONFIRMADO.
- **Funil:** página → checkout Hotmart (CONFIRMADO). Order bump/upsell: NÃO CONFIRMADO.
- **Repetição de mercado (INFERÊNCIA de demanda):** páginas concorrentes no mesmo nicho e formato — micocinanatural.online, librodietaantiinflamatoria.top ("Recetas para la dieta antiinflamatoria PDF"), recetasininflamacion.com (garantia de 7 dias). Quatro operações independentes com o mesmo mecanismo indicam nicho validado.
- **Fontes:** [recetaantiinflamatoria.online](https://recetaantiinflamatoria.online/) · [micocinanatural.online](https://micocinanatural.online/) · [librodietaantiinflamatoria.top](https://librodietaantiinflamatoria.top/) · [recetasininflamacion.com](https://recetasininflamacion.com/)

### Oferta 2 — 1000 Actividades (Digital KIDS)
- **Produto:** PDF com +1.000 páginas de atividades infantis. Subnicho: atividades imprimíveis para crianças.
- **Preço (CONFIRMADO):** de US$24 por US$12, "el cobro se realizará en tu moneda local automáticamente", promoção "por terminar".
- **Bônus (CONFIRMADO):** cuadernillos de vocales, números e corpo humano, pack de animais, "Súper Bono #5" mega pack para colorir e contos.
- **Garantia (CONFIRMADO):** 7 dias, 100% sem perguntas.
- **Repetição de mercado:** educacionkids.com (US$10, âncora US$39, 4 bônus, 7 dias), la-vita-felice.com/autismoactividades (US$9,99, âncora US$39,99), MegaPack Hotmart (+1000 atividades), kit-imprimible.lovable.app ("Vacaciones sin aburrimiento").
- **Fontes:** [mil-actividades.web.app](https://mil-actividades.web.app/) · [educacionkids.com](https://educacionkids.com/) · [la-vita-felice.com/autismoactividades](https://la-vita-felice.com/autismoactividades/) · [Hotmart MegaPack](https://hotmart.com/es/marketplace/productos/hagsxd-megapack-de-educacion-para-ninos-1000-actividades-y-recursos-para-ninos-xirte/K96577600T) · [kit-imprimible.lovable.app](https://kit-imprimible.lovable.app/)

### Oferta 3 — Packs de prompts de IA para empreendedoras
- **Produto:** Creative Queen AI Prompts — +100 prompts para empreendedoras; "acceso inmediato"; preço "Aproximadamente $9 USD" com conversão de moeda (CONFIRMADO no texto indexado).
- **Concorrência no mesmo formato:** "100 Prompts de IA para Emprendedores - Kit Emprende" US$9,90 (checkout Hotmart); ebook "200 prompts para ChatGPT" US$9,99 em Hotmart com garantia de 7 dias (matéria do TecnologíaGeek); pack Growth Marketing US$14 (porcontar.com); Banco de Prompts Alpacka (preço inconsistente na página).
- **Fontes:** [anmaestudioweb.com](https://anmaestudioweb.com/creative-queen-ai-prompts-emprendedoras/) · [Kit Emprende](https://pay.hotmart.com/P105378331L) · [TecnologíaGeek](https://tecnologiageek.com/prompts-para-chatgpt-ebook-200-hotmart/) · [porcontar.com](https://porcontar.com/landing-prompts-de-inteligencia-artificial/) · [alpackaai.xyz](https://www.alpackaai.xyz/bank-prompts)

### Oferta 4 — Planilhas de finanças pessoais
- **Produto:** Plantilla Premium de Presupuesto y Gastos Mensual (Excel + Google Sheets) — US$9 (CONFIRMADO no checkout). Plantilla de Excel para finanzas personales — US$4 (CONFIRMADO). Plantilla financiera 360 (regra 70/20/10, dívidas) — preço NÃO CONFIRMADO.
- **Fontes:** [Plantilla Premium](https://pay.hotmart.com/G82036746F) · [Plantilla US$4](https://pay.hotmart.com/A97375397G) · [Plantilla financiera 360](https://hotmart.com/es/marketplace/productos/plantilla-financiera-360/U102836859G) · [Mega Pack Excel](https://hotmart.com/es/marketplace/productos/mega-pack-de-plantillas-de-excel-para-negocios-y-finanzas-personales/J98263009R)

### Oferta 5 — 7 Días de Menús + 60 Viandas: "Come sin planificar"
- **Produto (CONFIRMADO no título/descrição):** menu de 7 dias + 60 receitas de marmitas "listas para hacer, comer, congelar", listas por seção do supermercado e tabelas de congelamento. Preço: NÃO CONFIRMADO.
- **Concorrência:** Planificador de Comidas (PDF com lista de compras), Plantilla Planificadora de comidas semanales ("descarga inmediata"), Plan de Comidas para 30 Días — todos em Hotmart.
- **Fontes:** [Hotmart — 7 días de menús + 60 viandas](https://hotmart.com/es/marketplace/productos/menu-saludable-semanal-y-60-viandas-practicas/V104946959R) · [Planificador de comidas](https://hotmart.com/es/marketplace/productos/hagsxd-planificador-de-comidas-szhiv/O103061153F) · [Plantilla planificadora](https://hotmart.com/es/marketplace/productos/plantilla-planificadora-de-comidas-semanales/Y99745569K)

---

## 3. Score das 5 ofertas (0–10 por critério; não científico)

| Critério | 1 Antiinflam. | 2 Atividades | 3 Prompts | 4 Planilhas | 5 Menús/viandas |
|---|---|---|---|---|---|
| Evidência pública de operação ativa | 6 | 6 | 5 | 4 | 4 |
| Longevidade (não observável) | 3 | 3 | 3 | 3 | 3 |
| Volume de criativos (não observável) | 3 | 3 | 3 | 3 | 3 |
| Variedade de criativos (não observável) | 3 | 3 | 3 | 3 | 3 |
| Clareza do problema | 9 | 8 | 6 | 8 | 8 |
| Clareza da promessa | 8 | 8 | 6 | 7 | 9 |
| Compra por impulso | 9 | 9 | 7 | 6 | 7 |
| Simplicidade | 8 | 9 | 8 | 7 | 9 |
| Facilidade de produção | 8 | 3 (1.000 páginas ilustradas) | 9 | 8 | 9 |
| Facilidade de entrega | 10 | 10 | 10 | 9 | 10 |
| Potencial LATAM | 9 | 9 | 7 | 7 | 7 |
| Potencial Meta Ads | 8 (cuidado com política de saúde) | 9 | 6 | 6 | 7 |
| Potencial de order bump | 9 | 8 | 6 | 6 | 8 |
| Potencial de upsell | 8 | 7 | 6 | 6 | 7 |
| Facilidade de diferenciação | 9 | 5 | 4 | 5 | 7 |
| Criável dentro deste ambiente | 10 | 3 | 10 | 9 | 10 |
| **Soma (/160)** | **120** | **103** | **99** | **97** | **111** |
| **OPPORTUNITY SCORE /100** | **75** | **64** | **62** | **61** | **69** |

Os três critérios de anúncios receberam nota neutra (3) para todas, porque não foi possível observá-los.

---

## 4. Oferta vencedora: #1 Mi Cocina Antiinflamatoria (como referência de mecanismo)

**Por que venceu**
- Maior repetição de mercado observada: 4 operações independentes vendendo o mesmo desejo no mesmo formato (PDF) e faixa de preço (≈US$10). INFERÊNCIA: nicho validado.
- Ticket e estrutura confirmados no texto da página: US$9,90, âncora US$79,90, 8 bônus "valorados en $53", 7 dias de garantia, Hotmart, pagamento único.
- Tudo é produzível aqui: texto, receitas, cardápios, listas, planilhas.
- Desejo universal no LATAM e muito apto a order bumps (bebidas, sobremesas, marmitas, planejador) e upsell (mais semanas, versão família).

**Dor comercial:** sentir-se pesado/inchado e cansado + não saber o que comer. **Desejo:** sentir-se leve e "comer certo" sem dieta.

**Mecanismo que merece ser modelado:** "solução de saúde embalada como cozinha" — vende alimentação como alívio de um mal-estar difuso, com preço de impulso, PDF de entrega imediata e pilha de bônus.

**O que NÃO copiar:** nome, marca, domínio, "2.500 recetas", divisão em 4 livros, design, textos, bônus, fotos e depoimentos.

**O que pode ser melhorado (diferenciação):**
1. Quantidade → **plano**. 2.500 receitas geram paralisia; ninguém cozinha 2.500 receitas. A nova oferta vende "saber o que comer amanhã".
2. Integrar o ângulo da oferta #5 ("comer sem planejar"): cardápio dia a dia + lista de compras + preparo em lote.
3. Ingredientes de mercado latino e econômicos (não superalimentos caros), com glossário por país.
4. Promessa responsável (sem cura, sem números de quilos) — mais segura para Meta Ads e para reembolsos.

## 5. Extração do mecanismo

| | |
|---|---|
| **Vende na superfície** | "Milhares de receitas antiinflamatórias em PDF" |
| **Vende de verdade** | "Parar de se sentir pesado(a) sem fazer dieta, e parar de pensar todo dia no que comer" |
| Dor funcional | Não saber o que cozinhar; improvisar com pão, fast food e ultraprocessados |
| Dor emocional | Culpa, frustração de "começar segunda-feira" e não conseguir; sentir o corpo pesado |
| Desejo | Leveza, energia, controle sobre a própria alimentação |
| Resultado | Comida caseira, simples e saudável pronta na geladeira |
| Problema invisível | Falta de **planejamento**, não de informação nem de receitas |
| Medo | Mais uma dieta impossível, cara e com ingredientes que não encontra |
| Objeção | "Não tenho tempo", "é caro", "minha família não vai comer" |
| Ganho rápido | Saber o cardápio de amanhã e ir ao mercado com lista hoje |
| Motivo de compra | Preço de um lanche, acesso imediato, promessa clara |
| Gatilho de impulso | US$10, pagamento único, bônus, garantia de 7 dias |

**Mecanismo replicável:** *Embalar um desejo de saúde em um sistema de cozinha concreto e de baixo esforço, a preço de impulso, com bônus que eliminam objeções (tempo, dinheiro, motivação).* Aplicação original: em vez de biblioteca gigante, um **plano de 21 dias com "Cocina 2 veces, come 7 días"**.
