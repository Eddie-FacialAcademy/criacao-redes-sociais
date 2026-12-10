# HArmonyCa Performance

Curso de performance clínica com o HArmonyCa, injetável híbrido de ácido hialurônico e hidroxiapatita de cálcio (CaHA), no ecossistema Facial Academy. Use nos posts do HArmonyCa Performance. A paleta sai do degradê do medidor do logo: azul céu, violeta e coral.

Tema padrão do DS: escuro. O claro existe com os mesmos papéis de cor.

## Cores

| Nome | Hex | Papel | Tema |
|---|---|---|---|
| Violeta (predominante) | #7E63C9 | marca e acentos, centro do medidor | os dois |
| Violeta luz | #A18FE3 | destaque, links e eyebrow sobre escuro | escuro |
| Azul céu | #3BA7E3 | início da escala do medidor | os dois |
| Coral | #D96155 | pico de performance do medidor | os dois |
| Navy | #16193C | texto do logo, botão e texto no claro | claro |
| Gelo | #F5FAFC | branco da marca; texto do logo e texto principal no escuro | escuro |
| Dourado claro | #FFE4A4 | selos, bônus, destaques (preenchimento) | os dois |
| Rosa claro | #FFB1BD | detalhes quentes (preenchimento) | os dois |
| Pêssego | #FFCA9B | calor em degradês de fundo | os dois |
| Fundo | #0A0C1B | fundo principal (quase-preto) | escuro |
| Fundo 2 | #10132A | faixas alternadas | escuro |
| Cartão | #171A38 | cartões e blocos | escuro |
| Texto de apoio | #BCC6DC | secundário, lead | escuro |
| Azulado suave | #BFB3EE | texto leve sobre escuro | escuro |
| Aviso legal | #7E88AD | rodapé, aviso legal | escuro |
| Violeta profundo | #232755 | fim de degradê | os dois |
| Botão de ação | #6F56C6 | início do degradê do CTA | escuro |
| Azul médio | #2A76AD | fim do degradê do CTA | escuro |
| Azul luz | #5FBBF0 | dados e apoio frio sobre escuro | escuro |
| Coral luz | #E8837A | destaques quentes sobre escuro | escuro |
| Fundo | #FAFAFA | fundo principal (off-white) | claro |
| Fundo 2 | #F2F4FB | faixas alternadas | claro |
| Cartão | #F8F9FD | cartões e blocos | claro |
| Texto de apoio | #525C7E | secundário e aviso legal | claro |
| Violeta de destaque | #5B44AD | destaque e links | claro |
| Azul sobre claro | #1F6FA8 | texto e acento frio | claro |
| Coral sobre claro | #B0453A | destaques quentes | claro |
| Dourado como texto | #7A5A0E | dourado quando vira texto | claro |
| Rosa como texto | #B04A5E | rosa quando vira texto | claro |

## Degradês

Só cores da marca, em malhas e lineares.

- Degradê do medidor (assinatura da marca, o ponteiro subindo do azul ao coral): `linear-gradient(80deg,#3BA7E3 0%,#7E63C9 50%,#D96155 100%)`
- Botão de ação, escuro: `linear-gradient(120deg,#6F56C6,#2A76AD)` com texto `#fff`.
- Botão de ação, claro: `linear-gradient(120deg,#16193C,#5B44AD)` com texto `#fff`.
- Primário (fundo): `linear-gradient(120deg,#16193C,#5B44AD)`
- Espectro (fundo): `linear-gradient(110deg,#232755,#7E63C9 28%,#A18FE3 54%,#FFB1BD 80%,#FFCA9B)`
- Malha (fundo escuro): `radial-gradient(at 18% 22%,rgba(161,143,227,.55) 0,transparent 45%),radial-gradient(at 78% 18%,rgba(255,177,189,.30) 0,transparent 42%),radial-gradient(at 68% 78%,rgba(126,99,201,.70) 0,transparent 50%),radial-gradient(at 30% 92%,rgba(255,202,155,.22) 0,transparent 46%),#0A0C1B`
- Luz de topo (fundo escuro): `radial-gradient(at 50% -15%,rgba(161,143,227,.55) 0,transparent 62%),#0A0C1B`

