# Facial Scale: páginas de captura

Cada página de captura da Facial Scale tem a sua cor; um post que divulga uma delas usa a paleta dessa página. A base de marca está em `scale-pass.md`.

## Cores

### Aula semanal: preta

| Nome | Hex | Papel | Tema |
|---|---|---|---|
| Base | #0C0A12 | Fundo | escuro |
| Dobra | #161120 | Fundo alternado | escuro |
| Cartão | #1E1828 | Cartão | escuro |
| Texto | #FBF6F4 | Texto principal | escuro |
| Apoio | #C8B6AF | Texto secundário | escuro |
| Acentos | #CDA29B, #D6A99F, #E8D5CE | Rosé, rosé claro e nude | escuro |
| Champanhe | #E1C9AC | Foco e ícone | escuro |

### Sala Secreta: champanhe

| Nome | Hex | Papel | Tema |
|---|---|---|---|
| Base | #FBF7F1 | Fundo | claro |
| Dobra | #F3EADF | Fundo alternado | claro |
| Faixa | #ECDFCD | Champanhe um tom acima da dobra | claro |
| Cartão | #FFFFFF | Cartão | claro |
| Texto | #2B2622 | Texto principal | claro |
| Apoio | #6B5A50 | Texto secundário | claro |
| Rosé-ouro | #965652 | Acento: texto e ícone | claro |

### Sessão de Diagnóstico: lavanda

| Nome | Hex | Papel | Tema |
|---|---|---|---|
| Base | #F8F6FC | Fundo | claro |
| Dobra | #EEE8F7 | Fundo alternado | claro |
| Dobra funda | #E6DEF3 | Fundo mais fundo | claro |
| Cartão | #FFFFFF | Cartão | claro |
| Texto | #2A2633 | Texto principal | claro |
| Apoio | #5F586B | Texto secundário | claro |
| Acento | #7650A8 | Acento: texto e ícone | claro |
| Roxos | #3E1968, #644389, #8A5EBA | Roxos da marca | claro |

### A consulta que converte: preta

Mesma família da Aula semanal: base #0C0A12, dobra #15101E, cartão #1E1828, texto #FBF6F4, apoio #C8B6AF, acentos #CDA29B, #D6A99F, #E8D5CE e champanhe #E1C9AC. Os fundos das três páginas (captura, obrigado e aula) são imagens: `fundo-magenta.webp`, `fundo-rosado.webp` e `fundo-violeta.webp`, uma por página. Os hex desses fundos: não definido no CSS.

## Degradês

| Uso | CSS | Página |
|---|---|---|
| Botão de ação (texto #2A1149) | `linear-gradient(120deg,#ECDDC6,#DABF9D)` | Aula semanal, A consulta que converte |
| Botão de ação (texto branco) | `linear-gradient(120deg,#3E1968,#2A1149)` | Sala Secreta, Sessão de Diagnóstico |
| Números grandes | `linear-gradient(160deg,#7E4544,#B07873)` | Sala Secreta |
| Números grandes | `linear-gradient(180deg,#5A3A86 10%,#9A72C8 95%)` | Sessão de Diagnóstico |
| Números grandes | `linear-gradient(120deg,#ECDDC6,#CDA29B)` | A consulta que converte |
| Painel da foto | `linear-gradient(180deg,#EADAC5,#DCC4A7)` | Sala Secreta |

Regra escrita só no CSS da Sessão de Diagnóstico: degradê só no botão de ação e nos números grandes.

## Tipografia

- **Silka** 300, 400, 500 e 600 em todas as páginas, com o texto corrido a 300.
- Fonte de destaque em itálico: não definido no CSS.

## Logo

| Arquivo | Fundo | facial | SCALE | Páginas |
|---|---|---|---|---|
| `logo-facial-scale.svg` | escuro | #E8D5CE | degradê #CDA29B a #8A5EBA | Aula semanal, A consulta que converte |
| `logo-facial-scale-claro.svg` | claro | #644389 | degradê #3E1968, #8A5EBA, #C08F87 | Sala Secreta, Sessão de Diagnóstico |

## Contraste

- Sala Secreta: rosé-ouro #965652 dá 5,2:1 na base, 4,7:1 na dobra e 5,6:1 no branco.
- Sessão de Diagnóstico: acento #7650A8 dá 5,6:1 na base, 5,0:1 na dobra e 6,0:1 no branco.
- Outros pares: não definido no CSS. Os pares do app estão em `scale-pass.md`.

## Escrita do nome

- **Facial Scale**.
- Nomes das páginas: Aula semanal, Sala Secreta, Sessão de Diagnóstico, A consulta que converte.

## Não fazer

- Na Sessão de Diagnóstico, degradê fora do botão de ação e dos números grandes. Nas outras páginas, limite de degradê: não definido no CSS.
- Sombra fora do tom da página: a Sala usa sombra caramelo e a Sessão de Diagnóstico, lavanda escura.
- Paleta de uma página no post de outra.
