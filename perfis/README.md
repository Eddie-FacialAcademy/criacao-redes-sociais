# Perfis de Instagram

Estilo medido dos posts que a equipe de social media já publica. Os posts prontos são a referência oficial. Cada arquivo traz grade em px (canvas 1080x1350), fontes por papel, hex com contagem de posts, elementos fixos, tipos de post e voz da copy.

| Perfil | Arroba | Fonte de título | Cor-base | Formato dominante |
|---|---|---|---|---|
| [Facial Academy](facial-academy.md) | @facial.academy (citada num post da Camila Dias; não aparece nos posts da própria Facial) | PlacardNextMedium.TTF, caixa alta, -0,054 em [certeza] | roxo #560182, violeta #8C52FE, lilás #DFCAFB | feed 1080x1350 em carrossel (69%), stories (31%) |
| [Dr. Wagner Baseggio](wagner-baseggio.md) | não aparece nos posts | AppliedSansProBold.TTF e AppliedSansProMedium.TTF, frase normal [certeza na série "acho chic", provável no resto] | preto #000000, texto #FCFCFC, lavanda #C6CEF5 | feed 1080x1350 em carrossel (82%), stories (18%) |
| [Dra. Camila Dias](camila-dias.md) | não aparece nos posts | grotesca pesada de pontas arredondadas, caixa baixa; família não confirmada, mais perto na pasta: AppliedSansProBold.TTF [suposição] | lilás #B294CA, creme #F2F1EA, lilás-claro #E2CBF6 | feed 1080x1350 em carrossel (100%) |
| [Ateliê Oral Vitta](atelie-oral-vitta.md) | não aparece nos posts (logo "ATELIÊ ORAL VITTA") | Editor'sNote-Extralight.otf com itálico, -0,08 em [certeza] | sálvia #B8B7A6, off-white #F9F9F9, oliva #797668 | feed 1080x1350 (100%) |

## Como foi medido

- As quatro pastas têm 789 arquivos: 774 imagens, lidas com Python e PIL, e 15 vídeos .MOV na pasta do Wagner, que ficaram de fora. Formatos e contagens vêm de todas as imagens. Os hex exatos vêm da contagem de pixels de cada post.
- Fonte: a mesma palavra do post foi renderizada com cada arquivo da pasta Tipografias (TT Commons Pro, Placard Next, Applied Sans Pro, Editor's Note) e com a Silka. A versal ou a altura-x foi casada com a do post, o tracking foi ajustado pela largura e ganhou a fonte que cobria mais a máscara do texto. A espessura de haste desempatou o peso.
- Os tamanhos em px são font-size de CSS: altura medida dividida pela proporção de versal da fonte (Placard 0,821; TT Commons 0,63; Applied Sans 0,712; Editor's Note 0,728; altura-x da Editor's Note 0,5).
- O tracking é estimado sem kerning (a medição não aplica kerning GPOS). Trate o valor como ponto de partida e ajuste olhando lado a lado.

## Limites

- As pastas "Bootzy Tm" e "Chalkduster" da pasta Tipografias estão vazias. O texto manuscrito ou de máquina de escrever dos perfis de professor não foi identificado.
- Os stories da Facial e do Wagner usam fonte e figurinha nativas do Instagram, que não estão na pasta [provável].
- Wagner é todo em JPG: os hex dele têm tolerância de cerca de 6 por canal.
- Nenhum outro perfil entrou. As pastas de Corporal Academy, Facial Premium e as demais da social media têm no máximo 10 imagens por pasta, e são fotos cruas ou vídeos, não posts finalizados.
