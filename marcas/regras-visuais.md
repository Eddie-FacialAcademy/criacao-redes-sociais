# Regras visuais de todas as marcas

Valem para qualquer post, de qualquer marca. A ficha de cada marca traz os valores; aqui ficam as regras. Onde a regra vem do playbook das landings, ela foi escrita para páginas e vale aqui por analogia.

## Princípio

- Nada decorativo por decoração: cada efeito tem que mostrar alguma coisa (o produto, a prática, a data, o preço).
- Dado inventado não entra: o que faltar vira pergunta, não texto provisório. Afirmação só com prova.

## Degradê

- Só cores da paleta da marca, em malhas (radiais com vários pontos) e lineares. Nunca cônico, blob ou halo.
- Onde pode:
  - Botão de ação: degradê de 120°, com brilho de 1 px no topo (`inset 0 1px 0 rgba(255,255,255,.2)`) e sombra colorida embaixo.
  - Número grande (contador, como "+300"), só nas landings da Facial e da Corporal: degradê vertical do branco para o lilás ou o coral, aplicado no texto. Nas outras marcas: não definido no DS.
  - Luz de fundo: manchas radiais largas e suaves, nunca faixas, fora do centro.
  - Caixa de destaque: um radial no canto, sobre o fundo do cartão.
- Onde não pode: texto pequeno, rótulo ou eyebrow (vira "parede de roxo" e reprova no contraste); texto corrido.
- Realce de palavra no título: uma palavra-chave em cor, no máximo uma por título.

## Contraste nos dois temas

- Texto: no mínimo 4.5:1 (texto grande, 3:1).
- Botão e componente contra o fundo: no mínimo 3:1.
- Confira no tema escuro e no claro. Cor de destaque como texto no claro usa a versão escurecida (`-ink`); a cor cheia clara reprova.
- Botão escuro tem que se destacar do fundo: roxo sobre roxo apaga. No escuro, o botão usa um tom mais claro.

## Ponta clara do degradê

- Com texto branco sobre degradê, conta-se sempre a ponta mais clara.
- No degradê do botão, as duas pontas passam 3:1 contra o fundo e contra o cartão, e o texto passa 4.5:1 nas duas.
- Texto sobre degradê radial: medir pelo pixel real atrás do texto, não pela parada de cor.
- Degradê do rosa para o vermelho em número ou preço (Corporal): a ponta escura fica mais clara que `#D6515C`, por exemplo `#F07682`. Pílulas, caixas e formas ficam com as cores originais.

## Fundo

- Fundo nunca em branco puro nem preto puro: no claro, `#FAFAFA` ou o off-white da marca; no escuro, o quase-preto da marca.
- `#FFFFFF` e `#000000` só em texto, no logo e na documentação da paleta.

## Logo

- Use sempre o SVG real da marca, baixado do DS. Nunca recrie, redesenhe ou recolora o logo.
- Recriar inclui recompor o logotipo digitando o nome em Silka: o logotipo é desenho.
- Cada marca define versões, cores por fundo, respiro e tamanho mínimo na própria ficha.

## Cores compartilhadas e exclusivas

- Acentos compartilhados do grupo: dourado claro `#FFE4A4`, rosa claro `#FFB1BD`, pêssego `#FFCA9B`. A Facial Premium não usa esses acentos.
- No tema claro, dourado e rosa como texto viram `#7A5A0E` e `#B04A5E`.
- Champanhe `#E1C9AC` é exclusivo da Facial Scale. Petróleo `#00717F` é exclusivo da Facial Premium.

## Tipografia

- Silka é a base de todos os DS de marca; Poppins é a reserva, depois a fonte do sistema.
- Outra fonte numa marca só com revisão do design. Página antiga em Poppins não é decisão de marca.
- SangBleu não está em nenhum DS de marca; aparece nos livros. Na SangBleu Kingdom Light Italic, use a cópia reparada `SangBleuKingdom-LightItalic-reparada.otf`, nunca a versão Trial: a original licenciada perde H, L e Í nos apps da Adobe, e a Trial troca Á, Ô e Ç pela letra sem acento e não tem os algarismos de 1 a 9.

## Ícones

- Phosphor, peso Thin, na cor do texto. Nunca emoji como ícone.
- Cor nunca comunica sozinha: estado sempre com ícone e texto.

## Texto

- pt-BR. Sem travessão, sem o símbolo "e comercial" (escreva "e"), sem hipérbole, sem "happy talk".
- Botão diz a ação concreta, nunca "Saiba mais".
- Cada marca fala só do próprio domínio; na dúvida, use o termo neutro.
