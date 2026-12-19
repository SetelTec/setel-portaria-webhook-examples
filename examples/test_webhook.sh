#!/usr/bin/env bash
set -euo pipefail

BASE_URL="${SETEL_BASE_URL:-https://seu-servidor-setel}"
TOKEN="${SETEL_CAMERA_TOKEN:?Defina SETEL_CAMERA_TOKEN antes de rodar}"
ENDPOINT="${BASE_URL%/}/api/method/setel_ops.condominios_api.receber_evento_camera"

echo "1) Testando placa fictícia cadastrada (ABC-1D23):"
curl -sS -X POST "$ENDPOINT" \
  -H "Content-Type: application/json" \
  -H "X-Setel-Camera-Token: $TOKEN" \
  -d '{"placa":"ABC-1D23","direcao":"Entrada"}'
echo ""

echo "2) Testando placa fictícia não cadastrada (XYZ-9K99 -> Alerta Câmera):"
curl -sS -X POST "$ENDPOINT" \
  -H "Content-Type: application/json" \
  -H "X-Setel-Camera-Token: $TOKEN" \
  -d '{"placa":"XYZ-9K99","direcao":"Entrada"}'
echo ""
