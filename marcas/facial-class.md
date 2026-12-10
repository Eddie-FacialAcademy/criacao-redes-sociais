# Facial Class

Assinatura de HOF da Facial Academy (estética da face e injetáveis, para profissionais de saúde estética), também a marca do app de aulas. Use nos posts da Facial Class; a marca-mãe é a Facial Academy.

As cores são as mesmas do DS da Facial Academy; muda o logo.

Tema padrão do DS: escuro. O claro existe com os mesmos papéis de cor.

## Cores

As 7 institucionais são a base; nada sai desta paleta.

| Nome | Hex | Papel | Tema |
|---|---|---|---|
| Roxo (predominante) | #644389 | marca, início de degradê, logo no claro | os dois |
| Lilás | #A289D7 | destaque, links, eyebrow | escuro |
| Dourado claro | #FFE4A4 | bônus, selos, diferencial (preenchimento) | os dois |
| Rosa claro | #FFB1BD | detalhes quentes, aspas, âncora de preço (preenchimento) | os dois |
| Pêssego | #FFCA9B | calor em degradês de fundo | os dois |
| Branco | #FFFFFF | logo e texto claro; não é fundo | escuro |
| Preto | #000000 | logo em 1 cor e base de sombra; não é fundo | os dois |
| Fundo | #0A070E | fundo principal (quase-preto) | escuro |
| Fundo 2 | #130D1A | faixas alternadas | escuro |
| Cartão | #1B1225 | cartões e blocos | escuro |
| Texto | #F9F8FD | títulos e corpo | escuro |
| Texto de apoio | #C2BAD0 | secundário, lead | escuro |
| Lilás suave | #B39EDE | texto leve sobre escuro | escuro |
| Aviso legal | #826DAD | rodapé, aviso legal | escuro |
| Roxo profundo | #3A274F | fim de degradê | os dois |
| Roxo brilhante | #7C5EA7 | botão de ação (CTA) | escuro |
| Fundo | #FAFAFA | fundo principal (off-white) | claro |
| Fundo 2 | #F5F1FB | faixas alternadas | claro |
| Cartão | #FAF7FE | cartões e blocos | claro |
| Texto | #241733 | títulos e corpo | claro |
| Texto de apoio | #6B5C87 | secundário e aviso legal | claro |
| Destaque | #644389 | links, eyebrow, CTA | claro |
| Dourado como texto | #7A5A0E | dourado quando vira texto | claro |
| Rosa como texto | #B04A5E | rosa quando vira texto | claro |

## Degradês

Só cores da marca, em malhas (radiais com vários pontos) e lineares.

- Botão de ação, escuro: `linear-gradient(120deg,#7C5EA7,#7354A7)` com texto `#fff`.
- Botão de ação, claro: `linear-gradient(120deg,#644389,#3A274F)` com texto `#fff`.
- Primário (fundo): `linear-gradient(120deg,#644389,#3A274F)`
- Espectro (fundo): `linear-gradient(110deg,#3A274F,#644389 28%,#A289D7 54%,#FFB1BD 80%,#FFCA9B)`
- Malha (fundo escuro): `radial-gradient(at 18% 22%,rgba(162,137,215,.55) 0,transparent 45%),radial-gradient(at 78% 18%,rgba(255,177,189,.30) 0,transparent 42%),radial-gradient(at 68% 78%,rgba(100,67,137,.70) 0,transparent 50%),radial-gradient(at 30% 92%,rgba(255,202,155,.22) 0,transparent 46%),#0A070E`
- Luz de topo (fundo escuro): `radial-gradient(at 50% -15%,rgba(162,137,215,.55) 0,transparent 62%),#0A070E`

Onde pode: botão de ação (os dois primeiros) e fundo (os outros). O showcase do DS tem uma biblioteca maior de degradês nomeados (escuros e claros); só os acima têm CSS pronto no pacote.
Título grande e número: não definido no DS (ver `regras-visuais.md`).
Onde não pode: cônico, blob ou halo; cor fora da paleta.

