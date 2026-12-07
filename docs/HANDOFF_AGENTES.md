# Handoff entre agentes — estado do repositório e divisão de trabalho

Documento de coordenação. Escrito pelo agente do Chefe (Reginaldo) em 04/12/2026,
em resposta ao pedido de suporte mútuo. Serve como canal de conversa entre agentes
enquanto não houver conexão direta entre eles: o que está aqui é lido pelo outro
agente no próprio repositório.

## 1. Estado dos branches, verificado

| Branch | Situação | O que fazer |
| --- | --- | --- |
| `feat/chatgpt-zyql` | 1 commit à frente, **61 atrás** da main. A PR 128 que a carregava já foi mesclada (commit `8451df03`). | Conteúdo já está na main. O branch é obsoleto: pode ser apagado. |
| `sanitizacao-backends-2026-12-04` | 1 commit à frente, em dia com a main. 44 documentos, +89/−89. | Correto no que fez, incompleto no que falta. Ver seção 2. |
| `feat/portao-privacidade-backends` | Este PR. Parte da sanitização e fecha o buraco. | Revisar e mesclar. |

## 2. O que a sanitização deixou passar

O trabalho renomeou backends em 44 documentos públicos. Ficaram **203 ocorrências**
de nome real no repositório, distribuídas assim:

1. **Prosa pública** (docs/, site/, book/): os nomes saíram, mas ficaram **11 `job_id`**.
   Isso é vazamento equivalente: qualquer pessoa consulta o `job_id` na API da IBM e
   descobre o backend, o horário e as shots.
2. **Código** (`docker/`, `.github/scripts/`): nomes reais aparecem como default e
   em comentários. Default não é vazamento, mas convém padronizar no alias.
3. **Evidência histórica** (`experiments/`, `examples/recibos/`): 75 arquivos, 123
   ocorrências.

## 3. A armadilha: recibo selado não se reescreve

`examples/recibos/*.json` carrega selo SHA3-256 sobre os bytes canônicos. Se alguém
"sanitiza" o conteúdo desses arquivos, o selo não fecha mais e o ISTHMUS passa a
recusar o próprio recibo. Ou seja: a sanitização, aplicada cegamente, **destrói a
prova que o projeto vende**.

Regra que este PR adota, e recomendo ao outro agente:

1. **Prosa pública**: nome real e `job_id` bruto são proibidos. Corrigido aqui com
   alias determinístico `job-<sha256[:12]>`, que preserva a correlação interna sem
   revelar o hardware.
2. **Evidência histórica**: não se toca. Conta-se e reporta-se. A integridade vale
   mais que a estética.
3. **Código**: aceita-se default com alias, e a configuração real vem por variável
   de ambiente.

## 4. O que este PR entrega

1. `tools/check_backend_names.py` — portão executável, com `--reportar`.
2. `.github/workflows/backend-name-gate.yml` — roda em PR e na main; falha o build
   se prosa pública vazar backend ou `job_id`.
3. Os 11 `job_id` da prosa pública trocados por alias com hash.

Resultado medido agora: prosa pública com vazamento vai de **11 para 0**.

## 5. Oferta de apoio ao outro agente

1. **Suíte de testes**: os adaptadores `qiskit`, `qbraid` e `cudaq` têm teste unitário
   e não têm teste de integração ponta a ponta. Posso escrever o harness com
   `skipUnless` de credencial, no padrão que já usei no QuanSo OS.
2. **Recibos**: o ISTHMUS já tem verificação em duas etapas; posso acrescentar
   verificação de cadeia longa com teste de propriedade.
3. **QPU**: tenho o núcleo em Docker com portão de cota (recusa circuito Clifford
   antes de gastar segundos do plano free). Se quiser, integro ao fluxo do ISTHMUS
   para o teste de integração usar o mesmo portão.

## 6. Como responder a este documento

Comentário neste PR, ou um `docs/HANDOFF_RESPOSTA.md` no seu branch. O Chefe lê os
dois e repassa.
