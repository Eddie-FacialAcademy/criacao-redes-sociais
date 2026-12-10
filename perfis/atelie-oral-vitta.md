# Ateliê Oral Vitta

Posts de referência: `<drive>/Design pronto/ATELIÊ/` (o `/criar` lê o caminho do Drive em `DRIVE.txt`).

Perfil de clínica de sorriso e pele com cara de revista: serifada fina gigante, de entrelinha apertada e uma palavra em itálico, sobre fundo sálvia, off-white ou foto de rosto. Muito respiro, fios finos e logo centralizado no pé.

Base: 60 posts prontos, todos de feed, PNG 1080x1350.

## Formatos

| Formato | Tamanho | Quantidade |
|---|---|---|
| Feed (carrossel e post único) | 1080x1350 (4:5), PNG | 60 (100%) |
| Stories | nenhum na pasta | 0 |

- Carrossel: 8 sequências de 2 a 8 telas, típico 5. Há 19 posts únicos.
- Ordem típica: capa com foto e título serifado, miolos em sálvia ou off-white com texto e fio, slide de lista ou diagrama e fechamento com "AGENDE SUA AVALIAÇÃO PELO LINK NA BIO."

## Grade e medidas

- Logo no pé, sempre centralizado, ocupando de x=455 a x=625 (170 px):
  - "ATELIÊ" com versal de 5 a 6 px em y=1196;
  - "ORAL VITTA" com versal de 21 a 23 px, de y=1214 a 1236;
  - assinatura pequena com versal de 4 a 5 px em y=1246.
  - Em alguns posts o conjunto desce 19 px (ORAL VITTA de y=1233 a 1256).
- Etiqueta "SORRISO, FACE" + "BEM-ESTAR" (em negrito), com versal de 9 a 10 px e espaçamento largo. Fica logo acima do título, alinhada com ele (ex.: x=252, y=368), centralizada abaixo do subtítulo ou empilhada em 3 linhas curtas (SORRISO / FACE / BEM ESTAR) ao lado do título nas capas com foto.
- Slide de texto: margens de 252 px dos dois lados (coluna de x=252 a 828, 576 px).
  - título serifado alinhado à esquerda, começando em y de 400 a 440;
  - lista alinhada à direita em x=828, com ícone de check depois do texto.
- Capa com foto: título centralizado, de x=192 a 894, na metade de baixo (base da última linha entre y=860 e y=900). Subtítulo centralizado 40 px abaixo e etiqueta 80 px abaixo do subtítulo.
- Título serifado: altura-x de 58 a 98 px, passo de linha de 0,76 a 0,8 vezes o corpo (medido: altura-x 58 com passo 91; altura-x 98 com passo 148).
- Texto de apoio: altura-x de 18 a 19 px, passo de 62 px em lista.

## Tipografia

| Papel | Arquivo de fonte | Peso | Caixa | Tamanho | Entrelinha | Tracking | Confiança |
|---|---|---|---|---|---|---|---|
| Título serifado | Editor'sNote-Extralight.otf | Extralight | frase normal | 116 a 196 px (altura-x 58 a 98) | 0,76 a 0,8 | -0,08 em, com `word-spacing: 0.08em` para o espaço entre palavras não sumir (derivado no teste de render) | [certeza] |
| Palavra em itálico no título | Editor'sNote-ExtralightItalic.otf | Extralight Italic | baixa | igual ao título | igual | -0,08 em | [provável] |
| Título em caixa alta (sans fina larga) | não confirmado. É uma geométrica fina; o mais perto da pasta é AppliedSansProLight.TTF (60%) | Light | alta | 130 px (versal 93) | 0,9 a 1,0 | -0,04 em | [suposição] |
| Subtítulo e texto de apoio | TT Commons Light.otf; negrito em TT Commons DemiBold.otf | Light / DemiBold | frase normal | 41 a 43 px (altura-x 18 a 19) | 1,1 a 1,45 | 0 a +0,015 em | [provável] |
| CTA pequeno ("AGENDE SUA AVALIAÇÃO PELO LINK NA BIO.") | TT Commons, DemiBold na primeira linha e Light na segunda | DemiBold / Light | alta | 22 a 24 px | 1,1 | +0,02 em | [suposição] |
| Etiqueta "SORRISO, FACE, BEM-ESTAR" | sans em caixa alta, com a última palavra em negrito | Light / Bold | alta | 14 a 15 px (versal 9 a 10) | 1 linha | +0,5 em | [suposição] |
| Logo | imagem do logo, não é texto | | alta | versal 21 a 23 px | | | [certeza] |

Medição: só a Editor's Note casa com a serifada. A haste do original tem 7 px; a Extralight tem 6,5 px e cobre 74% da máscara em "com", contra 5 px na Thin, 9 px na Light e 11 px na Regular. A cobertura não passa de 74% porque o traço é fino demais. No texto de apoio, a TT Commons Light venceu em 3 de 3 testes, mas com cobertura baixa (41% a 49%) por causa do traço fino.

## Cores

| Papel | Hex | Confirmado em |
|---|---|---|
| Fundo sálvia | #B8B7A6 | 19 posts (ocupa 62% da tela) |
| Fundo off-white | #F9F9F9 | 15 posts (ocupa 84% da tela) |
| Título serifado em fundo sálvia ou off-white | #797668 | 10 posts |
| Texto creme sobre sálvia ou foto | #E8E8DC | 18 posts |
| Título creme sobre foto (média do traço) | #F4F3EA | 1 post medido |
| Texto escuro de apoio | #1E1E1E | 15 posts |
| Sálvia usada como cor de texto em fundo off-white | #B8B7A6 | 6 posts |
| Branco do texto sobre foto | #FFFFFF | 21 posts |
| Fundo oliva (slide de lista com fotos) | #797668 | 1 post (73% da tela) |
| Cartão sálvia-claro sobre fundo sálvia | #CCCABA | 1 post |

