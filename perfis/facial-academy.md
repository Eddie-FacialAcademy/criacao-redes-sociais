# Facial Academy

Posts de referência: `<drive>/Design pronto/FACIAL/` (o `/criar` lê o caminho do Drive em `DRIVE.txt`).

Perfil institucional da plataforma: título condensado gigante em caixa alta, roxo e lilás sobre fotos escuras de procedimento ou sobre fundo chapado. Carrossel educativo que fecha sempre num CTA "COMENTE PALAVRA10" em degradê roxo.

Base: 215 posts prontos medidos com PIL (149 feed, 66 stories). Medidas em px no canvas 1080x1350.

## Formatos

| Formato | Tamanho | Quantidade |
|---|---|---|
| Feed (carrossel e post único) | 1080x1350 (4:5), PNG | 149 (69%) |
| Stories | 1290x2293 (45), 1320x2346 (19), outros (2); JPG exportado do celular | 66 (31%) |

- Carrossel: 20 sequências de 2 a 10 telas (típico 6 a 8) e 26 posts únicos.
- Ordem típica do carrossel: capa com foto, miolos alternando fundo (roxo, branco, foto, violeta), lista numerada, CTA final em degradê.

## Grade e medidas

- Rodapé fixo em todas as telas de feed das folhas de contato; posição medida no pixel em 78 posts (nos outros a foto escura atrapalha a medição):
  - frase "A maior plataforma de HOF da América Latina" alinhada à esquerda em x=108, versal de 14 px, linha de base em y=1265;
  - logo "facialacademy" (símbolo + palavra) alinhado à direita, de x=794 a x=971, altura 24 px (y 1246 a 1270).
- Margem inferior abaixo do rodapé: 80 px. Margem lateral mínima do conteúdo: 98 a 108 px.
- Título centralizado (fundo chapado): coluna de x=165 a x=915 (750 px). Bloco de texto centrado na vertical, com início entre y=320 e y=330.
- Título alinhado à esquerda (fundo claro, lista): começa em x=230; fios da lista de x=226 a x=855.
- Título sobre foto: alinhado à direita em x=980 a 987, ou centralizado; fica na metade de baixo, terminando entre y=980 e y=1130, sempre com 110 px ou mais livres até o rodapé.
- Entrelinha do título: 1,2 vezes a versal. Medido: versal 118 com passo 141; versal 100 com passo 122; versal 115 com passo 137.
- Lista com fios: fio de 2 a 3 px, passo de 66 a 68 px entre fios, texto centrado ou alinhado no meio da coluna.

## Tipografia

| Papel | Arquivo de fonte | Peso | Caixa | Tamanho (versal) | Entrelinha | Tracking | Confiança |
|---|---|---|---|---|---|---|---|
| Título | PlacardNextMedium.TTF | Medium | alta | 122 a 144 px (versal 100 a 118) | 0,98 (1,2 x versal) | -0,054 em | [certeza] |
| Palavra do CTA ("COMENTE", "BLACK10") | PlacardNextMedium.TTF | Medium | alta | 235 px (versal 193) | 0,98 | -0,05 em | [provável] |
| Texto de apoio | TT Commons Light.otf (normal) e TT Commons DemiBold.otf (destaque) | Light / DemiBold | baixa, frase normal | 50 a 56 px (ascendente 33 a 35) | 1,0 | -0,02 a -0,04 em | [provável] |
| Itens de lista em caixa alta | TT Commons Light.otf + TT Commons DemiBold.otf na palavra-chave | Light / DemiBold | alta | 40 px (versal 25) | passo de 68 px | -0,04 em | [provável] |
| Subtítulo sublinhado ("PARA CONHECER.") | TT Commons Light.otf | Light | alta | 56 px (versal 35) | 1,0 | -0,04 em | [provável] |
| Rodapé | TT Commons Regular.otf | Regular | frase normal | 22 px (versal 14) | 1 linha | 0 | [suposição] |
| Logo | imagem do logo, não é texto | | | altura 24 px | | | [certeza] |

