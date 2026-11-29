# RFC-002 — Semântica trivalente canónica do ZEPHIRUM

**Estado:** SUSPENSA — não ratificada. Fundador, 2026-11-29: "não é pra usar — a decisão trivalente".
Nenhuma alteração de código foi feita por esta RFC. Aguarda clarificação de âmbito antes de qualquer retoma.
**Data:** 2026-11-29
**Autor:** Supervisor Geral da Infraestrutura ZEPHIRUM

## 1. Problema

Duas linhagens declaram a trivalência de forma diferente:

- Linhagem deste workspace: TRUE / FALSE / Z (UNKNOWN)
- zephirum-lang (ZYQL): 1 / 0 / REFUSED

A equivalência 1↔TRUE, 0↔FALSE, REFUSED↔Z só é válida se REFUSED
significar exclusivamente "evidência insuficiente". Se REFUSED também
cobrir violações de contrato, a correspondência é lossy.

## 2. Decisão proposta

A trivalência tem TRÊS valores de decisão e uma categoria separada
que NÃO é valor de verdade:

1. TRUE — afirmativo decidido (com certificado)
2. FALSE — negativo decidido (com certificado)
3. Z — evidência insuficiente: resposta honesta, nunca coerção
4. ERRO ESTRUTURAL (§12) — violação de contrato/domínio: falha ANTES
   da decisão, não é um quarto valor de verdade

## 3. Regras

1. Z nunca é convertido silenciosamente em TRUE ou FALSE.
2. Erro estrutural nunca é apresentado como Z (nem como FALSE).
3. Predicado decidível e falso => FALSE, mesmo que "pareça" recusa.
   Exemplo: concurrence == t com t < 0 é FALSE (C >= 0 sempre),
   não REFUSED. (Correção F1 do Red Team, 2026-11-27.)
4. Z exige residual declarado como desconhecido (nunca 0 unidades).
5. Todo recibo grava o algoritmo de integridade pelo nome:
   "integrity": {"algorithm": "sha256", "digest": "..."}.

## 4. Mapeamento com ZYQL (para consolidação)

| Canónico | ZYQL | Condição |
|---|---|---|
| TRUE | 1 | direta |
| FALSE | 0 | direta |
| Z | REFUSED | só se REFUSED excluir violações de contrato |
| Erro §12 | — | ZYQL precisa de caminho de erro explícito |

Se ZYQL não tiver caminho de erro separado, o RFC propõe dividir
REFUSED em REFUSED (Z) e INVALID (§12) na próxima versão da API.

## 5. Integridade

Esta linhagem sela com SHA-256; zephirum-lang documenta SHA3-256.
Decisão: gravar o algoritmo no recibo e escolher UM por geração.
Não se muda o algoritmo em produção sem migração de recibos.

## 6. Ratificação

Governança FOUNDER-LED: este RFC não altera código de produção.
Aguardando decisão do fundador em três pontos:
(a) TRUE/FALSE/Z + erro §12 separado — ratificar?
(b) Dividir REFUSED em REFUSED/INVALID no ZYQL — sim/não?
(c) SHA-256 por geração com algoritmo no recibo — ratificar?
