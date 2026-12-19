/**
 * Cliente Node.js (18+) para envio de eventos LPR / Facial ao Setel One.
 * Autenticação feita exclusivamente via header X-Setel-Camera-Token.
 *
 * Uso:
 *   SETEL_BASE_URL=https://seu-servidor-setel SETEL_CAMERA_TOKEN=SETEL-CAM-XXXX node examples/camera_webhook_client.mjs ABC-1D23
 */
const baseUrl = (process.env.SETEL_BASE_URL || "https://seu-servidor-setel").replace(/\/+$/, "");
const token = process.env.SETEL_CAMERA_TOKEN || "";
const placa = process.argv[2] || "ABC-1D23";
const direcao = process.argv[3] || "Entrada";

if (!token) {
  console.error("Defina a variável de ambiente SETEL_CAMERA_TOKEN.");
  process.exit(2);
}

const resp = await fetch(`${baseUrl}/api/method/setel_ops.condominios_api.receber_evento_camera`, {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
    "X-Setel-Camera-Token": token,
  },
  body: JSON.stringify({ placa, direcao }),
});

const data = await resp.json();
if (!resp.ok) {
  console.error(`HTTP ${resp.status}`, data);
  process.exit(1);
}

console.log(JSON.stringify(data.message || data, null, 2));