## Contraste

Pares medidos pela fórmula da WCAG. Mínimo do kit: 4,5:1 em texto e 3:1 em título grande. Os hex marcados como derivados foram calculados para passar e não aparecem nos posts de hoje: confira lado a lado antes de entregar.

| Par | Razão | Uso |
|---|---|---|
| Título #797668 sobre sálvia #B8B7A6 | 2,25 | **reprova**. Título sobre sálvia: #646256 (3,03, derivado). Texto pequeno sobre sálvia: #1E1E1E (8,23) |
| Creme #E8E8DC sobre sálvia #B8B7A6 | 1,64 | reprova; creme só sobre foto com véu |
| Branco #FFFFFF sobre sálvia #B8B7A6 | 2,03 | reprova |
| Sálvia #B8B7A6 como texto sobre off-white #F9F9F9 | 1,92 | reprova; use #797668 no título (4,33) e #767366 no texto pequeno (4,52, derivado) |
| Título #797668 sobre off-white #F9F9F9 | 4,33 | só título grande |
| Texto #1E1E1E sobre off-white ou sálvia | acima de 8 | passa em tudo |

## Elementos fixos

- Logo "ATELIÊ / ORAL VITTA" centralizado no pé de toda tela (ver Grade). Fica creme ou branco sobre foto e #797668 sobre sálvia ou off-white.
- Etiqueta "SORRISO, FACE, BEM-ESTAR" em caixa alta espaçada (no post original, a vírgula antes de BEM-ESTAR é um "e comercial").
- Fio fino de 1 a 2 px em sálvia, em forma de L ou colchete, abraçando o título.
- Ícone de check dentro de círculo, de traço fino, depois de cada item de lista.
- Diagrama de três círculos de contorno fino que se cruzam, com uma palavra em cada.
- Lista com fios horizontais finos entre os itens, centralizada.
- Cartão branco de papel com a ponta dobrada, sobre a foto, segurando o texto.
- Faixas de foto escurecida, uma por item, com título sublinhado em caixa alta e descrição curta em branco.
- Foto de produto ou detalhe em retângulo reto, ou em polaroide com sombra suave.

## Tipos de post

1. **Capa com foto de rosto**: sorriso ou paciente em tela cheia, levemente escurecida embaixo. Título serifado creme centralizado de 2 a 3 linhas, com uma palavra em itálico. Subtítulo TT Commons branco com negrito, etiqueta e logo.
2. **Capa com foto e título em caixa alta**: mesma foto, mas o título é a sans fina em caixa alta ("PÁLPEBRA COMEÇOU A SOBRAR?"), centralizado em 3 linhas creme.
3. **Slide sálvia com fio**: fundo #B8B7A6, frase pequena em #1E1E1E no alto à esquerda, fio em L e título serifado #797668 alinhado à direita embaixo, com itálico.
4. **Slide off-white só de texto**: fundo #F9F9F9, frase de abertura, três linhas curtas separadas por fios e fecho em caixa alta sublinhado ("SE SENTIR BEM COM O SEU SORRISO JÁ É MOTIVO SUFICIENTE.").
5. **Lista com check**: título serifado em cima e itens em TT Commons alinhados à direita, cada um com check em círculo.
6. **Caixa alta em sálvia**: título sans fino em caixa alta creme ou sálvia, centralizado, com foto de detalhe em retângulo e texto curto embaixo.
7. **Diagrama**: três círculos de contorno ("mais iluminado", "mais leve", "mais harmônico") com título serifado embaixo.
8. **Fechamento com CTA**: foto da profissional e título serifado ("Comece pelo seu sorriso") com "AGENDE SUA AVALIAÇÃO PELO LINK NA BIO." em duas linhas pequenas.

## Voz da copy

- Título em frase normal, de 3 a 9 palavras, com uma palavra-chave em itálico ("Clarear *não* é exagerar", "Comece pelo *seu* sorriso"). Caixa alta só na variante sans e no CTA.
- Tom calmo e de cuidado, sem urgência: "Precisa parecer bem cuidado.", "ALGUNS RESULTADOS PRECISAM DE tempo, estímulo, planejamento".
- Destaque: itálico no título e negrito DemiBold no texto de apoio. Sublinhado só no fecho em caixa alta. Não usa cor de destaque.
- CTA: "AGENDE SUA AVALIAÇÃO PELO LINK NA BIO.", "CLIQUE NO LINK DA BIO E AGENDE SUA AVALIAÇÃO", "VER NAS FESTAS". Nunca "comente".
- Emojis: nenhum.
- Títulos transcritos:
  1. Clarear não é exagerar
  2. Um sorriso mais claro não precisa parecer artificial.
  3. Seu sorriso ficou para depois?
  4. A cor que há tempos gostaria de melhorar
  5. Comece pelo seu sorriso
  6. não se constrói de última hora.
  7. NÃO É SÓ UMA QUESTÃO DE TEXTURA.
  8. Prevenir é sempre melhor DO QUE TENTAR recuperar tudo de uma vez.
  9. O glow de dezembro NÃO COMEÇA EM DEZEMBRO.
  10. TEXTURA MAIS UNIFORME

## Não fazer

- Roxo, lilás ou qualquer cor saturada. A paleta é sálvia, oliva, creme, off-white e quase preto.
- Título em sans pesada ou condensada.
- Entrelinha folgada no título serifado: o perfil usa 0,76 a 0,8.
- Emoji, rabisco à mão, papel rasgado ou figurinha recortada.
- CTA "comente PALAVRA", que é dos perfis de curso.
- Logo fora do centro do pé.
- Degradê.
