# Facial Clinic

Sistema da clínica (agenda, pacientes e equipe); use estas regras em post sobre o sistema Facial Clinic.

## Cores

Uma cor de marca: o roxo #9521FF. Preto e cinzas fazem o resto.

| Nome | Hex | Papel | Tema |
|---|---|---|---|
| Roxo da marca | #9521FF | Única cor de marca: botão cheio e card de destaque | claro e escuro |
| Texto sobre o roxo | #F6E8FF | Texto sobre #9521FF | claro e escuro |
| Roxo de texto | #7700D3 | Texto, ícone e foco no roxo | claro |
| Roxo de texto | #B36FFF | Texto, ícone e foco no roxo | escuro |
| Fundo | #FCF8F9 | Fundo | claro |
| Fundo | #0E0E0F | Fundo | escuro |
| Cartão | #FFFFFF | Card no claro | claro |
| Texto | #1C1B1C | Texto principal | claro |
| Texto | #E5E1E3 | Texto principal | escuro |
| Texto de apoio | #474649 | Texto secundário | claro |
| Texto de apoio | #C9C5C9 | Texto secundário | escuro |
| Preto | #141314 | Card da IA e dica | claro |

## Degradês

**Ação.** CSS do DS:

```css
--fc-acao: linear-gradient(120deg, #9521FF, #8B2CE5);
```

- Onde pode: brilho e degradê só em ação, destaque e IA.
- Onde não pode: em qualquer outro uso.
- Branco sobre o degradê: conferir a ponta clara. A razão do branco sobre #9521FF e sobre #8B2CE5: não definido no DS.

## Tipografia

- **Poppins** 300, 400, 500 e 600 em toda a escala: display a 300, headline a 400, title a 500, body a 400, label a 500. O 600 fica para o logo e para marca pequena que precisa saltar.
- **Playfair Display itálico** 400 e 500 só em destaque pontual: saudação, uma palavra de título, citação da queixa. Nunca em texto corrido, botão ou dado.
- Caixa de frase.

## Logo

Não definido no DS: o DS não traz arquivo de logo. No menu do sistema, a marca aparece como a sigla FC em branco, num círculo com o degradê de ação.

## Contraste

Regra do DS: texto 4,5:1; texto grande, ícone e borda 3:1, nos dois temas. Pares calculados pelo gerador de cores do DS:

| Texto | Fundo | Razão | Tema |
|---|---|---|---|
| #FFFFFF | #7700D3 | 7,71:1 | claro |
| #F6E8FF | #9521FF | 4,55:1 | claro e escuro |
| #1C1B1C | #FCF8F9 | 16,3:1 | claro |
| #7700D3 | #FCF8F9 | 7,32:1 | claro |
| #2B0052 | #B36FFF | 5,42:1 | escuro |
| #E5E1E3 | #0E0E0F | 14,89:1 | escuro |
| #B36FFF | #0E0E0F | 6,1:1 | escuro |

## Escrita do nome

- **Facial Clinic**.
- Para o público, o procedimento se escreve "Harmonização Facial".
- Termos que o DS manda usar nos textos do sistema: "sinal de reserva da agenda" (nunca "taxa"); "condição" (nunca "juros" ou "acréscimo"); "Compromisso de Ajuste" (nunca "garantia"); preço "a partir de" com convite à avaliação, sem promoção nem combo.

## Não fazer

- Rosa, dourado e roxo claro de fundo (tons 80 a 95 da paleta).
- Segunda cor de marca.
- Degradê ou brilho fora de ação, destaque e IA.
- Verde, laranja, vermelho e azul como cor de marca: eles só dizem situação, e a cor nunca fala sozinha.
- Travessão, "e" comercial e emoji. Usar forma neutra.