Como medi: a linha "APRENDE A APLICAR." e a palavra "PELO" renderizadas com cada fonte da pasta Tipografias e Silka. A Placard Next Medium cobre 85% a 88% da máscara do post; a Bold fica em 72% a 80% e tem haste 19 px contra 16 px do original. A TT Commons venceu a Applied Sans e a Silka em 4 de 5 testes ("CONSTRUIR", "PARA CONHECER.", "Cada", "Class", "Black"). A Silka tem "a" de um andar e não bate.

## Cores

| Papel | Hex | Confirmado em |
|---|---|---|
| Fundo roxo chapado | #560182 | 24 posts (ocupa 88% da tela) |
| Violeta: título em fundo claro e fundo de slide | #8C52FE | 31 posts |
| Lilás de destaque: palavra no título, fios, alças | #DFCAFB | 95 posts |
| Branco do texto e do fundo claro | #FAFAFA | 132 posts |
| Preto do texto em fundo claro | #000000 | 23 posts |
| Degradê do CTA final | #8A50FA (canto inferior esquerdo) para #5D038C (canto superior direito) | 2 posts idênticos |
| Fundo roxo médio (slide de oferta) | #671CB5 | 1 post |
| Caixa atrás da linha em destaque | #560182 a uns 28% de opacidade sobre a foto; texto #C9AFD6 | hex medido em 3 posts; a caixa aparece em pelo menos 7 capas |

## Contraste

Pares medidos pela fórmula da WCAG. Mínimo do kit: 4,5:1 em texto e 3:1 em título grande. Os hex marcados como derivados foram calculados para passar e não aparecem nos posts de hoje: confira lado a lado antes de entregar.

| Par | Razão | Uso |
|---|---|---|
| Lilás #DFCAFB sobre roxo #560182 | 8,12 | passa em tudo |
| Branco #FAFAFA sobre roxo #560182 | acima de 10 | passa em tudo |
| Branco #FAFAFA sobre violeta #8C52FE (e violeta sobre branco) | 4,23 | só título grande. Texto pequeno nesse par: violeta #874AFE (4,53, derivado) |
| Preto #000000 sobre #FAFAFA | acima de 19 | passa em tudo |

## Elementos fixos

- Rodapé com frase e logo (ver Grade), branco em fundo escuro e preto em fundo claro.
- Caixa de destaque: retângulo roxo translúcido atrás de uma linha do título em lilás, justo ao texto. Às vezes leva duas alças em #DFCAFB (barra de 4 px e bolinha de 13 px), com a bolinha no topo da alça esquerda e na base da direita, como texto selecionado no celular. Na versão sem alça, a caixa também envolve o CTA pequeno ("COMENTE POS10").
- Marca d'água do símbolo do logo, em contorno grande e de baixo contraste, no fundo do CTA em degradê.
- Etiqueta em pílula (fundo violeta, texto branco pequeno) acima do título, por exemplo "Paciente bem atendido".
- Lista numerada "01 Proporções", "02 Assimetrias", com número em DemiBold e fios lilás entre os itens.
- Foto recortada em retângulo reto, sem cantos arredondados, dentro do slide de fundo chapado.

## Tipos de post

