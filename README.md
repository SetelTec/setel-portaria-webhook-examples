# Setel Portaria — Exemplos de Integração Webhook (LPR e Facial)

Exemplos práticos para conectar câmeras **LPR (leitura de placas)** e **leitores faciais** (Intelbras, Hikvision, Control iD, Dahua ou pontes locais em Python/Node) ao endpoint de controle de acesso do **Setel One**.

> Este repositório reúne apenas clientes de exemplo e contratos JSON públicos. O servidor ERP/SaaS principal é proprietário.

---

## Contrato do Webhook

- **Método:** `POST`
- **Endpoint:** `/api/method/setel_ops.condominios_api.receber_evento_camera`
- **Autenticação:** `token` único por câmera no corpo JSON ou via header `X-Setel-Camera-Token`

### Payload de entrada (JSON)

```json
{
  "token": "SETEL-CAM-XXXXXXXXXXXX",
  "placa": "QZA-8E21",
  "direcao": "Entrada",
  "observacoes": "Leitura LPR Portão Principal"
}
```

Para leitores faciais, envie `face_id` no lugar (ou junto) de `placa`:

```json
{
  "token": "SETEL-CAM-XXXXXXXXXXXX",
  "face_id": "FACE-00102",
  "direcao": "Entrada"
}
```

### Respostas possíveis

**Morador autorizado (aciona relé do portão):**
```json
{
  "message": {
    "ok": true,
    "autorizado": true,
    "acionar_rele": true,
    "morador": "João Paulo Silva",
    "unidade": "Bloco A · Apto 302",
    "direcao": "Entrada",
    "registro": "PORT-2026-0042",
    "status": "Acesso Automático"
  }
}
```

**Placa ou rosto não cadastrado (gera alerta imediato na tela do porteiro):**
```json
{
  "message": {
    "ok": true,
    "autorizado": false,
    "acionar_rele": false,
    "motivo": "Placa ou face não cadastrada — alerta enviado à portaria",
    "direcao": "Entrada",
    "registro": "PORT-2026-0043",
    "status": "Alerta Câmera"
  }
}
```

---

## Arquivos incluídos

- [`examples/camera_webhook_client.py`](./examples/camera_webhook_client.py) — Cliente em Python (biblioteca padrão, sem dependências externas) pronto para rodar em Raspberry Pi / mini-PC na guarita.
- [`examples/camera_webhook_client.mjs`](./examples/camera_webhook_client.mjs) — Cliente em Node.js 18+ (`fetch` nativo).
- [`examples/test_webhook.sh`](./examples/test_webhook.sh) — Script `curl` para teste rápido de placa autorizada e placa desconhecida.
- [`schemas/camera_event.json`](./schemas/camera_event.json) — JSON Schema do payload esperado.

## Execução rápida

```bash
export SETEL_BASE_URL="https://seu-servidor-setel"
export SETEL_CAMERA_TOKEN="SETEL-CAM-XXXXXXXXXXXX"

python3 examples/camera_webhook_client.py --placa "QZA-8E21" --direcao "Entrada"
```

## Licença

MIT — Setel Tecnologia (Curitiba, PR).
