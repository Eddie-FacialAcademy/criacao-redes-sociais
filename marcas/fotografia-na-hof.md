# Fotografia na HOF

Fotografia clínica para profissionais de harmonização orofacial: registrar, padronizar e organizar o antes e depois. Marca do ecossistema Facial Academy; use nos posts da Fotografia na HOF. A paleta sai do degradê do diafragma do logo.

Tema padrão do DS: escuro. O claro existe com os mesmos papéis de cor.

## Cores

| Nome | Hex | Papel | Tema |
|---|---|---|---|
| Violeta (predominante) | #7A1AD6 | marca e CTA; destaque e links no claro | os dois |
| Lavanda | #C286FF | destaques, links e eyebrow sobre escuro | escuro |
| Azul profundo | #204A8A | segunda cor de marca, profundidade; fim do botão no claro | os dois |
| Dourado claro | #FFE4A4 | selos, bônus, destaques (preenchimento) | os dois |
| Rosa claro | #FFB1BD | detalhes quentes (preenchimento) | os dois |
| Pêssego | #FFCA9B | calor em degradês de fundo | os dois |
| Gelo | #F3F3F3 | branco da marca; texto do logo no escuro | escuro |
| Preto | #101010 | preto da marca; texto do logo no claro | claro |
| Fundo | #0A0A14 | fundo principal (quase-preto) | escuro |
| Fundo 2 | #121022 | faixas alternadas | escuro |
| Cartão | #1A1732 | cartões e blocos | escuro |
| Texto | #F8F8FD | títulos e corpo | escuro |
| Texto de apoio | #C4BFD9 | secundário, lead | escuro |
| Lavanda suave | #D4B3FF | texto leve sobre escuro | escuro |
| Aviso legal | #8880B5 | rodapé, aviso legal | escuro |
| Violeta profundo | #341060 | fim de degradê | os dois |
| Violeta brilhante | #8B33E3 | cursor sobre botão e link | os dois |
| Botão de ação | #8C35E3 | início do degradê do CTA | escuro |
| Azul do botão | #3267B6 | fim do degradê do CTA | escuro |
| Azul luz | #7FA9EA | dados e detalhes de apoio sobre escuro | escuro |
| Fundo | #FAFAFA | fundo principal (off-white) | claro |
| Fundo 2 | #F4F2FC | faixas alternadas | claro |
| Cartão | #F9F8FE | cartões e blocos | claro |
| Texto | #1A1533 | títulos e corpo | claro |
| Texto de apoio | #5F5A82 | secundário e aviso legal | claro |
| Dourado como texto | #7A5A0E | dourado quando vira texto | claro |
| Rosa como texto | #B04A5E | rosa quando vira texto | claro |

## Degradês

Só cores da marca, em malhas e lineares.

- Degradê do diafragma (assinatura da marca, a luz atravessando o diafragma): `linear-gradient(225deg,#204A8A 0%,#7A1AD6 50%,#C286FF 100%)`
- Botão de ação, escuro: `linear-gradient(120deg,#8C35E3,#3267B6)` com texto `#fff`.
- Botão de ação, claro: `linear-gradient(120deg,#7A1AD6,#204A8A)` com texto `#fff`.
- Primário (fundo): `linear-gradient(120deg,#7A1AD6,#204A8A)`
- Espectro (fundo): `linear-gradient(110deg,#341060,#7A1AD6 28%,#C286FF 54%,#FFB1BD 80%,#FFCA9B)`
- Malha (fundo escuro): `radial-gradient(at 18% 22%,rgba(194,134,255,.55) 0,transparent 45%),radial-gradient(at 78% 18%,rgba(255,177,189,.30) 0,transparent 42%),radial-gradient(at 68% 78%,rgba(122,26,214,.70) 0,transparent 50%),radial-gradient(at 30% 92%,rgba(255,202,155,.22) 0,transparent 46%),#0A0A14`
- Luz de topo (fundo escuro): `radial-gradient(at 50% -15%,rgba(194,134,255,.55) 0,transparent 62%),#0A0A14`