1. **Capa com foto escura**: foto de procedimento ou professor em tela cheia, escurecida embaixo. Título branco Placard de 3 a 4 linhas na metade de baixo, centralizado ou alinhado à direita. Uma linha em lilás ou dentro da caixa de seleção. Subtítulo em TT Commons logo abaixo.
2. **Título em fundo roxo #560182**: título branco centralizado, com a última linha em lilás. Abaixo, uma frase de apoio em TT Commons ou lista com fios lilás.
3. **Título em fundo claro #FAFAFA**: título violeta #8C52FE alinhado à esquerda. Abaixo, lista com fios pretos de 3 px e itens em TT Commons preto, ou foto retangular.
4. **Fundo violeta #8C52FE**: título branco centralizado, frase curta acima e linha sublinhada em caixa alta abaixo.
5. **Lista numerada**: título Placard de 2 linhas, cinco itens "01" a "05" separados por fios lilás, em fundo roxo.
6. **Foto + título lado a lado**: foto retangular ocupando metade da largura e título com lista na outra metade.
7. **CTA final em degradê**: frase de contexto em TT Commons (negrito no nome do produto). "COMENTE" em branco e a palavra-código em lilás, as duas em Placard de 235 px. Fecha com linha sublinhada "PARA CONHECER." ou "PARA SABER MAIS".
8. **Story** (medidas em 1080x1920, de 6 stories): foto em tela cheia sem rodapé nem logo. O texto fica centralizado no terço de cima (y de 230 a 600), centralizado no terço de baixo (y de 1260 a 1430) ou alinhado à esquerda no meio (x=140, y de 650 a 1190), sempre com 130 px ou mais de margem lateral. A figurinha de link nativa ("AGENDA 2027", "VEM PRA BLACK VITALÍCIA") com coração roxo fica de 60 a 100 px abaixo do texto. Também aparece caixa de texto branca nativa com serifa e uma palavra em roxo. Os 250 px de cima e os 300 px de baixo ficam livres. A fonte do story não bate com nenhuma da pasta (cobertura abaixo de 45%) e parece nativa do Instagram [provável].

## Voz da copy

- Título em caixa alta, de 3 a 8 palavras, em 2 a 4 linhas. Termina em ponto final ou interrogação.
- Subtítulo e texto de apoio em caixa baixa normal, de 1 a 3 linhas.
- Destaque: palavra ou linha em lilás #DFCAFB (fundo escuro) ou violeta #8C52FE (fundo claro), negrito DemiBold no texto de apoio, sublinhado na linha de CTA e caixa de seleção com alças.
- CTA: "COMENTE BLACK10 PARA CONHECER.", "COMENTE CLASS10 PARA EVOLUIR NA HOF", "COMENTE APP25 PARA BAIXAR", "COMENTE PRESENCIAL10 PARA GARANTIR SUA VAGA.", "COMENTE POS10".
- Emojis: nenhum no feed. Nos stories, coração roxo e mãozinha apontando.
- Títulos transcritos:
  1. A HOF NÃO TERMINA QUANDO VOCÊ APRENDE A APLICAR.
  2. A ESCOLHA COMEÇA PELO OBJETIVO.
  3. A SERINGA É APENAS UMA PARTE DO ATENDIMENTO.
  4. NEM TODO LÁBIO PRECISA DE VOLUME.
  5. PROTOCOLOS EXISTEM PARA GUIAR, NÃO PARA ENGESSAR.
  6. QUANTOS CURSOS VOCÊ JÁ COMPROU tentando resolver uma dúvida de cada vez?
  7. AGULHA, CÂNULA OU TÉCNICA MISTA: por que não existe uma resposta pronta?
  8. UMA DÚVIDA SURGIU NA CLÍNICA?
  9. PENSA EM TUDO O QUE MUDOU NA HOF nos últimos cinco anos...
  10. ANTES DE PREENCHER, É PRECISO OBSERVAR:

## Não fazer

- Fonte serifada, script ou manuscrita no feed.
- Título em caixa baixa ou em outra fonte que não a Placard condensada. Há 1 exceção em 149 posts ("MAIS RACIOCÍNIO" numa sans fina larga, com o logo centralizado no pé): não use como modelo.
- Degradê em texto. O degradê só aparece no fundo do CTA final.
- Cores fora da paleta roxo, violeta, lilás, branco e preto. Nada de dourado, verde ou rosa.
- Emoji no feed.
- Tela de feed sem o rodapé com frase e logo.
- Foto com cantos arredondados, moldura polaroide ou papel rasgado. Isso é dos perfis dos professores.
