#!/usr/bin/env bash
# Build PDF versions of the supplementary delivery documents.
# Run from repo root.

set -e
cd "$(dirname "$0")"

for doc in artifact_outcomes supervisor_responses; do
  OUT="deliveries/${doc}.pdf"
  pandoc "writings/${doc}.md" \
    --pdf-engine=weasyprint \
    --css=supplementary.css \
    --standalone \
    -o "$OUT" 2>&1 | grep -v "WARNING.*\(gap\|overflow-x\|default\.css\)" || true

  if [ -f "$OUT" ]; then
    PAGES=$(pdfinfo "$OUT" 2>/dev/null | awk '/^Pages:/ {print $2}')
    SIZE=$(du -h "$OUT" | cut -f1)
    echo "OK · $OUT · $PAGES pages · $SIZE"
  else
    echo "FAILED · $OUT not produced"
    exit 1
  fi
done
