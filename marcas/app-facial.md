# App Facial

App de aulas cuja marca é a Facial Academy, com a Facial Class como produto (curso e assinatura); use estas regras em post sobre o app, as aulas ou a assinatura Facial Class.

## Cores

| Nome | Hex | Papel | Tema |
|---|---|---|---|
| Roxo de ação | #8922F0 | Começo do degradê do botão principal; cor primária no claro | claro e escuro |
| Ponta clara do degradê | #993DFF | Fim do degradê do botão principal: o tom mais claro em que o branco ainda passa | claro e escuro |
| Lilás vivo | #B76CFF | Primária no escuro: ativo, foco, progresso e o que é novo | escuro |
| Noite | #100917 | Fundo do escuro e texto do claro | claro e escuro |
| Fundo claro | #FCF8FD | Superfície do tema claro | claro |
| Branco | #FFFFFF | Texto e logo no escuro; texto sobre o roxo nos dois temas | claro e escuro |
| Roxo do logo | #644389 | Logo sobre fundo claro (roxo institucional da Facial Academy) | claro |

Regra do DS: o roxo é para ação; o lilás marca o ativo, o foco e o que é novo.

## Degradês

**Botão principal (ação).** CSS do DS:

```css
background: linear-gradient(135deg, var(--fc-cta-1), var(--fc-cta-2));
```

`--fc-cta-1` vale #8922F0 e `--fc-cta-2` vale #993DFF, iguais nos dois temas. Texto em #FFFFFF.

- Onde pode: na ação principal. No app, o DS pede uma ação em degradê por tela.
- Onde não pode: não definido no DS.
- Nas artes, o DS descreve a identidade como fundo escuro da marca, degradê roxo, Silka com destaque em Playfair itálico e fotos reais das aulas. Os hex desse degradê de arte: não definido no DS.

**Degradê da IA.** Pontas #0076C9 (azul) e #854BFF (violeta), do azul da informação ao violeta da marca. É do que é IA no app. CSS: não definido no DS.

## Tipografia

- **Silka**, pesos 300 a 700, em todos os papéis. Pilha do DS: `'Silka', system-ui, -apple-system, 'Segoe UI', sans-serif`.
- Pesos por papel: display a 300, título de página a 400, título e rótulo a 500.
- **Playfair itálica Light (300)** só no destaque: uma ou duas palavras no fim do título, nunca em texto corrido, botão ou número. No DS ela leva `font-size-adjust: 0.52` para ficar com a altura de x da Silka.
- Caixa de frase: só a primeira letra maiúscula, em títulos e botões.
- Ênfase pelo tamanho e pela posição, sem negrito para gritar.
- A última linha do parágrafo nunca fica com uma palavra sozinha.

## Logo

A marca do app é a Facial Academy. Use o conjunto da Facial Academy, tirado sem redesenho do DS da Facial Academy:

- `logo-hor.svg`: logo horizontal.
- `logo-icon.svg`: símbolo.

Os dois pintam com `currentColor`, então a cor vem de quem aplica:

| Fundo | Cor do logo |
|---|---|
| Escuro | #FFFFFF |
| Claro | #644389 |
| Foto | branco |

- Largura mínima: 120 px (regra do DS da Facial Academy, citada no DS do app).
- O conjunto da Facial Class fica guardado: o app usa o da Facial Academy. O símbolo é o mesmo nas duas marcas.

## Contraste

Pares calculados pelo gerador de cores do DS. Mínimo: 4,5:1 para texto e 3:1 para contorno e botão contra o fundo.

| Texto | Fundo | Razão | Tema |
|---|---|---|---|
| #FFFFFF | #100917 | 19,56:1 | escuro |
| #100917 | #FCF8FD | 18,62:1 | claro |
| #B76CFF | #100917 | 6,15:1 | escuro |
| #8922F0 | #FCF8FD | 5,63:1 | claro |
| #FFFFFF | #8922F0 | 5,91:1 | claro e escuro |
| #FFFFFF | #993DFF | 4,7:1 | claro e escuro |
| #644389 (logo) | #FCF8FD | 7,39:1 | claro |
| #100917 | #FFFFFF (botão branco sobre foto) | 19,56:1 | claro e escuro |

## Escrita do nome

- **Facial Academy**: o nome do app nos textos e a marca do logo.
- **Facial Class**: o produto (curso, assinatura e e-mails de pagamento).
- **App Facial**: nome do projeto do design system. Nos textos do app o nome é Facial Academy.

## Não fazer

- Roxo fora de ação: o lilás fica para ativo, foco e o que é novo.
- Verde, laranja, vermelho ou azul como cor de marca: eles só dizem a situação, e nunca sozinhos.
- Playfair em texto corrido, botão ou número.
- Negrito para gritar.
- Título ou botão em caixa alta.
- Travessão, "e" comercial ou exagero no texto.
- Logo da Facial Class no lugar do logo do app.