Onde pode: botão de ação (os dois do botão) e fundo (primário, espectro, malha, luz de topo). O degradê do diafragma é a assinatura; o DS não diz em que peça ele entra fora do logo.
Título grande e número: não definido no DS.
Onde não pode: cônico, blob ou halo; cor fora da paleta.

## Tipografia

- Família: Silka. Reserva: Poppins, depois a fonte do sistema.
- Pesos: títulos 500, eyebrow 600, numeral 700, corpo 300.
- Título principal com tracking -0.025em; título de seção -0.02em.
- Eyebrow: peso 600, caixa alta, tracking 0.18em, na cor de destaque (lavanda no escuro).
- Lead: peso 300, cor de apoio. Corpo: peso 300, mínimo 16 px.
- Número: peso 700, algarismos tabulares.
- Palavra realçada no título: cor de destaque.

## Logo

- Arquivos oficiais do DS (no kit, só os da Facial Academy, em `logos/`; os outros, peça o SVG a quem cuida da marca): `fotografia-na-hof-logo-horizontal.svg`, `fotografia-na-hof-logo-monocromatico.svg`, `fotografia-na-hof-logo-icone.svg`.
- O "o" de hof é um diafragma com degradê fixo (azul, violeta e lavanda). Não existe versão vertical nem tipografia sem o diafragma.
- Texto do logo: gelo `#F3F3F3` sobre escuro; preto `#101010` sobre claro. Ícone: degradê oficial.
- Respiro: espaço livre ao redor maior ou igual à altura do ícone.
- Tamanho mínimo: ícone 24 px; horizontal 180 px de largura.
- Proibido: recolorir o texto ou o degradê do diafragma; distorcer, rotacionar, inclinar ou pôr sombra; versão branca sobre fundo claro.

## Contraste

Medido no showcase do DS (AA: texto 4.5:1, botão contra o fundo 3:1).

| Par | Escuro | Claro |
|---|---|---|
| Texto no fundo | 18.6:1 | 16.8:1 |
| Texto de apoio (no cartão no escuro, no fundo no claro) | 9.7:1 | 6.2:1 |
| Link no fundo (lavanda no escuro, violeta no claro) | 7.6:1 | 6.8:1 |
| Dourado no fundo (no claro, a versão de texto) | 15.8:1 | 6.1:1 |
| Rosa como texto | não definido no DS | 5.0:1 |
| Branco no botão | 5.6:1 | 7.1:1 |
| Botão contra o fundo | 3.5:1 | 6.8:1 |
| Aviso legal no rodapé | 5.4:1 | não definido no DS |

No escuro, as duas pontas do botão dão 5.6:1 com texto branco e 3.5:1 contra o fundo; contra cartão, 3.1:1.

## Tom e palavras

- Domínio: fotografia clínica (registro, padronização e organização do antes e depois).
- Vocabulário: registro clínico, antes e depois, caso, acervo, galeria, enquadramento, ângulo padrão, iluminação (luz dura, difusa, rebatida), fundo e cenário, escala e distância, padronização, consentimento e uso de imagem, captura (celular ou câmera), retorno do paciente.
- Fora do escopo: técnica de injeção, produto ou conduta clínica (marcas Class); vendas e gestão (Facial Scale); aula prática presencial (Workshops Facial).
- Menção ao ecossistema: só "marca do ecossistema Facial Academy".
- Voz: técnica, direta, confiante, precisa.

## Não fazer

- Cor fora das institucionais (violeta, lavanda, azul e apoio).
- Recolorir o logo ou o diafragma; criar versão vertical.
- Texto dourado claro no tema claro (use `#7A5A0E`).
- Branco puro de fundo (luz estourada) e preto puro de fundo (sombra sem detalhe): use `#FAFAFA` e `#0A0A14`.
- Degradê cônico, blob ou halo. Emoji como ícone.
- Sem o símbolo "e comercial" (escreva "e"), sem travessão, sem hipérbole, sem "happy talk".
- Não comparar arquétipos de profissional nem misturar vocabulário de outra marca.
