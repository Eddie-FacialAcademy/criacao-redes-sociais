# Facial Scale

Consultoria de aceleração comercial e vendas da Facial Academy para clínicas de Harmonização Facial, com tom CEO e ROI. Use nos posts da Facial Scale. Roxo é a estrutura; rosé e nude são acentos quentes.

Tema padrão do DS: escuro. O claro existe com os mesmos papéis de cor.

## Cores

| Nome | Hex | Papel | Tema |
|---|---|---|---|
| Roxo profundo | #3E1968 | estrutura, fundos, CTA e links no claro, logo 1 cor no claro | os dois |
| Roxo claro | #644389 | secundária, cursor sobre o botão, degradês | os dois |
| Roxo claro, variação | #8A5EBA | destaques e detalhes | os dois |
| Rosé | #CDA29B | acento quente: selos, diferencial, calor | os dois |
| Nude | #E8D5CE | apoio, tints, superfícies suaves | os dois |
| Grafite | #2B2730 | texto no claro (a marca não usa preto puro) | claro |
| Branco quente | #FBF6F4 | fundo claro e texto no escuro (a marca não usa branco puro) | os dois |
| Champanhe (exclusivo da Scale) | #E1C9AC | botão de ação no escuro, com texto `#2A1149` | escuro |
| Pêssego | #DDB9AE | calor em degradês de fundo | os dois |
| Fundo | #0C0A12 | fundo principal (quase-preto roxo) | escuro |
| Fundo 2 | #161120 | faixas alternadas | escuro |
| Cartão | #1E1828 | cartões e blocos | escuro |
| Texto de apoio | #C8B6AF | secundário, lead | escuro |
| Rosé de destaque | #D6A99F | links, foco, eyebrow | escuro |
| Aviso legal | #A28C84 | rodapé, aviso legal | escuro |
| Roxo mais profundo | #2A1149 | fim de degradê, texto sobre o champanhe | os dois |
| Fundo 2 | #F6ECE8 | faixas alternadas | claro |
| Cartão | #FDF8F6 | cartões e blocos | claro |
| Texto de apoio | #6F5C55 | secundário e aviso legal | claro |
| Rosé como texto | #8E5A50 | rosé quando vira texto | claro |
| Nude como texto | #8A6258 | nude quando vira texto | claro |

Divergência entre fontes do DS: os tokens listam como cores da marca também lilás `#A98AD0`, branco `#FFFFFF` e preto `#000000`; o README e o showcase listam grafite e branco quente no lugar de preto e branco.

## Degradês

Roxo na estrutura, rosé e nude nos acentos, champanhe no botão do escuro. Malhas e lineares.

- Botão de ação, escuro: `linear-gradient(120deg,#ECDDC6,#DABF9D)` com texto `#2A1149`.
- Botão de ação, claro: `linear-gradient(120deg,#3E1968,#2A1149)` com texto `#fff`.
- Primário (fundo): `linear-gradient(120deg,#3E1968,#2A1149)`
- Espectro (fundo): `linear-gradient(110deg,#2A1149,#3E1968 28%,#D6A99F 54%,#E8D5CE 80%,#DDB9AE)`
- Malha (fundo escuro): `radial-gradient(at 18% 22%,rgba(205,162,155,.55) 0,transparent 45%),radial-gradient(at 78% 18%,rgba(232,213,206,.30) 0,transparent 42%),radial-gradient(at 68% 78%,rgba(62,25,104,.70) 0,transparent 50%),radial-gradient(at 30% 92%,rgba(221,185,174,.22) 0,transparent 46%),#0C0A12`
- Luz de topo (fundo escuro): `radial-gradient(at 50% -15%,rgba(205,162,155,.55) 0,transparent 62%),#0C0A12`

Onde pode: botão de ação (os dois primeiros) e fundo (os outros). No claro, as variantes vão sobre o branco quente.
Rosé e nude não são o degradê do botão de ação.
Título grande e número: não definido no DS.
Onde não pode: marrom; cônico, blob ou halo; cor fora da paleta.

## Tipografia

