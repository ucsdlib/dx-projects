#!/usr/bin/env bash
# Dependency installer for pdf-accessibility-assistant (macOS).
# Usage:
#   install-dependencies.sh --check    print component status table, install nothing
#   install-dependencies.sh --install  install missing components (user approval assumed)
#   install-dependencies.sh --verify   verify installed components, including a tagging smoke test
set -euo pipefail

MODE="${1:---check}"

# Homebrew location: ARM prefix preferred; run under ARM even if this shell is Rosetta.
if [ -x /opt/homebrew/bin/brew ]; then
  BASE=/opt/homebrew
elif [ -x /usr/local/bin/brew ]; then
  BASE=/usr/local
else
  BASE=""
fi
ROSETTA="$(sysctl -n sysctl.proc_translated 2>/dev/null || echo 0)"
if [ -n "$BASE" ] && [ "$ROSETTA" = "1" ]; then
  BREW="arch -arm64 $BASE/bin/brew"
elif [ -n "$BASE" ]; then
  BREW="$BASE/bin/brew"
else
  BREW=""
fi

VENV="$HOME/.local/share/pdf-accessibility-assistant/venv"

ok()   { printf '  ok       %s\n' "$1"; }
miss() { printf '  MISSING  %s\n' "$1"; }

have() { command -v "$1" >/dev/null 2>&1; }

pylibs_ok() { python3 -c "import pypdf, pikepdf, fontTools" >/dev/null 2>&1; }

check_all() {
  echo "Dependency status:"
  have python3 && ok "python3 (analyzes PDFs)" || miss "python3 (analyzes PDFs) - install from https://www.python.org or Xcode tools"
  if have python3 && pylibs_ok; then ok "pypdf/pikepdf/fontTools (read tag trees, apply fixes)"; else miss "pypdf/pikepdf/fontTools - install with: python3 -m pip install pypdf pikepdf fontTools"; fi
  have verapdf && ok "veraPDF (checks the file against the accessibility standard)" || miss "veraPDF - brew install verapdf, or https://verapdf.org"
  have ocrmypdf && ok "ocrmypdf (adds a text layer to scanned PDFs)" || miss "ocrmypdf - brew install ocrmypdf, or https://ocrmypdf.readthedocs.io"
  have tesseract && ok "tesseract (the OCR engine ocrmypdf uses)" || miss "tesseract - brew install tesseract"
  have qpdf && ok "qpdf (inspects/repairs damaged PDF structure)" || miss "qpdf - brew install qpdf"
  have gs && ok "ghostscript (renders pages for visual verification)" || miss "ghostscript - brew install ghostscript"
  have java && ok "Java runtime (needed by the tagging engine)" || miss "Java - brew install openjdk@21, or https://adoptium.net"
  have opendataloader-pdf && ok "opendataloader-pdf (builds the tag tree automatically)" || miss "opendataloader-pdf - pip install opendataloader-pdf==2.4.4 (this script sets it up in a dedicated venv)"
}

brew_install() {
  local f="$1"
  if [ -z "$BREW" ]; then echo "Homebrew not found. Install from https://brew.sh, then re-run."; exit 1; fi
  if "$BASE/bin/brew" list --formula "$f" >/dev/null 2>&1; then
    echo "  already installed: $f"
  else
    $BREW install "$f"
  fi
}

install_all() {
  echo "Installing missing components (pinned where validated)..."
  for f in verapdf ocrmypdf tesseract qpdf openjdk@21 ghostscript; do
    brew_install "$f"
  done

  if ! pylibs_ok; then
    echo "Installing Python libraries..."
    python3 -m pip install pypdf pikepdf fontTools 2>/dev/null \
      || python3 -m pip install --user pypdf pikepdf fontTools 2>/dev/null \
      || python3 -m pip install --break-system-packages pypdf pikepdf fontTools
  fi

  if ! have java && [ -x "$BASE/opt/openjdk@21/bin/java" ] && [ -w "$BASE/bin" ]; then
    ln -sf "$BASE/opt/openjdk@21/bin/java" "$BASE/bin/java"
  fi
  if ! have java; then
    echo "NOTE: java still not on PATH. If $BASE/bin is not writable, add this to your PATH manually:"
    echo "  $BASE/opt/openjdk@21/bin"
  fi

  if ! have opendataloader-pdf; then
    echo "Setting up opendataloader-pdf 2.4.4 in a dedicated venv..."
    mkdir -p "$(dirname "$VENV")"
    [ -d "$VENV" ] || python3 -m venv "$VENV"
    "$VENV/bin/pip" install --quiet opendataloader-pdf==2.4.4
    if [ -n "$BASE" ] && [ -w "$BASE/bin" ]; then
      ln -sf "$VENV/bin/opendataloader-pdf" "$BASE/bin/opendataloader-pdf"
    elif [ -d "$HOME/.local/bin" ] || mkdir -p "$HOME/.local/bin"; then
      ln -sf "$VENV/bin/opendataloader-pdf" "$HOME/.local/bin/opendataloader-pdf"
      case ":$PATH:" in
        *":$HOME/.local/bin:"*) ;;
        *) echo "NOTE: add $HOME/.local/bin to your PATH to use opendataloader-pdf (not done automatically)." ;;
      esac
    fi
  fi
}

verify_all() {
  echo "Verifying components:"
  python3 -c "import pypdf; print('  pypdf', pypdf.__version__)"
  have verapdf && verapdf --version | head -1
  have java && java -version 2>&1 | head -1
  have qpdf && qpdf --version | head -1
  have opendataloader-pdf && echo "  opendataloader-pdf CLI found"
  echo "Tagging smoke test (tag a blank page with the engine):"
  SMOKE="$(mktemp -d)"
  python3 - "$SMOKE" <<'PY'
import sys
from pypdf import PdfWriter
w = PdfWriter()
w.add_blank_page(width=612, height=792)
with open(sys.argv[1] + "/blank.pdf", "wb") as f:
    w.write(f)
PY
  if have opendataloader-pdf; then
    opendataloader-pdf -o "$SMOKE/out" -f tagged-pdf "$SMOKE/blank.pdf" >/dev/null 2>&1 \
      && [ -f "$SMOKE/out/blank_tagged.pdf" ] \
      && echo "  smoke test passed: engine produced a tagged PDF" \
      || { echo "  smoke test FAILED"; exit 1; }
  else
    echo "  opendataloader-pdf not on PATH; skipped"
  fi
  rm -r "$SMOKE"
}

case "$MODE" in
  --check)  check_all ;;
  --install) install_all; echo; check_all ;;
  --verify) verify_all ;;
  *) echo "Usage: $0 --check | --install | --verify"; exit 1 ;;
esac
