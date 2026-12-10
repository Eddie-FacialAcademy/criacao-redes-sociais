#!/usr/bin/env bash
# Gera o PNG de um post a partir do HTML, no tamanho exato, com o Chrome ou o Edge sem janela.
# Uso: bash renderizar.sh caminho/slide-01.html caminho/slide-01.png [largura] [altura]
# Padrão 1080x1350 (feed). Stories e Reels: 1080 1920.
set -euo pipefail

html="${1:?informe o arquivo .html}"
png="${2:?informe o arquivo .png de saída}"
largura="${3:-1080}"
altura="${4:-1350}"
[ -f "$html" ] || { echo "Não achei o arquivo $html"; exit 1; }

absoluto() { (cd "$(dirname "$1")" && printf '%s/%s' "$(pwd)" "$(basename "$1")"); }
html_abs="$(absoluto "$html")"
mkdir -p "$(dirname "$png")"
png_abs="$(absoluto "$png")"

# No Windows (Git Bash) o navegador precisa de caminho do Windows
if command -v cygpath >/dev/null 2>&1; then
  html_arg="$(cygpath -w "$html_abs")"
  png_arg="$(cygpath -w "$png_abs")"
  locais=("/c/Program Files/Google/Chrome/Application/chrome.exe"
          "/c/Program Files (x86)/Google/Chrome/Application/chrome.exe"
          "$(cygpath -u "${LOCALAPPDATA:-C:/}")/Google/Chrome/Application/chrome.exe"
          "/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
          "/c/Program Files/Microsoft/Edge/Application/msedge.exe")
else
  html_arg="$html_abs"
  png_arg="$png_abs"
  locais=("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
          "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"
          "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser"
          "$(command -v google-chrome || true)" "$(command -v chromium || true)")
fi

navegador=""
for c in "${locais[@]}"; do
  if [ -n "$c" ] && [ -f "$c" ]; then navegador="$c"; break; fi
done
[ -n "$navegador" ] || { echo "Não achei Chrome nem Edge. Instale o Google Chrome e rode de novo."; exit 1; }

perfil="$(mktemp -d)"
trap 'rm -rf "$perfil"' EXIT
rm -f "$png_abs"

# Perfil temporário: não mexe no navegador que a pessoa está usando
"$navegador" --headless=new --disable-gpu --disable-lcd-text --hide-scrollbars --force-device-scale-factor=1 \
  --window-size="$largura,$altura" --virtual-time-budget=4000 \
  --user-data-dir="$perfil" --screenshot="$png_arg" "$html_arg" >/dev/null 2>&1 || true

[ -s "$png_abs" ] || { echo "O navegador não gerou o PNG. Abra o HTML no navegador para ver o erro."; exit 1; }
echo "OK: $png_abs (${largura}x${altura})"
