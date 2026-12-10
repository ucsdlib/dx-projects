#!/bin/bash
# Probe driver: auto-tag + Tier 1 + veraPDF for one specimen.
# Usage: run_probe.sh <pristine.pdf> <stem> [title] [lang]
set -e
export JAVA_HOME="$PWD/jdk-21.0.13.1+2/Contents/Home"
export PATH="$JAVA_HOME/bin:$PATH"

PRISTINE="$1"; STEM="$2"; TITLE="$3"; LANGVAL="$4"
cp "$PRISTINE" "$STEM.pdf"
echo "== tagging $STEM"
venv/bin/opendataloader-pdf -o . -f tagged-pdf "$STEM.pdf" 2>&1 | grep -E "Created|ERROR" || true

EXTRA_ARGS=()
[ -n "$TITLE" ] && EXTRA_ARGS+=(--title "$TITLE")
[ -n "$LANGVAL" ] && EXTRA_ARGS+=(--lang "$LANGVAL")

echo "== tier1 extras"
python3 apply_tier1_probe.py "${STEM}_tagged.pdf" "${STEM}_tier1.pdf" "${EXTRA_ARGS[@]}" > /dev/null

echo "== verapdf stages"
verapdf --flavour ua1 --format json "$STEM_tagged.pdf" > "$STEM.verapdf-tagged.json" 2>/dev/null || true
verapdf --flavour ua1 --format json "$STEM_tier1.pdf" > "$STEM.verapdf-tier1.json" 2>/dev/null || true

for stage in tagged tier1; do
  python3 - "$STEM.$stage" "$STEM.verapdf-$stage.json" <<'EOF'
import json, sys
stem, path = sys.argv[1], sys.argv[2]
try:
    d = json.load(open(path))
    res = d['report']['jobs'][0]['validationResult'][0]
    det = res['details']
    print(f"{stem}: compliant={res['compliant']} rules_failed={det['failedRules']} checks_failed={det['failedChecks']}")
except Exception as e:
    print(f"{stem}: VALIDATION ERROR {e}")
EOF
done
