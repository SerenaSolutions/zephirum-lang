#!/usr/bin/env bash
# Verifica um recibo Z-QEA pelo endpoint público.
# Uso: ./exemplo.sh recibo.json
set -euo pipefail
URL="https://base44.app/api/apps/6aa2fd8336c9d7fde0109e47/functions/zqeaVerify"
[ $# -ge 1 ] && CORPO=$(cat "$1") || CORPO='{"recibo":{}}'
curl -s -X POST "$URL" -H "content-type: application/json" -d "$CORPO" | python3 -m json.tool
