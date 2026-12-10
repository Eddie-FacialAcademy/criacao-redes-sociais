# Workshops Facial

Workshops presenciais de HOF, só face: teoria e aula prática ao vivo, com o aluno vendo o professor injetar. Use nos posts dos Workshops Facial. O violeta vívido lidera; o roxo da Facial Academy entra só como apoio (linhagem).

Tema padrão do DS: escuro. O claro existe com os mesmos papéis de cor.

## Cores

São 8 institucionais, mais o roxo da Facial Academy como apoio.

| Nome | Hex | Papel | Tema |
|---|---|---|---|
| Roxo vívido (predominante) | #9521FF | marca, CTA, degradês | os dois |
| Magenta | #C879FF | destaques, links, eyebrow | escuro |
| Lilás | #A289D7 | apoio (lilás da Facial) | os dois |
| Dourado claro | #FFE4A4 | bônus, selos (preenchimento) | os dois |
| Rosa claro | #FFB1BD | detalhes quentes, aspas, âncora de preço (preenchimento) | os dois |
| Pêssego | #FFCA9B | calor em degradês de fundo | os dois |
| Branco | #FFFFFF | logo e texto claro; não é fundo | escuro |
| Preto | #000000 | logo em 1 cor e base de sombra; não é fundo | os dois |
| Roxo Facial (apoio) | #644389 | linhagem da Facial Academy | os dois |
| Fundo | #0A070E | fundo principal (quase-preto) | escuro |
| Fundo 2 | #130D1A | faixas alternadas | escuro |
| Cartão | #1B1225 | cartões e blocos | escuro |
| Texto | #F9F8FD | títulos e corpo | escuro |
| Texto de apoio | #C2BAD0 | secundário, lead | escuro |
| Lavanda | #C286FF | destaque principal sobre escuro | escuro |
| Lavanda suave | #D4B3FF | texto leve sobre escuro | escuro |
| Aviso legal | #826DAD | rodapé, aviso legal | escuro |
| Roxo profundo | #321953 | fim de degradê | os dois |
| Roxo base | #7A1AD6 | estrutura; destaque, links e CTA no claro | os dois |
| Botão de ação | #8F23E7 | CTA (texto branco) | escuro |
| Fundo | #FAFAFA | fundo principal (off-white) | claro |
| Fundo 2 | #F5F1FB | faixas alternadas | claro |
| Cartão | #FAF7FE | cartões e blocos | claro |
| Texto | #241733 | títulos e corpo | claro |
| Texto de apoio | #6B5C87 | secundário e aviso legal | claro |
| Dourado como texto | #7A5A0E | dourado quando vira texto | claro |
| Rosa como texto | #B04A5E | rosa quando vira texto | claro |

Divergência no DS: o showcase chama o magenta de destaque principal, mas o token de destaque do escuro é a lavanda `#C286FF`.

## Degradês

Só cores da marca, em malhas e lineares.

- Botão de ação, escuro: `linear-gradient(120deg,#9521FF,#8B2CE5)` com texto `#fff`.
- Botão de ação, claro: `linear-gradient(120deg,#7A1AD6,#5E12A8)` com texto `#fff`.
- Primário (fundo): `linear-gradient(120deg,#9521FF,#5E12A8)`
- Espectro (fundo): `linear-gradient(110deg,#321953,#9521FF 28%,#C286FF 54%,#FB87FF 80%,#FFB1BD)`
- Malha (fundo escuro), versão dos tokens: `radial-gradient(at 18% 22%,rgba(194,134,255,.55) 0,transparent 45%),radial-gradient(at 78% 18%,rgba(251,135,255,.30) 0,transparent 42%),radial-gradient(at 68% 78%,rgba(149,33,255,.70) 0,transparent 50%),radial-gradient(at 30% 92%,rgba(255,202,155,.22) 0,transparent 46%),#0A070E`

Divergência no DS: a malha e a luz de topo do CSS do pacote usam o lilás e o roxo da Facial (`rgba(162,137,215,.55)` e `rgba(100,67,137,.70)`), diferente da malha dos tokens acima.

