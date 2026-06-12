#!/usr/bin/env bash
# Rebuild the thesis PDF from may22-master.md.
# Edit thesis.css to tune typography. Re-run this script.
# Requires: pandoc + weasyprint + Inter (installed in ~/Library/Fonts)

set -e
cd "$(dirname "$0")"

OUT="writings/may22-master.pdf"

pandoc writings/may22-master.md \
  --resource-path=writings \
  --pdf-engine=weasyprint \
  --css=thesis.css \
  --standalone \
  --metadata title="Già abbastanza" \
  --metadata subtitle="Already Enough · Self-Improvement Applications and the Manufacture of Deficit" \
  --metadata author="Efe Eren Can Bakir · MSc Design, Politecnico di Milano" \
  --metadata date="June 2026" \
  -o "$OUT" 2>&1 | grep -v "WARNING.*\(gap\|overflow-x\|default\.css\)" || true

if [ -f "$OUT" ]; then
  PAGES=$(pdfinfo "$OUT" 2>/dev/null | awk '/^Pages:/ {print $2}')
  SIZE=$(du -h "$OUT" | cut -f1)
  echo "OK · $OUT · $PAGES pages · $SIZE"
else
  echo "FAILED · output file not produced"
  exit 1
fi
