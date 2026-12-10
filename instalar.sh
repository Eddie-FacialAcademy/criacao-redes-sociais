#!/usr/bin/env bash
# Instala o kit de criação para redes sociais no Claude Code (Windows com Git Bash ou Mac).
# Rode de novo sempre que atualizar o kit (git pull): ele só substitui o que ele mesmo instalou.
set -euo pipefail

KIT="$(cd "$(dirname "$0")" && pwd)"
SKILLS="${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills"
MARCA=".kit-criacao-redes-sociais"
mkdir -p "$SKILLS"
instaladas=(); puladas=(); avisos=()

# Nunca sobrescreve uma skill com o mesmo nome que não veio deste kit
copiar_skill() {
  local origem="$1" nome="$2" destino="$SKILLS/$2"
  if [ -d "$destino" ] && [ ! -f "$destino/$MARCA" ]; then
    puladas+=("$nome: já existe uma skill com esse nome que não é do kit; deixei a sua como está")
    return
  fi
  rm -rf "$destino"; mkdir -p "$destino"
  cp -R "$origem/." "$destino/"
  : > "$destino/$MARCA"
  instaladas+=("$nome")
}

# Skills de terceiros, baixadas da origem na versão testada (repo, commit, pasta no repo, nome)
baixar_skill() {
  local repo="$1" commit="$2" pasta="$3" nome="$4" tmp raiz
  tmp="$(mktemp -d)"
  if ! curl -fsSL "https://codeload.github.com/$repo/tar.gz/$commit" | tar -xz -C "$tmp"; then
    avisos+=("$nome: não consegui baixar de github.com/$repo (sem internet?)"); rm -rf "$tmp"; return
  fi
  raiz="$(find "$tmp" -mindepth 1 -maxdepth 1 -type d | head -1)"
  if [ "$pasta" = "." ]; then
    mkdir -p "$tmp/_so_skill"; cp "$raiz/SKILL.md" "$tmp/_so_skill/"; copiar_skill "$tmp/_so_skill" "$nome"
  else
    copiar_skill "$raiz/$pasta" "$nome"
  fi
  rm -rf "$tmp"
}

echo "1/4 Skills do kit"
for d in "$KIT"/skills/*/; do copiar_skill "${d%/}" "$(basename "$d")"; done
# o /criar acha o kit por este arquivo
if [ -d "$SKILLS/criar" ] && [ -f "$SKILLS/criar/$MARCA" ]; then
  if command -v cygpath >/dev/null 2>&1; then cygpath -w "$KIT" > "$SKILLS/criar/KIT.txt"; else echo "$KIT" > "$SKILLS/criar/KIT.txt"; fi
fi

echo "2/4 Skills de copy e design (github)"
MK=2bf95edb4ebd37198ab7fd18b99ba95c2145ec64
for s in copywriting copy-editing marketing-psychology offers; do
  baixar_skill coreyhaines31/marketingskills "$MK" "skills/$s" "$s"
done
baixar_skill blader/humanizer a32f24407364c74c812b43c15926d638bee1e072 . humanizer
baixar_skill iart-ai/freelance-motion-skills 9f294eb6df73cde7e2dea235f42275df11a16466 skills/creative-brief creative-brief
baixar_skill iart-ai/motion-design-skills b85e50c4cef5ff17aa2187a10d49d2dae9226c74 skills/color-motion color-motion

echo "3/4 Fontes da pasta Tipografias do Drive"
tipografias=""
for base in /a /b /c /d /e /f /g /h /i /j /k /l /m /n /o /p /q /r /s /t /u /v /w /x /y /z "$HOME/Library/CloudStorage"/GoogleDrive-*; do
  for drives in "Drives compartilhados" "Shared drives"; do
    for p in "$base/$drives/FA 004 - BANCO DE IMAGENS"/Conte*dos\ Instagram/Tipografias; do
      [ -d "$p" ] && { tipografias="$p"; break 3; }
    done
  done
done
if [ -n "$tipografias" ]; then
  mkdir -p "$KIT/fontes/drive"
  cp -R "$tipografias/." "$KIT/fontes/drive/"
  echo "   copiadas de: $tipografias"
  # o /criar acha os posts de referência (Design pronto) e as fotos por este arquivo
  conteudos="$(dirname "$tipografias")"
  if [ -d "$SKILLS/criar" ] && [ -f "$SKILLS/criar/$MARCA" ]; then
    if command -v cygpath >/dev/null 2>&1; then cygpath -w "$conteudos" > "$SKILLS/criar/DRIVE.txt"; else echo "$conteudos" > "$SKILLS/criar/DRIVE.txt"; fi
  fi
else
  avisos+=("Fontes do Drive: não achei a pasta Tipografias. Abra o Google Drive para computador, confira o acesso ao drive 'FA 004 - BANCO DE IMAGENS' e rode o instalador de novo.")
fi

echo "4/4 Corretor ortográfico da revisao-ptbr (opcional, precisa de Python)"
py=""
for c in python3 python; do command -v "$c" >/dev/null 2>&1 && "$c" -c "import sys" >/dev/null 2>&1 && { py="$c"; break; }; done
if [ -n "$py" ]; then
  "$py" -m pip install --user --quiet spylls python-docx >/dev/null 2>&1 || avisos+=("revisao-ptbr: o pip não instalou spylls e python-docx; a revisão funciona sem o corretor automático")
else
  avisos+=("revisao-ptbr: sem Python no computador; a revisão funciona sem o corretor automático")
fi

echo
echo "Instaladas (${#instaladas[@]}): ${instaladas[*]+"${instaladas[*]}"}"
for p in "${puladas[@]+"${puladas[@]}"}"; do echo "Pulada: $p"; done
for a in "${avisos[@]+"${avisos[@]}"}"; do echo "Aviso: $a"; done
echo
echo "Pronto. Feche e abra o Claude Code (ou rode /clear) e digite /criar."
