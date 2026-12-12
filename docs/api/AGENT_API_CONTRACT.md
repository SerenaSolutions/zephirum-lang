# Contrato da Agent API — Zevra (6a5301823200a7fb53fbcf25)

Fonte: SKILL.md oficial fornecido pelo proprietário em 2026-12-12.
Complementado por sondagem directa (401/403/404) feita antes do ficheiro.

## Autenticação (CORRIGIDO)

- `Authorization: Bearer <PERSONAL_ACCESS_TOKEN>` — **único método aceite**.
- Tokens na query string são **recusados** (o resumo anterior dizia api_key/query; está errado).

## Conversas

- `POST /conversations` — corpo `{}`; cria conversa.
- `GET /conversations` — lista.
- `GET /conversations/{id}` — obtém uma.
- Resposta: `{id, app_id, agent_name, messages:[{id, role, content}]}`.

## Mensagens

- `POST /conversations/{id}/messages`
  `{"role":"user","content":"...","file_urls":[]}` — dispara o loop do agente.
- `DELETE /conversations/{id}/messages/{message_id}`.

## Memória

- `GET /memory` — lista (apenas memória visível por API).
- `DELETE /memory/{id}`.

## Webhooks

- `POST /webhooks` `{"target_url","events":[...],"generate_secret":true}`
  `generate_secret` devolve o segredo **uma única vez**.
- `GET /webhooks` · `PATCH /webhooks/{id}` `{"events":[...],"enabled":true}`
- `POST /webhooks/{id}/test` · `DELETE /webhooks/{id}`
- Eventos: `message.created`, `message.completed`
- Headers: `X-Base44-Event`, `X-Base44-Delivery` (dedupe), `X-Base44-Signature`
- Limites: 5 webhooks por agente; auto-desactiva após 20 falhas consecutivas.

## Payload de entrega

```json
{"event":"message.completed","app_id":"6a5301823200a7fb53fbcf25",
 "conversation_id":"conv_xyz","timestamp":"2026-04-21T10:00:00Z",
 "data":{"message":{"id":"msg_123","role":"assistant","content":"Hi!"}}}
```

## HMAC-SHA256 (regra exacta)

- Assinar os **bytes crus** do corpo; corpo é JSON compacto (sem espaços).
- Formato do header: `sha256=<hex>`.
- Comparação em tempo constante obrigatória.
- Fallback `JSON.stringify(body)` só quando não há acesso aos bytes crus;
  números podem divergir (Python `1.0` vs JS `1`).

## Template

- `POST /agents/from-template` `{"template_url":".../clone-superagent-template/<token>"}`
  com header opcional `X-Active-Workspace-Id`.

## Mapeamento para o Serena Fabric

- TaskSpec.payload → `{"role":"user","content":..., "file_urls":[...]}`
- AgentResult.status ← `message.completed`; output ← `data.message.content`
- Evidência ← `X-Base44-Delivery` + `conversation_id` + `message.id`
