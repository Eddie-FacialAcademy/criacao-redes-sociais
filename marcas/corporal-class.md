# Corporal Class

Assinatura de estética corporal da Corporal Academy (o corpo; para profissionais de saúde estética), também a marca do app de aulas. Use nos posts da Corporal Class; a marca-mãe é a Corporal Academy.

As cores são as mesmas do DS da Corporal Academy; muda o logo.

Tema padrão do DS: escuro. O claro existe com os mesmos papéis de cor.

## Cores

O README fala em 5 institucionais (bordô, rosa claro, dourado claro, branco, preto) mais o coral derivado do bordô. Os tokens trazem também o pêssego, usado nos degradês.

| Nome | Hex | Papel | Tema |
|---|---|---|---|
| Bordô (predominante) | #D6515C | marca, início de degradê, logo no claro | os dois |
| Coral | #E88A92 | destaque, links, eyebrow (derivado do bordô) | escuro |
| Dourado claro | #FFE4A4 | bônus, selos, diferencial (preenchimento) | os dois |
| Rosa claro | #FFB1BD | detalhes quentes, âncora de preço (preenchimento) | os dois |
| Pêssego | #FFCA9B | calor em degradês de fundo | os dois |
| Branco | #FFFFFF | logo e texto claro; não é fundo | escuro |
| Preto | #000000 | logo em 1 cor e base de sombra; não é fundo | os dois |
| Fundo | #0E0708 | fundo principal (quase-preto) | escuro |
| Fundo 2 | #1A1012 | faixas alternadas | escuro |
| Cartão | #241619 | cartões e blocos | escuro |
| Texto | #FAF7F8 | títulos e corpo | escuro |
| Texto de apoio | #CBBDBF | secundário, lead | escuro |
| Coral suave | #F0A6AD | texto leve sobre escuro | escuro |
| Aviso legal | #A07B82 | rodapé, aviso legal | escuro |
| Bordô profundo | #5A2730 | fim de degradê | os dois |
| Bordô brilhante | #E0727A | cursor sobre botão e link | os dois |
| Início do botão de ação | #C2434E | primeira cor do degradê do CTA; destaque e links no claro | os dois |
| Fim do botão de ação | #A74859 | fim do degradê do CTA | escuro |
| Fundo | #FAFAFA | fundo principal (off-white) | claro |
| Fundo 2 | #F6F4F2 | faixas alternadas | claro |
| Cartão | #FCFAF8 | cartões e blocos | claro |
| Texto | #2A1517 | títulos e corpo | claro |
| Texto de apoio | #835D63 | secundário | claro |
| Aviso legal | #8B656B | rodapé, aviso legal | claro |
| Dourado como texto | #7A5A0E | dourado quando vira texto | claro |
| Rosa como texto | #B04A5E | rosa quando vira texto | claro |

## Degradês

Só cores da marca, em malhas (radiais com vários pontos) e lineares.

- Botão de ação: `linear-gradient(120deg,#C2434E,var(--cta-end,var(--primary-deep)))` com texto `#fff`. O fim é `#A74859` no escuro e `#5A2730` no claro.
- Primário (fundo): `linear-gradient(120deg,#D6515C,#5A2730)`
- Espectro (fundo): `linear-gradient(110deg,#5A2730,#D6515C 28%,#E88A92 54%,#FFB1BD 80%,#FFCA9B)`
- Malha (fundo escuro): `radial-gradient(at 18% 22%,rgba(232,138,146,.55) 0,transparent 45%),radial-gradient(at 78% 18%,rgba(255,177,189,.30) 0,transparent 42%),radial-gradient(at 68% 78%,rgba(214,81,92,.70) 0,transparent 50%),radial-gradient(at 30% 92%,rgba(255,202,155,.22) 0,transparent 46%),#0E0708`
- Luz de topo (fundo escuro): `radial-gradient(at 50% -15%,rgba(232,138,146,.55) 0,transparent 62%),#0E0708`

Onde pode: botão de ação (o primeiro) e fundo (os outros). No claro, as variantes vão sobre a base clara do tema (`#FAFAFA`). O showcase do DS tem uma biblioteca maior de degradês nomeados; só os acima têm CSS pronto no pacote.
Título grande e número: não definido no DS. Regra dos playbooks: em número ou preço com degradê do rosa para o vermelho, a ponta escura fica mais clara que `#D6515C` (por exemplo `#F07682`); pílulas, caixas e formas ficam com as cores originais.
Onde não pode: cônico, blob ou halo; cor fora da paleta.

