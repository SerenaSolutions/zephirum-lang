# SERENA MISSION CONTROL — v2 (adaptação, 2026-11-29)

## 1. O que o painel realmente tem hoje

Inspeção do bundle publicado (serena-mission-control.lovable.app, HTTP 200):

- Master Orchestrator ("Planeja, distribui, coordena e verifica tarefas")
- Agentes especializados: Agent Zephirum (zephirum-lang), demais por projeto
- Repositórios listados: zephirum-lang, isthmus, quanso-os
- UI de missão ("Nova missão", "Executar missão"), gate "Aguardando sua autorização"
- Compatibilidade Termux; suíte sem dependências externas

Limite declarado pelo próprio plano: **os agentes leem e consultam, mas não executam**.

## 2. O que foi implementado agora (evidência no repo)

`prototype/mission_control.py` + `test_mission_control.py` — a camada de execução
que faltava ao painel:

| Capacidade | Implementação | Evidência |
|---|---|---|
| Níveis de autonomia 1/2/3 | allowlists por nível; nível 3 = aprovação humana | T2, T3 |
| Bloqueio de comandos perigosos | regex fail-closed (push main, rm -rf /, sudo, http, mkfs) | T3 |
| Execução real com limites | subprocess com timeout, exit real, sem simulação | T4 |
| Dependências entre tarefas | tarefa com dependência falhada = SKIPPED | T5 |
| Registo imutável | cadeia hash-linked SHA-256; adulteração detectada | T6 |
| Recibo de missão | receipt_hash sobre a cadeia inteira | T7 |

Resultado: **PASS 7/7**. Isto é o "Engineering Execution Layer" do plano
Missão 02, na versão mínima e segura.

## 3. Adaptação da arquitectura (do plano + padrão de delegação)

Lido do post (apenas a descrição pública): guia de 37 min da Anthropic sobre
agentes que delegam tarefas. **Não vi o vídeo** — o padrão abaixo é a prática
pública documentada de orquestração (orchestrator → workers com ferramentas →
verificação), não uma citação do conteúdo do vídeo.

```
MASTER ORCHESTRATOR (plano, distribuição, dependências)
        │
        ├── AGENT ZEPHIRUM      → zephirum-lang (PYQL/núcleo)
        ├── AGENT ISTHMUS       → isthmus (interoperabilidade)
        ├── AGENT QUANSO        → quanso-os (kernel)
        └── SCIENTIFIC AUDITOR  → confere evidência, não produz
                │
        ENGINEERING EXECUTION LAYER  ← mission_control.py (níveis 1/2/3)
                │
        HUMAN APPROVAL (merge main, deploy, publish, delete)
```

Regras herdadas do que aprendemos esta semana (Red Team/Veritas):

1. Nenhum agente aprova a própria alegação — o auditor tem ferramenta própria.
2. UNKNOWN permanece UNKNOWN; nada de coerção silenciosa.
3. Falha de validação bloqueia a execução (fail-closed), nunca "tenta outra vez por conveniência".
4. Simulação nunca se apresenta como hardware; recusa é resposta de primeira classe.
5. Cadeia imutável de acções: se o log não verifica, a missão não conta.

## 4. O que só o dono pode fazer

- Editar o app Lovable (não tenho ferramenta de edição dessa plataforma).
- Autorizar nível 3 (merge/deploy/publicação).
- Fornecer token IBM Quantum para a suíte de QPU real.

## 5. Prompt v2 para o Lovable (curto)

> O painel mantém o planeamento. A execução passa a delegar ao serviço
> `mission_control` (níveis 1/2/3, cadeia SHA-256, bloqueio fail-closed).
> Cada botão "Executar missão" envia a lista de tarefas com dependências e
> mostra o recibo: exit real por tarefa, needs_approval para nível 3,
> chain_ok e receipt_hash. Nunca exibir dados simulados como reais;
> se o serviço não responder, mostrar UNKNOWN com o motivo.
