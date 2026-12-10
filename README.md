# Kit de criação para redes sociais

Kit da equipe de social media do Grupo Facial para criar posts, carrosséis e stories com o Claude Code no VS Code. Você digita `/criar`, conta o que precisa, aprova o texto e recebe o PNG pronto no tamanho do Instagram, com a fonte, as cores e o layout do perfil.

A referência de estilo são os posts que a equipe já publica (pasta **Conteúdos Instagram > Design pronto**, no drive compartilhado FA 004). Os design systems das marcas entram com cores, degradês, logo e regras de contraste.

> **Este repositório é só para consulta.** Ninguém sobe nada aqui: post, foto, fonte, ficha nova ou ajuste. Nada de commit, push, pull request, fork ou issue, nem pelo Claude. Também não edite os arquivos do kit no seu computador, porque isso trava a atualização. Os seus posts ficam na pasta `posts/` do kit, que o git ignora. Precisa mudar uma ficha ou incluir um perfil? Peça ao Eddie.

## O que tem aqui

| Pasta | O que é |
|---|---|
| `skills/criar` | o comando `/criar`: briefing, texto, arte, PNG e conferência |
| `skills/revisao-ptbr` | revisão de português (Acordo de 1990, crase, concordância) |
| `perfis/` | uma ficha por perfil do Instagram: fontes, cores, medidas, tipos de post e voz do texto |
| `marcas/` | uma ficha por marca e por design system: cores, degradês, tipografia, logo, contraste |
| `regras/copy-ptbr.md` | regras de texto que valem para todos os perfis |
| `modelos/` | o HTML base do post e o `fontes.css` com todas as fontes |
| `logos/` | logos em SVG para colar no HTML (por enquanto, Facial Academy) |
| `fontes/silka` | a Silka (Light a Bold) |
| `scripts/renderizar.sh` | transforma o HTML em PNG no tamanho exato |
| `instalar.sh` | instala tudo no seu Claude Code |

## Instalar (uma vez)

Antes, confira:
1. **VS Code com a extensão Claude Code**, já logada na sua conta.
2. **Google Drive para computador** aberto, com a conta da empresa e acesso ao drive compartilhado **FA 004 - BANCO DE IMAGENS**. É de lá que vêm as fontes e as fotos.
3. **Google Chrome** instalado. No Windows, o Edge que já vem no sistema também serve.
4. **Windows:** o Git, que o Claude Code já pede na instalação. **Mac:** nada a mais.

Depois, abra o Claude Code no VS Code e cole esta mensagem:

```text
Clone https://github.com/Eddie-FacialAcademy/criacao-redes-sociais na minha pasta de usuário, numa pasta chamada criacao-redes-sociais, e rode o instalar.sh de lá com bash. Me mostre o resumo que ele imprimir.
```

Se preferir rodar você mesma, no terminal (Git Bash no Windows, Terminal no Mac):

```bash
git clone https://github.com/Eddie-FacialAcademy/criacao-redes-sociais ~/criacao-redes-sociais
bash ~/criacao-redes-sociais/instalar.sh
```

Feche e abra o Claude Code. Digite `/criar` para conferir.

O instalador:
- copia as skills do kit e baixa as outras 7 da origem, sempre na mesma versão testada;
- copia as fontes da pasta **Tipografias** do Drive para `fontes/drive/`, que fica só no seu computador;
- instala o corretor ortográfico da `revisao-ptbr`, se o computador tiver Python (sem Python, ela funciona sem o corretor automático);
- **nunca apaga uma skill sua:** se você já tiver uma skill com o mesmo nome, ele avisa ("Pulada") e deixa a sua.

## Atualizar

Quando o Eddie avisar que o kit mudou, peça ao Claude ou rode:

```bash
git -C ~/criacao-redes-sociais pull
bash ~/criacao-redes-sociais/instalar.sh
```

## Usar o /criar

Exemplos de pedido:

```text
/criar carrossel de 5 slides para a Camila sobre diluição do Sculptra, CTA comente APP25
/criar stories da Facial Academy avisando o último dia do lote, sem foto
/criar post do Ateliê Oral Vitta sobre o Plasma IQ com a foto que está em Fotos > CAMILA DIAS > CLÍNICA
```

O que acontece:
1. **Briefing:** o Claude pergunta só o que faltar (perfil, formato, objetivo, CTA, fotos). Data, preço e vagas que você não passar viram `[CONFIRMAR: ...]`, nunca número inventado.
2. **Texto:** ele mostra título, apoio e destaque de cada slide, a legenda e o texto alternativo. **Nada de arte antes do seu ok no texto.**
3. **Arte:** monta cada slide em HTML com as fontes e as medidas da ficha do perfil e gera o PNG.
4. **Conferência:** abre cada PNG e confere fonte, margens, contraste, palavra sozinha na última linha e as regras de "Não fazer" do perfil. Corrige antes de te mostrar.
5. **Entrega:** caminho de cada PNG, a legenda e o texto alternativo. Os arquivos ficam em `criacao-redes-sociais/posts/<data>-<perfil>-<tema>/`.

Para ajustar, peça direto: "troca o título do slide 2 por …", "deixa a foto mais escura", "faz a versão stories". O HTML de cada slide fica na pasta, então dá para refazer o PNG em segundos.

## Skills instaladas

Poucas skills públicas tratam de post estático. A maior parte do conhecimento de design deste kit está nas fichas de `perfis/` e `marcas/`, que o `/criar` lê. As skills abaixo cuidam do texto, do briefing e da cor.

