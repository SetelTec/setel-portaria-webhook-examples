#!/usr/bin/env python3
"""Cliente de exemplo (Python stdlib) para enviar eventos de câmera LPR ou leitor facial ao Setel One.

Uso:
  export SETEL_BASE_URL="https://seu-servidor-setel"
  export SETEL_CAMERA_TOKEN="SETEL-CAM-XXXXXXXXXXXX"
  python3 examples/camera_webhook_client.py --placa ABC-1D23 --direcao Entrada
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.request


ENDPOINT_PATH = "/api/method/setel_ops.condominios_api.receber_evento_camera"


def send_camera_event(base_url: str, token: str, placa: str = "", face_id: str = "", direcao: str = "Entrada", obs: str = "") -> dict:
    url = base_url.rstrip("/") + ENDPOINT_PATH
    payload = {"direcao": direcao}
    if placa:
        payload["placa"] = placa
    if face_id:
        payload["face_id"] = face_id
    if obs:
        payload["observacoes"] = obs

    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=body,
        method="POST",
        headers={
            "Content-Type": "application/json",
            "X-Setel-Camera-Token": token,
        },
    )
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> int:
    parser = argparse.ArgumentParser(description="Envia evento LPR/Facial para o webhook do Setel One")
    parser.add_argument("--url", default=os.getenv("SETEL_BASE_URL", "https://seu-servidor-setel"))
    parser.add_argument("--token", default=os.getenv("SETEL_CAMERA_TOKEN", ""))
    parser.add_argument("--placa", default="", help="Placa detectada pela câmera LPR (ex: ABC-1D23)")
    parser.add_argument("--face-id", default="", help="ID facial detectado pela controladora (ex: FACE-00001)")
    parser.add_argument("--direcao", default="Entrada", choices=["Entrada", "Saída"])
    parser.add_argument("--obs", default="", help="Observação opcional")
    args = parser.parse_args()

    if not args.token:
        print("Erro: informe --token ou defina SETEL_CAMERA_TOKEN.", file=sys.stderr)
        return 2
    if not args.placa and not args.face_id:
        print("Erro: informe --placa ou --face-id.", file=sys.stderr)
        return 2

    try:
        res = send_camera_event(args.url, args.token, args.placa, args.face_id, args.direcao, args.obs)
        msg = res.get("message", res)
        print(json.dumps(msg, indent=2, ensure_ascii=False))
        if msg.get("acionar_rele"):
            print("-> AÇÃO LOCAL: acionar relé do portão.")
        else:
            print("-> AÇÃO LOCAL: manter portão fechado (alerta enviado à portaria).")
        return 0
    except urllib.error.HTTPError as exc:
        print(f"HTTP {exc.code}: {exc.read().decode('utf-8', errors='ignore')}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
