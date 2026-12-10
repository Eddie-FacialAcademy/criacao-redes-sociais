# Scale Pass e Facial Scale (app)

O design system do app serve o sistema Facial Scale e o Scale Pass, com a marca da Facial Scale; use estas regras em post sobre um dos dois. O tema escuro abre primeiro.

## Cores

Lei de cor: o roxo é a estrutura e a ação no claro; o champanhe é a ação no escuro; rosé e nude são acentos quentes; estado (erro, aviso, sucesso, informativo) nunca usa cor de marca.

| Nome | Hex | Papel | Tema |
|---|---|---|---|
| Roxo profundo | #3E1968 | Estrutura e ação: botão cheio com texto branco | claro |
| Champanhe | #E1C9AC | Ação: botão com texto #2A1149 | escuro |
| Roxo tinta | #2A1149 | Texto sobre champanhe e rosé; ponta escura do degradê de ação | claro e escuro |
| Rosé | #CDA29B | Acento quente; começo do degradê das duas logos | claro e escuro |
| Rosé claro | #D6A99F | Texto, ícone e foco do acento | escuro |
| Rosé de texto | #8E5A50 | Rosé para texto | claro |
| Nude | #E8D5CE | Acento quente; texto de apoio sobre a faixa roxa | claro e escuro |
| Roxo médio | #644389 | Começo do degradê de capa; "pass" da logo clara | claro e escuro |
| Fundo escuro | #0C0A12 | Fundo | escuro |
| Cartão escuro | #1E1828 | Cartão | escuro |
| Branco quente | #FBF6F4 | Fundo do claro e texto do escuro | claro e escuro |
| Texto | #2B2730 | Texto principal | claro |
| Texto de apoio | #6F5C55 | Texto secundário | claro |
| Texto de apoio | #C8B6AF | Texto secundário | escuro |

## Degradês

| Nome | CSS do DS | Texto | Tema |
|---|---|---|---|
| Ação | `linear-gradient(120deg, #3E1968, #2A1149)` | #FFFFFF | claro |
| Ação | `linear-gradient(120deg, #ECDDC6, #DABF9D)` | #2A1149 | escuro |
| Capa (roxo do destaque) | `linear-gradient(140deg, #644389 0%, #3E1968 55%, #2A1149 100%)` | #FFFFFF | claro e escuro |

**Degradê da logo (rosé a roxo).** Só existe como degradê vetorial dentro dos arquivos da logo; CSS: não definido no DS. Pontas: #CDA29B a #8A5EBA na logo para fundo escuro; #CDA29B a #644389 na logo para fundo claro.

- Onde pode: brilho e degradê só em ação, destaque e IA. O degradê da logo fica para número grande no escuro e para a própria logo.
- Onde não pode: degradê da logo como fundo de cartão com texto. Nem branco nem #2A1149 chegam a 4,5:1 nele.

## Tipografia

- **Poppins** 300 a 600 em toda a escala: display a 300, headline a 400, title a 500, body a 400, label a 500.
- **Playfair Display itálico** 400 e 500 só em destaque pontual: saudação, uma palavra de título, citação da queixa. Nunca em texto corrido, botão ou dado.
- **Silka**: no DS só aparece no "pass" da logo, já em contorno.
- Caixa de frase.

## Logo

Scale Pass: o "SCALE" da logo da Facial Scale com "pass" em Silka Light, em vetor.

| Arquivo | Fundo | SCALE | pass |
|---|---|---|---|
| `logo-pass-escuro.svg` | escuro | degradê #CDA29B a #8A5EBA | #E8D5CE |
| `logo-pass-claro.svg` | claro | degradê #CDA29B a #644389 | #644389 |

Facial Scale: o logo não está no DS do app. Os arquivos usados nas páginas de captura estão em `facial-scale-paginas.md`.

## Contraste

Regra do DS: texto 4,5:1; texto grande, ícone e borda 3:1, nos dois temas. Pares calculados pelo gerador de cores do DS:

| Texto | Fundo | Razão | Tema |
|---|---|---|---|
| #FFFFFF | #3E1968 | 13,6:1 | claro |
| #2B2730 | #FBF6F4 | 13,65:1 | claro |
| #3E1968 | #FBF6F4 | 12,69:1 | claro |
| #6F5C55 | #FBF6F4 | 5,87:1 | claro |
| #2A1149 | #E1C9AC | 10,32:1 | escuro |
| #2A1149 | #D6A99F | 7,87:1 | escuro |
| #FBF6F4 | #0C0A12 | 18,35:1 | escuro |
| #C8B6AF | #0C0A12 | 10,08:1 | escuro |
| #D6A99F | #0C0A12 | 9,4:1 | escuro |

Reprovado: branco ou #2A1149 sobre o degradê da logo.

## Escrita do nome

- **Scale Pass** nos textos, nunca "Facial Scale Pass". O logo se lê SCALEpass.
- **Facial Scale** para o sistema. O logo da Facial Scale se lê facialSCALE.
- O mesmo design system, com a marca da Facial Scale, serve os dois produtos; o logo muda.

## Não fazer

- Cor de marca em estado (erro, aviso, sucesso, informativo).
- Degradê da logo como fundo de texto.
- Degradê fora de ação, destaque e IA.
- Playfair em texto corrido, botão ou dado.
- "Facial Scale Pass" como nome do produto.
- Cor falando sozinha: estado sempre com ícone e texto.
- Travessão, "e" comercial e emoji. Usar forma neutra.
