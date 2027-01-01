# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 Serena Quantum Solutions
"""Space público: verifica recibo Z-QEA chamando o endpoint do projeto."""
import json, os, urllib.request, gradio as gr

ENDPOINT = os.environ.get(
    "ZQEA_ENDPOINT",
    "https://base44.app/api/apps/6aa2fd8336c9d7fde0109e47/functions/zqeaVerify",
)

def verificar(texto: str):
    if not texto.strip():
        return "REFUSED", "cole o JSON do recibo", ""
    try:
        corpo = json.loads(texto)
    except Exception as e:
        return "REFUSED", f"JSON invalido: {e}", ""
    req = urllib.request.Request(ENDPOINT, data=json.dumps(corpo).encode(), method="POST")
    req.add_header("content-type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            d = json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        d = json.loads(e.read().decode())
    return (
        d.get("veredito", "REFUSED"),
        d.get("nota") or d.get("motivo") or "",
        json.dumps(d, indent=2, ensure_ascii=False),
    )

with gr.Blocks(title="Z-QEA Verify") as demo:
    gr.Markdown("# Verificador de recibo Z-QEA\nSHA3-256 com canonicalização JCS. Devolve INTEGRAL, VIOLADO ou REFUSED.")
    entrada = gr.Textbox(label="Recibo (JSON)", lines=12, placeholder='{"recibo": {"selo": "...", ...}}')
    botao = gr.Button("Verificar", variant="primary")
    veredito = gr.Textbox(label="Veredito", interactive=False)
    motivo = gr.Textbox(label="Nota", interactive=False)
    detalhe = gr.Code(label="Resposta completa", language="json")
    botao.click(verificar, entrada, [veredito, motivo, detalhe])

demo.launch()