| Skill | O que é | Para que serve no post | Origem |
|---|---|---|---|
| `criar` | roteiro completo de criação de post | o comando principal; chama as outras na hora certa | este kit |
| `copywriting` | escreve e reescreve texto de marketing, com prova colada em cada afirmação | título, apoio e CTA | coreyhaines31/marketingskills (MIT) |
| `copy-editing` | edita texto que já existe, em ajuste pontual ou revisão completa | "troca só esse título" depois do feedback | coreyhaines31/marketingskills (MIT) |
| `marketing-psychology` | catálogo de vieses e modelos mentais aplicados ao caso | gancho, prova social, urgência que é real | coreyhaines31/marketingskills (MIT) |
| `offers` | diagnostica a oferta (valor, bônus, garantia, escassez, preço) | post de venda, virada de lote, campanha | coreyhaines31/marketingskills (MIT) |
| `humanizer` | tira as marcas de texto de IA sem mudar fatos | todo texto final | blader/humanizer (MIT) |
| `revisao-ptbr` | revisão pelo Acordo de 1990 e pela norma-padrão, só com regra citada | dúvida de crase, hífen e concordância; legenda longa | este kit |
| `creative-brief` | transforma pedido vago em briefing de uma página | "faz algo pra Black" antes de começar | iart-ai/freelance-motion-skills (MIT) |
| `color-motion` | paleta em OKLCH e degradê sem meio acinzentado | quando a peça precisa de degradê que o DS não tem | iart-ai/motion-design-skills (MIT) |

### Opcionais (instalação à parte)

| Skill | O que é | Como instalar |
|---|---|---|
| `ui-ux-pro-max` (`banner-design`, `design`) | gera opções de banner em HTML no tamanho de cada rede e peças de identidade | no Claude Code: `/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill` e depois `/plugin install ui-ux-pro-max@ui-ux-pro-max-skill` |
| Magnific (conector) | gera e edita imagem | precisa de conta no Magnific; peça ao Eddie para ligar. Use o modelo Nano Banana 2.1 ou Seedream 5.5 escolhido à mão, nunca o automático |

Para Reels e vídeo existe outro conjunto de skills; peça ao Eddie se for usar.

## Perfis e marcas

**O perfil manda no post.** Fonte, layout, cores e voz seguem a ficha do perfil, inclusive no perfil Facial Academy, cujo roxo do feed (#560182) é diferente do roxo do DS (#644389). A ficha da marca entra quando a peça é de um produto ou de uma marca (Facial Class, Facial Scale, Corporal…): cores, degradês e logo. O contraste mínimo vale sempre, e a seção "Contraste" de cada ficha diz o que trocar quando a cor do post não passa.

- Perfis: [perfis/README.md](perfis/README.md)
- Marcas e design systems: pasta [marcas/](marcas/)
- Regras visuais de todas as marcas: [marcas/regras-visuais.md](marcas/regras-visuais.md)
- Regras de texto: [regras/copy-ptbr.md](regras/copy-ptbr.md)

## Fontes

- **Silka** (Light, Regular, Medium, SemiBold, Bold) vem no kit, em `fontes/silka`.
- **Placard Next, TT Commons, Applied Sans, Editors Note e SangBleu Kingdom** ficam na pasta **Tipografias** do Drive (FA 004 > Conteúdos Instagram). O instalador copia para `fontes/drive/`.
- As fontes do Drive são licenciadas para a empresa. **Não envie a freelancer, agência ou cliente, nem publique.** A SangBleu tem o aviso na própria pasta.
- No HTML, use pelo nome da família e pelo peso, como estão em [modelos/fontes.css](modelos/fontes.css). Ex.: `font-family: "Placard Next"; font-weight: 500;` (título da Facial Academy).

## Regras que valem sempre

- Nunca inventar dado: preço, data, vagas, número, depoimento. Na falta, `[CONFIRMAR: ...]` e pergunta.
- Contraste medido: 4,5:1 no texto, 3:1 no título grande. Texto sobre foto ganha véu.
- Degradê só em título grande, número ou botão; nunca em texto pequeno.
- Foto integrada ao fundo, sem caixa em volta; respiro de pelo menos 8 px entre blocos.
- Texto sem marcas de IA: sem travessão, sem "&", sem "transforme/eleve/potencialize", sem "não é X, é Y".
- Toda arte sai com texto alternativo.

## Problemas comuns

| Problema | O que fazer |
|---|---|
| `/criar` não aparece | Feche e abra o Claude Code. Se continuar, rode o instalador de novo e leia o resumo. |
| O resumo diz "Pulada: criar" | Você já tem uma skill `criar` sua. Renomeie a sua pasta em `~/.claude/skills/` e rode o instalador de novo. |
| O PNG saiu com Arial ou Times | As fontes do Drive não foram copiadas. Abra o Google Drive para computador, espere sincronizar e rode o instalador de novo. |
| "Não achei Chrome nem Edge" | Instale o Google Chrome. |
| O texto saiu com cara de IA | Peça "passa pelo humanizer e confere a tabela Nunca do copy-ptbr". |

## Para quem mantém o kit

- Só o Eddie altera o repositório. A equipe só lê (ver o aviso no topo).
- As fichas são Markdown: edite, faça commit e avise a equipe para atualizar.
- As versões das skills de terceiros estão fixas no `instalar.sh`. Para subir uma versão, troque o commit e teste antes.
- **O repositório é público.** Não coloque foto de paciente ou aluna, print de conversa, preço, dado interno nem fonte paga além da Silka.
