#!/usr/bin/env bash
set -euo pipefail

BASE_URL="${SETEL_BASE_URL:-http://127.0.0.1:8080}"
TOKEN="${SETEL_CAMERA_TOKEN:?Defina SETEL_CAMERA_TOKEN antes de rodar}"
ENDPOINT="${BASE_URL%/}/api/method/setel_ops.condominios_api.receber_evento_camera"

echo "1) Testando placa cadastrada (QZA-8E21):"
curl -sS -X POST "$ENDPOINT" \
  -H "Content-Type: application/json" \
  -H "X-Setel-Camera-Token: $TOKEN" \
  -d "{\"token\":\"$TOKEN\",\"placa\":\"QZA-8E21\",\"direcao\":\"Entrada\"}"
echo ""

echo "2) Testando placa não cadastrada (XYZ-9999 -> Alerta Câmera):"
curl -sS -X POST "$ENDPOINT" \
  -H "Content-Type: application/json" \
  -H "X-Setel-Camera-Token: $TOKEN" \
  -d "{\"token\":\"$TOKEN\",\"placa\":\"XYZ-9999\",\"direcao\":\"Entrada\"}"
echo ""