- Família: Silka. Reserva: Poppins, depois a fonte do sistema.
- Pesos: títulos 500, eyebrow 600, numeral 700, corpo 300.
- Título principal com tracking -0.025em; título de seção -0.02em.
- Eyebrow: peso 600, caixa alta, tracking 0.18em, na cor de destaque (rosé no escuro, roxo no claro).
- Divergência no DS: a tabela de tipografia do DS diz eyebrow na "cor lilás"; o CSS usa a cor de destaque. A ficha segue o CSS.
- Lead: peso 300, cor de apoio. Corpo: peso 300, mínimo 16 px.
- Número: peso 700, algarismos tabulares.
- Palavra realçada no título: cor de destaque.

## Logo

- Arquivos oficiais do DS (no kit, só os da Facial Academy, em `logos/`; os outros, peça o SVG a quem cuida da marca): `facialscale-logo-fundo-escuro.svg` e `facialscale-logo-fundo-claro.svg`.
- A marca é só logotipo: não existe ícone nem símbolo isolado.
- Padrão: versão colorida (degradê, SVG real), uma para fundo escuro e outra para fundo claro.
- Versões em 1 cor, de uso restrito: branco quente `#FBF6F4` sobre escuro, roxo profundo `#3E1968` sobre claro, grafite `#2B2730` para 1 cor ou impressão.
- Divergência no DS: o showcase mostra o logo 1 cor do escuro em branco quente `#FBF6F4`; tokens e CSS definem `--logo:#FFFFFF;` no escuro.
- Respiro: espaço livre ao redor maior ou igual à altura do logotipo.
- Tamanho mínimo: 120 px de largura.
- Proibido: recolorir fora das versões oficiais; distorcer, rotacionar, inclinar ou pôr sombra; versão clara sobre fundo claro.

## Contraste

Medido no showcase do DS (AA: texto 4.5:1, botão contra o fundo 3:1).

| Par | Escuro | Claro |
|---|---|---|
| Texto no fundo | 18.3:1 | 13.6:1 |
| Texto de apoio (no cartão no escuro, no fundo no claro) | 8.9:1 | 5.9:1 |
| Link no fundo | 9.4:1 | 12.7:1 |
| Rosé no fundo (no claro, a versão de texto) | 8.7:1 | 5.3:1 |
| Nude como texto | não definido no DS | 4.9:1 |
| Texto no botão (roxo no champanhe; branco no roxo) | 9.2:1 | 12.7:1 |
| Botão contra o fundo | 11.2:1 | 12.7:1 |
| Aviso legal no rodapé | 6.2:1 | não definido no DS |

## Tom e palavras

- Domínio: aceleração comercial e vendas para clínicas de Harmonização Facial. A Scale não ensina técnica; ela transforma técnica em faturamento.
- Público: profissional de HOF com clínica própria, tecnicamente excelente e travada no comercial. Trate como par capaz (CEO, ROI, previsibilidade).
- Vocabulário: arquitetura comercial, ROI, payback, caixa novo, previsibilidade, Tarefa Crítica, Teto da Cadeira, CEO da clínica, precificação, conversão, recorrência, gestão, Método FACIAL (Fisgar, Atrair, Conectar, Iniciar agendamento, Atender, Looping), Diagnóstico Estratégico.
- Diga "consultoria", nunca "mentoria".
- HOF aparece como público e contexto, nunca como conteúdo técnico ensinado.
- Nome por extenso: Facial Scale (o programa) e Facial Academy (a marca-mãe).
- Voz: técnica, direta, confiante, precisa, anti-improviso.

## Não fazer

- Marrom em qualquer lugar; fundo quente ou rosado.
- Champanhe em outra marca: ele é exclusivo da Scale.
- Cor fora das 7 institucionais.
- Texto rosé claro no tema claro (use `#8E5A50`).
- Degradê cônico, blob ou halo. Emoji como ícone.
- Infantilizar; "aprenda a aplicar com segurança", "curso de técnica básica", "fique rico", "fórmula mágica", linguagem agressiva de vendedor.
- Comparar arquétipos de profissional.
- Sem o símbolo "e comercial" (escreva "e"), sem travessão, sem hipérbole, sem "happy talk".
