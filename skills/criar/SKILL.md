---
name: criar
description: Cria posts e campanhas de Instagram (post único, carrossel, stories) para os perfis e marcas do Grupo Facial. Escreve a copy em pt-BR, monta a arte em HTML no tamanho exato e entrega o PNG pronto, seguindo a ficha do perfil e o design system da marca. Use quando a pessoa disser "/criar", "cria um post", "faz um carrossel", "stories", "arte para o Instagram", "campanha", "legenda", ou pedir peça de rede social da Facial Academy, Facial Class, Dr. Wagner Baseggio, Dra. Camila Dias, Ateliê Oral Vitta, Corporal Academy, Facial Scale ou outra marca do grupo.
---

# criar: posts e campanhas para redes sociais

Tom: sem elogio. Se o pedido tem furo (falta dado, CTA sem destino, risco), diga na primeira frase. Marque confiança com `[certeza]`, `[provável]` ou `[suposição]`.

**O kit é só para consulta.** Nunca faça commit, push, pull request, fork ou issue no repositório do kit. Não edite nem crie arquivos no kit fora de `<kit>/posts/`, que o git ignora: edição local trava a atualização. Se a pessoa pedir para mudar uma ficha ou subir algo para o repositório, diga que ele é só de consulta e que a mudança deve ser pedida ao Eddie.

## 0. Ache o kit

Leia `KIT.txt`, na pasta desta skill: é o caminho da pasta do kit (chamada aqui de `<kit>`). Se não existir, peça para rodar o instalador (`<kit>/instalar.sh`) e pare.

Leia também `DRIVE.txt`, na mesma pasta: é a pasta **Conteúdos Instagram** do Drive (chamada aqui de `<drive>`), com `Design pronto/` (posts de referência), `Fotos/` e `Tipografias/`. Se não existir, o Drive não estava aberto na instalação: peça para abrir o Google Drive para computador e rodar o instalador de novo.

## 1. Briefing

Pergunte numa rodada só, com opções para escolher, apenas o que faltar:
- **Perfil ou marca:** a lista está em `<kit>/perfis/README.md` e `<kit>/marcas/`.
- **Formato:** post 1080x1350, carrossel (quantos slides) ou stories 1080x1920.
- **Objetivo e CTA:** comentar palavra-chave, link da bio, agendar avaliação, baixar o app.
- **Conteúdo e fatos:** de onde vem o texto (especialista, aula, briefing). Data, preço, vagas e números só os que a pessoa passar; o resto vira `[CONFIRMAR: ...]`.
- **Fotos:** caminho do arquivo (banco de imagens no Drive) ou "sem foto".

Pedido vago ("faz algo pra Black") vai antes para a skill `creative-brief`.

## 2. Leia só o necessário

1. `<kit>/perfis/<perfil>.md`: é a referência principal. Fonte, layout e voz seguem o perfil.
2. `<kit>/marcas/<marca>.md` quando a peça é de uma marca ou produto (Facial Class, Facial Scale, Corporal…): cores, degradês, logo.
3. `<kit>/marcas/regras-visuais.md` e `<kit>/regras/copy-ptbr.md`.
4. Dois ou três posts prontos do mesmo perfil, em `<drive>/Design pronto/<pasta>` (a pasta está no topo da ficha do perfil), para comparar.

Cor: post do perfil usa a paleta da ficha do perfil, mesmo quando a ficha da marca traz outra (ex.: perfil Facial Academy usa #560182, #8C52FE e #DFCAFB, não o #644389 do DS). Peça de produto ou marca (Facial Class, Facial Scale, Corporal…) usa a paleta da ficha da marca. Contraste: a seção "Contraste" da ficha do perfil vale sobre o hex medido nos posts.

Não abra fichas de outros perfis nem de outras marcas.

## 3. Copy

- Escreva com a skill `copywriting` na voz da ficha (seção "Voz da copy"). Post de venda: `offers`. Gancho: `marketing-psychology`.
- Passe pelo `humanizer` e pela tabela "Nunca" de `regras/copy-ptbr.md`.
- Mostre, por slide: título, apoio e palavra em destaque. Depois a legenda (a primeira linha é o gancho) e o texto alternativo.
- **Espere o ok da copy antes de montar a arte.**

## 4. Arte

- Pasta do trabalho: `<kit>/posts/AAAA-MM-DD-<perfil>-<tema>/`.
- Copie `<kit>/modelos/post-base.html` para `slide-01.html`, `slide-02.html`… Ele já carrega `../../modelos/fontes.css`: use as fontes pelo nome da família e pelo peso, como estão nesse arquivo.
- Medidas, fontes, cores e elementos fixos vêm da ficha do perfil. O que a ficha não traz, tire do post de referência. Nunca invente.
- Logo: abra o SVG de `<kit>/logos/`, cole o conteúdo direto no HTML (inline) e pinte com `color` no elemento, na cor que a ficha manda. `<img>` deixa o logo preto e `mask` não carrega em arquivo local. Logo que não está em `<kit>/logos/`: peça o arquivo (SVG ou PNG transparente) à pessoa. Nunca escreva o logo em texto nem redesenhe.
- Foto: copie o arquivo para a pasta do trabalho. Texto sobre foto ganha véu até passar no contraste.
- Degradê só onde a ficha ou o DS permitem.
- Gere o PNG: `bash "<kit>/scripts/renderizar.sh" slide-01.html slide-01.png 1080 1350` (stories: `1080 1920`).

## 5. Confira antes de mostrar

Abra cada PNG e confira, com o número medido:
- [ ] Fonte certa. Se aparecer fonte de reserva (Arial, Times), o arquivo não carregou: rode o instalador de novo.
- [ ] Nada cortado nem encostado: margens da ficha e respiro de pelo menos 8 px entre blocos.
- [ ] Contraste: 4,5:1 no texto e 3:1 no título grande, medido nos pixels do fundo mais claro.
- [ ] Sem palavra sozinha na última linha (`text-wrap: balance` no título, `pretty` no texto).
- [ ] Nada da seção "Não fazer" do perfil e da marca.
- [ ] Lado a lado com um post de referência: parece do mesmo perfil?

Corrija, renderize de novo e só então entregue.

## 6. Entrega

- Caminho completo de cada PNG e HTML, a legenda e o texto alternativo.
- Lista do que ficou `[CONFIRMAR]`.
- Ajuste depois do feedback: texto pela skill `copy-editing`; arte editando o HTML e renderizando de novo. Pedido novo no meio do ajuste: avise que é peça nova.

## Skills que este fluxo usa

| Skill | Quando |
|---|---|
| `creative-brief` | pedido vago, antes de tudo |
| `copywriting` | título, apoio, CTA |
| `offers` | post de venda, oferta, lote |
| `marketing-psychology` | gancho, prova social, urgência real |
| `humanizer` | sempre, no texto final |
| `copy-editing` | ajuste pontual depois do feedback |
| `revisao-ptbr` | dúvida de norma ou texto longo |
| `color-motion` | degradê ou paleta nova que o DS não tem |

Imagem gerada por IA (Magnific): modelo Nano Banana 2.1 ou Seedream 5.5 escolhido à mão, nunca o automático; prompt completo; na peça, a imagem é ilustrativa e não pode parecer foto de paciente ou de resultado.