## Tipografia

- Família: Silka. Reserva: Poppins, depois a fonte do sistema.
- Pesos do DS: 300 a 700.
- Títulos: peso 500. Título principal com tracking -0.025em; título de seção -0.02em.
- Eyebrow (rótulo acima do título): peso 600, caixa alta, tracking 0.18em, na cor de destaque (coral no escuro).
- Lead: peso 300, cor de apoio. Corpo: peso 300, mínimo 16 px.
- Número e preço: peso 700, algarismos tabulares.
- Palavra realçada no título: cor de destaque.
- Aviso legal: peso 300, cor de aviso legal.
- Cartão de compartilhamento das aulas (1200 x 630): eyebrow "AULA N" em `#FFE4A4`, peso 600, caixa alta, tracking .18em; título peso 400, de 64 px até no mínimo 44 px; professor em pílula `#FFB1BD` com texto `#2A1517`; arte de fundo com os 55% da esquerda livres, só com o degradê da marca.

## Logo

- Arquivos oficiais do DS (no kit, só os da Facial Academy, em `logos/`; os outros, peça o SVG a quem cuida da marca): `corporalclass-logo-horizontal.svg`, `corporalclass-logo-vertical.svg`, `corporalclass-logo-tipografia.svg`, `corporalclass-logo-icone.svg`. O cartão de compartilhamento das aulas usa `corporalclass-logo-hor.svg`.
- Branco `#FFFFFF` sobre fundo escuro; bordô `#D6515C` sobre fundo claro; preto `#000000` para 1 cor ou impressão.
- Respiro: espaço livre ao redor maior ou igual à altura do ícone.
- Tamanho mínimo: ícone 24 px; horizontal 120 px de largura.
- Proibido: recolorir fora de branco, preto e bordô; distorcer, rotacionar, inclinar ou pôr sombra; usar a versão branca sobre fundo claro.

## Contraste

Medido no showcase do DS (AA: texto 4.5:1, texto grande 3:1).

| Par | Escuro | Claro |
|---|---|---|
| Texto no fundo | 18.7:1 | 16.5:1 |
| Texto de apoio (no cartão no escuro, no fundo no claro) | 9.6:1 | 5.4:1 |
| Destaque/link no fundo (coral no escuro, bordô no claro) | 8.1:1 | 4.8:1 |
| Dourado no fundo (no claro, a versão de texto) | 16.0:1 | 6.1:1 |
| Rosa como texto | não definido no DS | 5.0:1 |
| Branco no botão | 5.0:1 | 5.0:1 |
| Botão contra o fundo | 3.5:1 | 4.8:1 |
| Aviso legal no rodapé | 5.4:1 | não definido no DS |

O bordô `#D6515C` não serve de fundo para texto branco: dá 4,05:1, abaixo do AA (playbook das landings).

## Tom e palavras

- Domínio: estética corporal, o corpo.
- Vocabulário da marca: celulite, gordura localizada, flacidez, drenagem linfática, intradermoterapia, bioestimulador corporal, firmeza, tônus, protocolo por área (abdômen, glúteos, coxas, flancos).
- Nada de termos de face ("rosto", "harmonização facial", "toxina", "rinomodelação", "lábios"): são de outra marca.
- Nome por extenso: Corporal Class (o produto) e Corporal Academy (a marca-mãe).
- Voz: técnica, direta, confiante, precisa, anti-improviso.

## Não fazer

- Cor fora das 5 institucionais e seus derivados.
- Texto branco sobre o bordô `#D6515C` puro.
- Texto dourado claro no tema claro (use `#7A5A0E`).
- Degradê cônico, blob ou halo.
- Emoji como ícone.
- Fundo em branco puro ou preto puro (use `#FAFAFA` e `#0E0708`).
- Logo recolorido, distorcido, com sombra ou branco sobre fundo claro.
- Sem o símbolo "e comercial" (escreva "e"), sem travessão, sem hipérbole, sem "happy talk".
- Não comparar arquétipos de profissional nem misturar vocabulário de outra marca.