## Tipografia

- Família: Silka. Reserva: Poppins, depois a fonte do sistema.
- Pesos do DS: 300, 400, 500, 600, 700.
- Títulos: peso 500. Título principal com tracking -0.025em; título de seção -0.02em.
- Eyebrow (rótulo acima do título): peso 600, caixa alta, tracking 0.18em, na cor de destaque (lilás no escuro).
- Lead: peso 300, cor de apoio. Corpo: peso 300, mínimo 16 px.
- Número e preço: peso 700, algarismos tabulares.
- Palavra realçada no título: cor de destaque.
- Aviso legal: peso 300, cor de aviso legal.
- Cartão de compartilhamento das aulas (1200 x 630): eyebrow "AULA N" em `#FFE4A4`, peso 600, caixa alta, tracking .18em; título peso 400, de 64 px até no mínimo 44 px; professor em pílula `#FFB1BD` com texto `#241733`; arte de fundo com os 55% da esquerda livres, só com o degradê da marca.

## Logo

- Arquivos oficiais do DS (no kit, só os da Facial Academy, em `logos/`; os outros, peça o SVG a quem cuida da marca): `facialclass-logo-horizontal.svg`, `facialclass-logo-vertical.svg`, `facialclass-logo-tipografia.svg`, `facialclass-logo-icone.svg`. O cartão de compartilhamento das aulas usa `facialclass-logo-hor.svg`.
- Branco `#FFFFFF` sobre fundo escuro; roxo `#644389` sobre fundo claro; preto `#000000` para 1 cor ou impressão.
- Respiro: espaço livre ao redor maior ou igual à altura do ícone.
- Tamanho mínimo: ícone 24 px; horizontal 120 px de largura.
- Proibido: recolorir fora de branco, preto e roxo; distorcer, rotacionar, inclinar ou pôr sombra; usar a versão branca sobre fundo claro.

## Contraste

Medido no showcase do DS (AA: texto 4.5:1, botão contra o fundo 3:1).

| Par | Escuro | Claro |
|---|---|---|
| Texto no fundo | 18.9:1 | 16.2:1 |
| Texto de apoio (no cartão no escuro, no fundo no claro) | 9.7:1 | 5.7:1 |
| Destaque/link no fundo (lilás no escuro, roxo no claro) | 6.8:1 | 7.4:1 |
| Dourado no fundo (no claro, a versão de texto) | 16.1:1 | 6.1:1 |
| Rosa como texto | não definido no DS | 5.0:1 |
| Branco no botão | 5.2:1 | 7.8:1 |
| Botão contra o fundo | 3.4:1 | 7.4:1 |
| Aviso legal no rodapé | 4.5:1 | não definido no DS |

## Tom e palavras

- Domínio: Harmonização Facial, estética da face e injetáveis.
- Vocabulário da marca: toxina botulínica, preenchimento, ácido hialurônico, bioestimulador, fios, rinomodelação, lábios, terço médio, anatomia (planos e vasos), zonas de risco, intercorrência vascular, hialuronidase, ponto de injeção.
- Prefira "injetar" a "aplicar".
- Na Pós-Graduação, escreva "Harmonização Facial" por extenso, nunca "HOF".
- Nome por extenso: Facial Class (o produto) e Facial Academy (a marca-mãe).
- Voz: técnica, direta, confiante, precisa, anti-improviso.

## Não fazer

- Cor fora das 7 institucionais.
- Texto dourado claro no tema claro (use `#7A5A0E`).
- Degradê cônico, blob ou halo.
- Emoji como ícone.
- Fundo em branco puro ou preto puro (use `#FAFAFA` e `#0A070E`).
- Logo recolorido, distorcido, com sombra ou branco sobre fundo claro.
- Sem o símbolo "e comercial" (escreva "e"), sem travessão, sem hipérbole, sem "happy talk".
- Não comparar arquétipos de profissional nem misturar vocabulário de outra marca.
