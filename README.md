# Setel Portaria — Exemplos de Integração Webhook (LPR e Facial)

Exemplos práticos para conectar câmeras **LPR (leitura de placas)** e **leitores faciais** (Intelbras, Hikvision, Control iD, Dahua ou pontes locais em Python/Node) ao endpoint de controle de acesso do **Setel One**.

> Todos os nomes, placas, unidades, tokens e identificadores deste repositório são fictícios e servem apenas para demonstração.

---

## Contrato do Webhook

- **Método:** `POST`
- **Endpoint:** `/api/method/setel_ops.condominios_api.receber_evento_camera`
- **Autenticação (Header HTTP obrigatório):**

```http
X-Setel-Camera-Token: SETEL-CAM-XXXXXXXXXXXX
```

### Payload de entrada (JSON)

**Evento LPR (leitura de placa):**
```json
{
  "placa": "ABC-1D23",
  "direcao": "Entrada",
  "observacoes": "Leitura LPR no portão principal"
}
```

**Evento de leitor facial:**
```json
{
  "face_id": "FACE-00001",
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
    "morador": "Morador de Demonstração",
    "unidade": "Unidade 000",
    "direcao": "Entrada",
    "registro": "PORT-2026-0001",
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
    "registro": "PORT-2026-0002",
    "status": "Alerta Câmera"
  }
}
```

---

## Arquivos incluídos

- [`examples/camera_webhook_client.py`](./examples/camera_webhook_client.py) — Cliente em Python (biblioteca padrão, sem dependências externas) pronto para rodar em Raspberry Pi ou mini-PC na guarita.
- [`examples/camera_webhook_client.mjs`](./examples/camera_webhook_client.mjs) — Cliente em Node.js 18+ (`fetch` nativo).
- [`examples/test_webhook.sh`](./examples/test_webhook.sh) — Script `curl` para teste rápido de placa cadastrada e placa desconhecida.
- [`schemas/camera_event.json`](./schemas/camera_event.json) — JSON Schema do corpo da requisição (exigindo `placa` ou `face_id`).

## Execução rápida

```bash
export SETEL_BASE_URL="https://seu-servidor-setel"
export SETEL_CAMERA_TOKEN="SETEL-CAM-XXXXXXXXXXXX"

python3 examples/camera_webhook_client.py --placa "ABC-1D23" --direcao "Entrada"
```

## Status

Este repositório contém exemplos de integração e contratos de payload. Ele não contém o código do servidor Setel One nem dados de produção.

Em ambientes reais, utilize HTTPS e mantenha os tokens fora do código e do controle de versão.

## Licença

MIT — Setel Tecnologia (Curitiba, PR).