Onde pode: botão de ação (os dois primeiros) e fundo (os outros).
Título grande e número: não definido no DS.
Onde não pode: cônico, blob ou halo; cor fora da paleta.

## Tipografia

- Família: Silka. Reserva: Poppins, depois a fonte do sistema.
- Pesos: títulos 500, eyebrow 600, numeral 700, corpo 300.
- Título principal com tracking -0.025em; título de seção -0.02em.
- Eyebrow: peso 600, caixa alta, tracking 0.18em, na cor de destaque (lavanda no escuro, roxo base no claro).
- Lead: peso 300, cor de apoio. Corpo: peso 300, mínimo 16 px.
- Número: peso 700, algarismos tabulares.
- Palavra realçada no título: cor de destaque.

## Logo

- Arquivos oficiais do DS (no kit, só os da Facial Academy, em `logos/`; os outros, peça o SVG a quem cuida da marca): `workshops-facial-logo-horizontal.svg`, `workshops-facial-logo-monocromatico.svg`, `workshops-facial-logo-tipografia.svg`, `workshops-facial-logo-icone.svg`.
- Branco `#FFFFFF` sobre fundo escuro; preto `#000000` para 1 cor ou impressão.
- Sobre fundo claro, as fontes divergem: o showcase mostra violeta `#9521FF`; os tokens e o CSS usam `#241733`.
- Respiro: espaço livre ao redor maior ou igual à altura do ícone.
- Tamanho mínimo: ícone 24 px; horizontal 120 px de largura.
- Proibido: recolorir fora de branco, preto e violeta da marca; distorcer, rotacionar, inclinar ou pôr sombra; usar a versão branca sobre fundo claro.

## Contraste

Medido no showcase do DS (AA: texto 4.5:1, botão contra o fundo 3:1).

| Par | Escuro | Claro |
|---|---|---|
| Texto no fundo | 18.9:1 | 16.2:1 |
| Texto de apoio (no cartão no escuro, no fundo no claro) | 9.7:1 | 5.7:1 |
| Link no fundo (lavanda no escuro, roxo no claro) | 7.8:1 | 6.8:1 |
| Dourado no fundo (no claro, a versão de texto) | 16.1:1 | 6.1:1 |
| Rosa como texto | não definido no DS | 5.0:1 |
| Branco no botão | 5.3:1 | 7.1:1 |
| Botão contra o fundo | 3.4:1 | 6.8:1 |
| Aviso legal no rodapé | 4.5:1 | não definido no DS |

No claro, o botão dourado ganha borda de 1 px na cor do dourado de texto para passar 3:1 contra o fundo.

## Tom e palavras

- Domínio: workshop presencial com turma, não plataforma de conteúdo.
- Fale em turma, vaga, edição e aula prática ao vivo; nunca "plataforma", "assinatura", "trilha de conteúdo", "assinante" ou "curso online".
- Vocabulário: turma, vaga, edição, presencial, professor, aula prática (ao vivo), HOF, workshop, toxina botulínica, preenchimento, ácido hialurônico, bioestimulador, fios, rinomodelação, lábios, terço médio, anatomia (planos e vasos), zonas de risco, intercorrência vascular, hialuronidase, ponto de injeção.
- HOF pode ser usado; por extenso, "Harmonização Orofacial".
- Prefira "injetar" a "aplicar". Sempre só face.
- Nome por extenso: Workshops Facial; a Facial Academy é só linhagem.
- Voz: técnica, direta, confiante, precisa, anti-improviso.

## Não fazer

- Cor fora das 8 institucionais.
- Domínio corporal ou vocabulário dos DS Class e Scale.
- Texto dourado claro no tema claro (use `#7A5A0E`).
- Degradê cônico, blob ou halo. Emoji como ícone.
- Fundo em branco puro ou preto puro (use `#FAFAFA` e `#0A070E`).
- Logo recolorido, distorcido, com sombra ou branco sobre fundo claro.
- Sem o símbolo "e comercial" (escreva "e"), sem travessão, sem hipérbole, sem "happy talk".
- Não comparar arquétipos de profissional.