Onde pode: botão de ação (os dois do botão) e fundo (primário, espectro, malha, luz de topo). O degradê do medidor é a assinatura; o DS não diz em que peça ele entra fora do logo.
Título grande e número: não definido no DS.
Onde não pode: cônico, blob ou halo; cor fora da paleta.

## Tipografia

- Família: Silka. Reserva: Poppins, depois a fonte do sistema.
- Pesos: títulos 500, eyebrow 600, numeral 700, corpo 300.
- Título principal com tracking -0.025em; título de seção -0.02em.
- Eyebrow: peso 600, caixa alta, tracking 0.18em, na cor de destaque (violeta luz no escuro).
- Lead: peso 300, cor de apoio. Corpo: peso 300, mínimo 16 px.
- Número: peso 700, algarismos tabulares.
- Palavra realçada no título: cor de destaque.

## Logo

- Arquivos oficiais do DS (no kit, só os da Facial Academy, em `logos/`; os outros, peça o SVG a quem cuida da marca): `harmonyca-performance-logo-horizontal.svg`, `harmonyca-performance-logo-monocromatico.svg`, `harmonyca-performance-logo-icone.svg`.
- Wordmark com o medidor (arco e pontos) em degradê fixo azul, violeta e coral. Não existe versão vertical.
- Texto do logo: gelo `#F5FAFC` sobre escuro; navy `#16193C` sobre claro. Medidor: degradê oficial.
- Respiro: espaço livre ao redor maior ou igual à altura do ícone.
- Tamanho mínimo: ícone 28 px; horizontal 90 px de largura.
- Proibido: recolorir o texto ou o degradê do medidor; distorcer, rotacionar, inclinar ou pôr sombra; versão branca sobre fundo claro.

## Contraste

Medido no showcase do DS (AA: texto 4.5:1, botão contra o fundo 3:1).

| Par | Escuro | Claro |
|---|---|---|
| Texto no fundo | 18.5:1 | 16.2:1 |
| Texto de apoio (no cartão no escuro, no fundo no claro) | 9.9:1 | 6.3:1 |
| Link no fundo (violeta luz no escuro, violeta no claro) | 7.0:1 | 7.0:1 |
| Dourado no fundo (no claro, a versão de texto) | 15.6:1 | 6.1:1 |
| Rosa como texto | não definido no DS | 5.0:1 |
| Branco no botão | 4.9:1 | 7.3:1 |
| Botão contra o fundo | 3.5:1 | 7.0:1 |
| Aviso legal no rodapé | 5.6:1 | não definido no DS |

## Tom e palavras

- Domínio: performance clínica com o HArmonyCa, do produto ao resultado (indicação, planejamento e aplicação com método).
- Vocabulário: híbrido, ácido hialurônico (HA), CaHA, bioestimulação, colágeno, sustentação, indicação, avaliação do caso, plano de aplicação, região e profundidade, vetores, caso, lista de casos, acompanhamento, retorno, resultados em duas fases.
- Fora do escopo: currículo amplo de HOF, toxina ou outros produtos (marcas Class); vendas e gestão (Facial Scale); fotografia clínica (Fotografia na HOF).
- Menção ao ecossistema: só "curso do ecossistema Facial Academy".
- Voz: técnica, direta, confiante, precisa.

## Não fazer

- Cor fora das institucionais (violeta, azul, coral, navy e apoio).
- Recolorir o logo ou o medidor; criar versão vertical.
- Texto dourado claro no tema claro (use `#7A5A0E`).
- Fundo em branco puro ou preto puro (use `#FAFAFA` e `#0A0C1B`).
- Degradê cônico, blob ou halo. Emoji como ícone.
- Sem o símbolo "e comercial" (escreva "e"), sem travessão, sem hipérbole, sem "happy talk".
- Não comparar arquétipos de profissional nem misturar vocabulário de outra marca.
