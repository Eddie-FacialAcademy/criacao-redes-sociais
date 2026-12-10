# Expert em Lábios 2026

Curso expert de preenchimento labial da Facial Class, edição 2026, no ecossistema Facial Academy. Use nos posts do Expert em Lábios. A paleta sai do degradê do numeral 26 do logo: azul gelo e azul.

Tema padrão do DS: escuro. O claro existe com os mesmos papéis de cor.

## Cores

| Nome | Hex | Papel | Tema |
|---|---|---|---|
| Azul (predominante) | #6B99E6 | marca e acentos; logo no claro | os dois |
| Azul gelo | #B3E3FB | botão de ação, destaques, links e eyebrow | escuro |
| Navy | #0F1730 | texto sobre o botão de gelo, fundos profundos | escuro |
| Dourado claro | #FFE4A4 | selos, bônus, destaques de apoio (preenchimento) | os dois |
| Rosa claro | #FFB1BD | citações, detalhes quentes (preenchimento) | os dois |
| Pêssego | #FFCA9B | calor em degradês de fundo | os dois |
| Branco | #FFFFFF | branco do logo (versão para fundo escuro) | escuro |
| Fundo | #0A0E1D | fundo principal (quase-preto) | escuro |
| Fundo 2 | #10152B | faixas alternadas | escuro |
| Cartão | #171D38 | cartões e blocos | escuro |
| Texto | #F7FAFE | títulos e corpo | escuro |
| Texto de apoio | #BFC9E0 | secundário, lead | escuro |
| Gelo suave | #D5EEFC | texto leve sobre escuro | escuro |
| Aviso legal | #7D89B0 | rodapé, aviso legal | escuro |
| Azul claro | #9CD4F5 | cursor sobre o botão de gelo | escuro |
| Azul profundo | #16306F | cursor sobre o botão no claro, fundos | os dois |
| Fundo | #FAFAFA | fundo principal (off-white) | claro |
| Fundo 2 | #F2F5FB | faixas alternadas | claro |
| Cartão | #F7F9FD | cartões e blocos | claro |
| Texto | #131A33 | títulos e corpo | claro |
| Texto de apoio | #4F5A7D | secundário e aviso legal | claro |
| Azul texto | #2C4FA3 | destaque e links | claro |
| Azul do botão | #1D3E8F | início do degradê do botão | claro |
| Dourado como texto | #7A5A0E | dourado quando vira texto | claro |
| Rosa como texto | #B04A5E | rosa quando vira texto | claro |

## Degradês

Só cores da marca, em malhas e lineares.

- Degradê do 26 (assinatura da marca, gelo para azul): `linear-gradient(100deg,#B3E3FB,#6B99E6)`
- Botão de ação, escuro: `linear-gradient(120deg,#B3E3FB,#6B99E6)` com texto `#0F1730`.
- Botão de ação, claro: `linear-gradient(120deg,#1D3E8F,#2C4FA3)` com texto `#fff`.
- Primário (fundo): `linear-gradient(120deg,#1D3E8F,#2C4FA3)`
- Espectro (fundo): `linear-gradient(110deg,#16306F,#6B99E6 28%,#B3E3FB 54%,#FFB1BD 80%,#FFCA9B)`
- Malha (fundo escuro): `radial-gradient(at 18% 22%,rgba(179,227,251,.55) 0,transparent 45%),radial-gradient(at 78% 18%,rgba(255,177,189,.30) 0,transparent 42%),radial-gradient(at 68% 78%,rgba(44,79,163,.70) 0,transparent 50%),radial-gradient(at 30% 92%,rgba(255,202,155,.22) 0,transparent 46%),#0A0E1D`
- Luz de topo (fundo escuro): `radial-gradient(at 50% -15%,rgba(179,227,251,.55) 0,transparent 62%),#0A0E1D`

Onde pode: botão de ação (os dois do botão) e fundo (primário, espectro, malha, luz de topo). O degradê do 26 é a assinatura da marca; o DS não diz em que peça ele entra fora do logo e do botão.
Título grande e número: não definido no DS.
Onde não pode: cônico, blob ou halo; cor fora da paleta.

## Tipografia

- Família: Silka. Reserva: Poppins, depois a fonte do sistema.
- Pesos do DS: 300 a 700. Títulos 500.
- Título principal com tracking -0.025em; título de seção -0.02em.
- Eyebrow: peso 600, caixa alta, tracking 0.18em, na cor de destaque (gelo no escuro, azul texto no claro).
- Lead: peso 300, cor de apoio. Corpo: peso 300, mínimo 16 px.
- Número: peso 700, algarismos tabulares.
- Palavra realçada no título: cor de destaque.

## Logo

- Arquivos oficiais do DS (no kit, só os da Facial Academy, em `logos/`; os outros, peça o SVG a quem cuida da marca): `expert-em-labios-logo-fundo-escuro.svg` (texto branco, 26 em degradê) e `expert-em-labios-logo-fundo-claro.svg` (texto azul, 26 em branco).
- Só essas duas versões, com as cores fixas do arquivo: não existe versão monocromática, ícone ou vertical, nem o logo da Facial Class junto.
- Respiro: o DS pede espaço livre ao redor maior ou igual à "altura do ícone", mas a marca não tem ícone.
- Tamanho mínimo: 160 px de largura.
- Proibido: recolorir (use a versão certa para cada fundo); distorcer, rotacionar, inclinar ou pôr sombra; versão branca sobre fundo claro.

## Contraste

Medido no showcase do DS (AA: texto 4.5:1, botão contra o fundo 3:1).

| Par | Escuro | Claro |
|---|---|---|
| Texto no fundo | 18.3:1 | 16.4:1 |
| Texto de apoio (no cartão no escuro, no fundo no claro) | 10.0:1 | 6.5:1 |
| Link no fundo (gelo no escuro, azul no claro) | 14.0:1 | 7.3:1 |
| Dourado no fundo (no claro, a versão de texto) | 15.4:1 | 6.1:1 |
| Rosa como texto | não definido no DS | 5.0:1 |
| Texto no botão | 5.7:1 | 7.4:1 |
| Botão contra o fundo | 6.7:1 | 7.3:1 |
| Aviso legal no rodapé | 5.6:1 | não definido no DS |

O README dá outros números para o botão de gelo no escuro: tinta navy 12.9:1 e botão contra o fundo 14:1.

## Tom e palavras

- Domínio: preenchimento labial de nível expert (avaliação, técnica, naturalidade).
- Vocabulário: lábios, preenchimento labial, anatomia labial, avaliação, proporção, agulha e cânula, naturalidade, volume, correção, caso, caso complexo, lista de casos, técnica, turma 2026.
- Fora do escopo: currículo amplo de HOF, toxina ou outros produtos (marcas Class); vendas e gestão (Facial Scale); fotografia clínica (Fotografia na HOF).
- Menções ao ecossistema: só "curso da Facial Class" e "ecossistema Facial Academy".
- Voz: técnica, direta, confiante, precisa.

## Não fazer

- Cor fora das institucionais (gelo, azul, navy e apoio).
- Recolorir o logo ou criar versão que não existe (mono, ícone, vertical).
- Texto dourado claro no tema claro (use `#7A5A0E`).
- Degradê cônico, blob ou halo. Emoji como ícone.
- Fundo em branco puro ou preto puro (use `#FAFAFA` e `#0A0E1D`).
- Sem o símbolo "e comercial" (escreva "e"), sem travessão, sem hipérbole, sem "happy talk".
- Não comparar arquétipos de profissional nem misturar vocabulário de outra marca.
