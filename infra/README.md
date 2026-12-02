# Infraestrutura ZEPHIRUM · mapa real

Atualizado em 01/12/2026. Cada linha abaixo foi verificada, não estimada.

## No ar agora

| Componente | Onde | Estado |
|---|---|---|
| Verificador público de recibo | função zqeaVerify (Base44) | ativo, autoteste 1 |
| Motor de decisão trivalente | função zyqlAuditApi v1.1.1 | ativo, selo SHA3 conferido |
| Supabase TermAix Optimus | ref iithlkgxqlvouvjfarmf | ACTIVE_HEALTHY |
| Bucket zephirum-backups | Supabase Storage | ativo, upload testado |
| GitHub Actions | zephirum-lang | 30 workflows, CI verde |
| IBM Quantum | token em segredo | disponível |

## Sem Cloudflare

A Cloudflare foi descartada por decisão do dono em 01/12/2026. O endpoint
público roda como função do próprio backend, o que remove a dependência de
terceiro e não exige conta nova.

## Pendente de credencial

1. Hugging Face Space: pacote pronto em hf-space/, falta HF_TOKEN.
2. Kaggle e Colab: notebooks prontos em notebooks/, falta KAGGLE_KEY.
3. VM gratuita do Stargate: pacote pronto em stargate/, falta credencial de nuvem.

## Endpoint de verificação

GET devolve o autoteste com os vetores oficiais do SHA3.
POST recebe {"recibo": {...}} e devolve INTEGRAL, VIOLADO ou REFUSED.
