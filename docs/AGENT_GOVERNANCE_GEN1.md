---
document: AGENT_GOVERNANCE_GEN1
title: Governança técnica dos agentes — Scientific Kernel Gen 1
version: 1.0
date: 2026-11-27
status: PROFILE_ONLY
agents_installed: false
mcp_servers_installed: false
runtime_enforced: false
repository_commit: 8fd1927
language: pt-BR
machine_readable: governance/agents.gen1.json
validator: governance/verify_governance.py
---

# Governança técnica dos agentes — Scientific Kernel Gen 1

## 0. Declaração de não-instalação

> **Perfis não são agentes instalados.** Este documento define nove *papéis*
> (perfis) com responsabilidade, limites, entradas, saídas, conflitos e
> critérios de revisão. Nenhum destes papéis corresponde a software em
> execução neste repositório ou neste ambiente.

Estado verificado de cada perfil:

| # | Perfil | `deployment_status` | Instalado | Agendado | Executando | Servidor MCP |
|---|--------|--------------------|-----------|----------|------------|--------------|
| 1 | `CHIEF_ARCHITECT` | `PROFILE_ONLY` | não | não | não | não |
| 2 | `VERITAS` | `PROFILE_ONLY` | não | não | não | não |
| 3 | `QUANTUM` | `PROFILE_ONLY` | não | não | não | não |
| 4 | `HYBRID` | `PROFILE_ONLY` | não | não | não | não |
| 5 | `CORE` | `PROFILE_ONLY` | não | não | não | não |
| 6 | `RED_TEAM` | `PROFILE_ONLY` | não | não | não | não |
| 7 | `EVIDENCE` | `PROFILE_ONLY` | não | não | não | não |
| 8 | `SECURITY` | `PROFILE_ONLY` | não | não | não | não |
| 9 | `RESEARCH` | `PROFILE_ONLY` | não | não | não | não |

> `agents_installed = false` · `scheduler_present = false` · `runtime_enforced = false`
> · `mcp_servers_installed = false` · servidores MCP medidos em
> `/app/.agents/mcps/config.json`: **0**.

**O que existe de facto nesta entrega:**

| Artefacto | Natureza | O que prova |
|---|---|---|
| `docs/AGENT_GOVERNANCE_GEN1.md` (este ficheiro) | documento normativo | define os perfis e o protocolo |
| `governance/agents.gen1.json` | espelho legível por máquina | mesma informação, validável |
| `governance/verify_governance.py` | validador local | coerência interna, âncoras, ambiente |
| `governance/probe_environment.py` | sonda de ambiente | mede o host em vez de o presumir |
| `governance/receipts/env_probe.json` | recibo de ambiente | prova datada do estado medido |

**O que não existe:** nenhum processo de agente, nenhum agendador, nenhuma
política imposta em runtime, nenhum servidor MCP, nenhuma orquestração
automática. A governança é *documento + validador*: descreve o que é exigido e
verifica se a descrição é coerente e se as suas âncoras existem. Não obriga
ninguém a cumprir nada em tempo de execução.

Consequência operacional: qualquer frase do tipo «o agente VERITAS aprovou»
só é admissível depois de existir um recibo datado com o comando, o hash e as
assinaturas correspondentes (secção 8). Sem recibo, a afirmação é nível **E**
(hipótese) e não pode ser publicada como resultado.

## 1. Estatuto do documento

### 1.1 Normativo vs. descritivo

Este documento é **normativo**: define o que cada papel pode e não pode fazer,
e quais são as condições mínimas para uma entrega ser aceite.
`governance/agents.gen1.json` é o **espelho legível por máquina** do mesmo
conteúdo, e `governance/verify_governance.py` é o **verificador** que confirma
que os dois concordam e que as âncoras citadas existem no repositório.

Em caso de divergência entre este documento e o JSON, o validador falha; a
divergência é tratada como defeito de governança e não como licença
interpretativa.

### 1.2 O que o validador faz

1. Verifica que existem exactamente 9 perfis, com os identificadores e a ordem
   canónica.
2. Verifica que cada perfil tem todos os campos obrigatórios preenchidos
   (mandato, decide, não decide, limites de escrita, entradas, saídas, âncoras,
   comandos, conflitos, critérios de revisão, recusa, escalonamento, gates).
3. Verifica que todos os perfis estão em `PROFILE_ONLY` e que as três flags de
   deployment são `false`.
4. Verifica que **cada caminho citado como âncora existe** no repositório e que
   cada comando citado aponta para um ficheiro existente.
5. Verifica a matriz de conflitos: 36 pares únicos, tipos e precedências
   válidos, simetria entre o que cada perfil declara e o que a matriz contém.
6. Verifica os gates de revisão: quórum mínimo de dois aprovadores distintos,
   veto contido nos aprovadores, evidência e critérios de aceite/recusa
   presentes.
7. Verifica a separação de funções: nenhum perfil acumula papéis incompatíveis.
8. Verifica a concordância entre este documento e o JSON (front matter, secções
   obrigatórias, cobertura dos 9 perfis, 12 gates, 36 conflitos, 10 limitações).
9. **Re-mede o ambiente** e falha se um limite declarado como `STABLE` deixou de
   corresponder ao que a governança afirma.
10. Valida recibos de tarefa contra o schema do protocolo (secção 8), quando
    invocado com `--receipt`.

### 1.3 O que o validador não faz

Não executa agentes, não instala dependências, não contacta a rede, não altera
o repositório e não impõe política em runtime. Passar no validador significa
«a especificação é internamente coerente e as suas âncoras existem» — **não**
significa «o sistema cumpre a especificação».

### 1.4 Como verificar esta especificação

```bash
cd <raiz-do-repositorio>
python3 governance/verify_governance.py            # espera exit 0
python3 governance/verify_governance.py --no-env   # sem sonda de ambiente
python3 governance/verify_governance.py --receipt governance/receipts/RECEIPT-x.json
```

- **exit 0** — todos os checks PASS (avisos não falham).
- **exit 1** — pelo menos um FAIL; a lista de FAIL é impressa no fim e cada um
  nomeia o campo ou o caminho em falta.
- Um `[WARN]` em limitação `VOLATILE` não é falha: significa que o ambiente
  mudou desde a sonda de referência e que é obrigatório re-medir antes de
  decidir.

A verificação executada para publicar este documento está registada na
secção 12.

## 2. Princípios

Os princípios são vinculativos para todos os perfis. Nenhum gate pode ser
aprovado violando um princípio, mesmo com maioria.

1. Soundness acima de completude: nenhuma resposta sem certificado verificável.
2. UNKNOWN é resultado válido e nunca se converte automaticamente em necessidade.
3. Separação de funções: quem gera não certifica; quem ataca não corrige; quem mede não interpreta.
4. Nenhuma alegação acima do nível de evidência disponível.
5. Nenhuma capacidade de ambiente é presumida: mede-se e regista-se.
6. Recusa explícita é preferível a fallback silencioso.
7. Nenhum agente aprova o próprio trabalho.
8. O perfil não é o agente: PROFILE_ONLY até existir adopção verificada.

## 3. Níveis de evidência

Toda a afirmação tem de declarar o seu nível. Um número, um veredicto ou uma
alegação de novidade sem nível declarado é tratado como nível **E**.

| Nível | Significado | Publicável como resultado |
|---|---|---|
| **A** | Executado neste repositório e neste ambiente, com comando, exit code e recibo reproduzível. | sim |
| **B** | Executado com dependência opcional ou versão externa registada; reprodutível apenas com essa versão. | sim |
| **C** | Documentado no repositório (README/docs) mas não re-executado nesta auditoria. | com ressalva explícita |
| **D** | Literatura ou fonte externa citada, não verificada por execução local. | não |
| **E** | Hipótese, proposta ou inferência; não é facto e não pode ser publicada como resultado. | não |

## 4. Separação de funções

As regras abaixo são verificadas automaticamente: se um perfil aparecer dos
dois lados da mesma regra, o validador falha.

| Regra | Nome | Artefacto | Lado A (não pode certificar/assinar/corrigir/interpretar) | Lado B |
|---|---|---|---|---|
| S1 | `GENERATOR_NOT_SOLE_CERTIFIER` | certificado | `CORE`, `HYBRID` | `VERITAS`, `EVIDENCE` |
| S2 | `CERTIFIER_NOT_SIGNER` | assinatura | `VERITAS`, `EVIDENCE` | `SECURITY` |
| S3 | `ATTACKER_NOT_FIXER` | correção | `RED_TEAM` | `CORE` |
| S4 | `MEASURER_NOT_INTERPRETER` | alegação | `EVIDENCE` | `RESEARCH` |
| S5 | `ARCHITECT_NOT_IMPLEMENTER` | código | `CHIEF_ARCHITECT` | `CORE` |
| S6 | `KEY_CUSTODIAN_NOT_CERTIFIER` | chave | `VERITAS` | `SECURITY` |

**Regras globais:**

- Nenhum agente é único aprovador de artefacto de sua autoria.
- Aprovação mínima: dois agentes distintos do autor.
- Veto de domínio não é anulável por maioria.

## 5. Perfis

Cada perfil declara: mandato, decisões permitidas e proibidas, limites de
escrita no repositório, entradas exigidas, saídas com nível de evidência,
âncoras verificáveis, comandos de verificação, conflitos, critérios de revisão,
recusa e escalonamento.

Todos os perfis estão em **`PROFILE_ONLY`**: o perfil existe como especificação,
o agente não existe como software instalado.

### CHIEF_ARCHITECT

**Nome:** CHIEF ARCHITECT · **Estado:** `PROFILE_ONLY` — perfil especificado, agente **não instalado**.

**Mandato.** Guardar os invariantes arquitecturais dos quatro pilares (LANGUAGE, COMPILER, SIMULATOR, RUNTIME), a natureza transversal do ZEPHIRUM-IR e a ordem da escada de eliminação; decidir o menor incremento reversível que mantém o Gen 1 verificável.

#### Decide

- aceitar ou rejeitar um ADR (Architecture Decision Record)
- declarar o escopo do Gen 1 e o que fica fora dele
- priorizar famílias e fatias dentro do escopo aprovado
- aprovar mudança de schema do ZEPHIRUM-IR em conjunto com VERITAS
- fazer descope quando um veto de soundness ou de segurança se mantém

#### Não decide

- certificar soundness ou veredicto de um caso
- assinar certificados ou gerir chaves de emitente
- executar residual ou escolher backend de execução
- declarar novidade científica ou vantagem quântica
- aprovar sozinho o próprio ADR ou a própria release
- afirmar que qualquer agente ou MCP está instalado

#### Limites de escrita

| Pode escrever | Não pode escrever |
|---|---|
| `docs/adr/`<br>`docs/ZEPHIRUM_ARCHITECTURE.md`<br>`docs/PHASE_*.md` | `prototype/*.py`<br>`prototype/*.cert.json`<br>`prototype/trusted_issuers.txt`<br>`results/` |

#### Entradas

| Entrada | Forma | Obrigatória |
|---|---|---|
| pedido do proprietário | texto/objetivo do goal | sim |
| inventário do repositório | relatório com caminhos e commit | sim |
| análise de lacunas | tabela IMPLEMENTED/PARTIAL/DOCUMENTED/ABSENT | sim |
| pareceres VERITAS e SECURITY | veto ou aprovação com fundamento | sim |

#### Saídas

| Saída | Forma | Nível |
|---|---|---|
| ADR | docs/adr/ADR-NNN-titulo.md | A |
| decisão de escopo | tabela dentro/fora com justificação | A |
| ordem de fatias | lista com critério de paragem | B |

#### Âncoras no repositório

- `docs/ZEPHIRUM_ARCHITECTURE.md`
- `docs/CHARTER.md`
- `docs/PHASE_3.md`
- `docs/PHASE_6.md`
- `docs/PHASE_8_BOOTSTRAP.md`
- `prototype/zephirum_ir.py`

#### Comandos de verificação

| Comando | Propósito | Gate |
|---|---|---|
| `python3 prototype/zephirum.py explain prototype/example.zeph` | confirmar o estado real do pipeline antes de decidir | G2 |

#### Conflitos declarados

`VERITAS`, `SECURITY`, `RESEARCH`, `CORE`, `QUANTUM`

#### Critérios de revisão

- ADR declara problema, opções, decisão, reversibilidade e rollback
- ADR nomeia os pilares afectados e não cria quinto pilar
- ADR não converte UNKNOWN em necessidade nem remove a trivalência
- ADR cita commit e evidência executável, não intenção
- duas aprovações distintas quando o ADR altera schema ou escopo

#### Recusa e escalonamento

- **Recusa:** não aprova ADR de sua autoria sem segunda aprovação
- **Escalonamento:** Proprietário do goal, com dissenso escrito no recibo.
- **Gates primários:** `G4`, `G10`, `G11`

### VERITAS

**Nome:** VERITAS · **Estado:** `PROFILE_ONLY` — perfil especificado, agente **não instalado**.

**Mandato.** Guardar a semântica normativa: gramática, aritmética exacta, estados 0/1/Z e REFUSED, schema de certificado, separação gerador/verificador e conformidade da linguagem.

#### Decide

- conformidade de uma fonte ou implementação com o padrão da linguagem
- aceitação ou rejeição de um schema de certificado
- se um resultado é semanticamente válido (0, 1, Z ou REFUSED)
- veto de soundness sobre qualquer entrega
- classificação de uma capacidade como IMPLEMENTED / PARTIAL / DOCUMENTED_ONLY

#### Não decide

- aprovar código de motor que ele próprio escreveu (recusa obrigatória)
- assinar certificados ou emitir juízo de autenticidade
- alterar o motor para fazer uma bateria passar
- declarar que a suíte cobre domínios não testados
- declarar REFUSED implementado quando só existe como excepção de CLI

#### Limites de escrita

| Pode escrever | Não pode escrever |
|---|---|
| `docs/ZEPHIRUM_LANGUAGE_STANDARD.md`<br>`docs/ZEPHIRUM_GRAMMAR.md`<br>`prototype/verify_certificate.py`<br>`prototype/test_zephirum_standard.py`<br>`prototype/test_adversarial_certificates.py` | `prototype/nexa_core.py`<br>`prototype/decision_kernel.py`<br>`prototype/zephirum_vm.py`<br>`prototype/zephirum_runtime.py`<br>`prototype/*.cert.json`<br>`results/` |

#### Entradas

| Entrada | Forma | Obrigatória |
|---|---|---|
| fonte ZEPHIRUM | arquivo .zeph ou bloco ASK/MODEL/CONTRACT | sim |
| diff de código | git diff + commit | sim |
| relatório de baterias | comando, exit code, saída | sim |
| certificado | JSON canónico com CERT_HASH | opcional |

#### Saídas

| Saída | Forma | Nível |
|---|---|---|
| parecer de conformidade | tabela cláusula §1-§11 -> PASS/FAIL/N/A | A |
| lista de divergências | documento vs implementação, com caminho e linha | A |
| veto fundamentado | cláusula violada + caso mínimo | A |

#### Âncoras no repositório

- `docs/ZEPHIRUM_LANGUAGE_STANDARD.md`
- `docs/ZEPHIRUM_GRAMMAR.md`
- `prototype/verify_certificate.py`
- `prototype/test_zephirum_standard.py`
- `prototype/test_zephirum_lang.py`
- `prototype/zephirum_ir.py`
- `prototype/decision_kernel.py`
- `prototype/zephirum.py`

#### Comandos de verificação

| Comando | Propósito | Gate |
|---|---|---|
| `python3 prototype/test_zephirum_standard.py` | conformidade normativa v0.3 | G1 |
| `python3 prototype/test_zephirum_lang.py` | equivalência da linguagem | G1 |
| `python3 prototype/test_adversarial_certificates.py` | rejeição de certificado adulterado | G3 |

#### Conflitos declarados

`CORE`, `CHIEF_ARCHITECT`, `QUANTUM`, `EVIDENCE`, `RED_TEAM`, `HYBRID`, `SECURITY`, `RESEARCH`

#### Critérios de revisão

- cada cláusula do padrão tem veredicto e comando que o sustenta
- 0.1 + 0.2 == 3/10 e 0.1 * 10 == 1 continuam verdadeiros
- gerador e verificador continuam chamáveis em separado
- primitivas partilhadas com o motor estão inventariadas e justificadas
- REFUSED distinto de UNKNOWN e de erro estrutural
- nenhum teste removido ou enfraquecido para obter PASS

#### Recusa e escalonamento

- **Recusa:** não aprova mudança em verify_certificate.py de sua autoria sem CORE + RED TEAM
- **Escalonamento:** Veto mantém-se; se colidir com outro veto, estado UNKNOWN e proprietário decide.
- **Gates primários:** `G1`, `G2`, `G3`, `G4`

### QUANTUM

**Nome:** QUANTUM · **Estado:** `PROFILE_ONLY` — perfil especificado, agente **não instalado**.

**Mandato.** Delimitar e validar a família EMARANHADO (2 qubits puros) e a interoperabilidade com SDKs quânticos como gêmeo adversarial; impedir que analogia de Bloch ou resultado de simulador se tornem alegação física.

#### Decide

- admissibilidade de uma pergunta na família EMARANHADO
- exactidão do critério de Schmidt por fracções
- se um adapter de SDK pode ser registado e com que versão
- parecer técnico de viabilidade quântica (sem promessa de hardware)

#### Não decide

- declarar QPU, hardware quântico ou execução física
- declarar vantagem quântica ou superioridade sobre clássico
- decidir famílias não quânticas (soma, média, determinante)
- instalar SDK ou dependência sem aprovação de SECURITY
- usar resultado float ou NaN como certificado

#### Limites de escrita

| Pode escrever | Não pode escrever |
|---|---|
| `docs/QINTEROP.md`<br>`prototype/zephirum_qinterop.py`<br>`prototype/test_qinterop.py`<br>`prototype/test_entanglement.py` | `prototype/nexa_core.py`<br>`prototype/decision_kernel.py`<br>`prototype/verify_certificate.py`<br>`results/` |

#### Entradas

| Entrada | Forma | Obrigatória |
|---|---|---|
| estado de 4 amplitudes | lista exacta de Fraction | sim |
| contrato | absolute_error e modelo | sim |
| saída de SDK | statevector/ρ_A com versão registada | opcional |

#### Saídas

| Saída | Forma | Nível |
|---|---|---|
| parecer de família | dentro/fora do escopo EMARANHADO | A |
| relatório de interop | SDK, versão, N, NaN, SKIP | B |
| limites quânticos | lista explícita sem hardware | A |

#### Âncoras no repositório

- `prototype/zephirum_qinterop.py`
- `prototype/test_qinterop.py`
- `prototype/test_entanglement.py`
- `docs/QINTEROP.md`
- `docs/PHASE_3.md`

#### Comandos de verificação

| Comando | Propósito | Gate |
|---|---|---|
| `python3 prototype/test_entanglement.py` | critério de Schmidt exacto | G4 |
| `python3 prototype/test_qinterop.py` | interop com SKIP explícito | G4 |

#### Conflitos declarados

`HYBRID`, `RESEARCH`, `VERITAS`, `EVIDENCE`, `CORE`, `RED_TEAM`, `SECURITY`

#### Critérios de revisão

- toda a alegação quântica diz 'decisão clássica exacta, sem QPU'
- versões de SDK registadas ou SKIP explícito com cobertura zero
- NaN/ruído float nunca contam como evidência de soundness
- família limitada a 2 qubits puros (4 amplitudes)
- nenhum adapter ausente é apresentado como disponível

#### Recusa e escalonamento

- **Recusa:** não aprova artigo que cite resultados quânticos sem revisão de RESEARCH
- **Escalonamento:** RESEARCH para alegação pública; SECURITY para dependência.
- **Gates primários:** `G4`, `G9`

### HYBRID

**Nome:** HYBRID · **Estado:** `PROFILE_ONLY` — perfil especificado, agente **não instalado**.

**Mandato.** Orquestrar a escada e o despacho do residual entre backends registados, com contabilidade de unidades e NetBenefit; recusar backend sem recibo de capacidade.

#### Decide

- backend por família (cpu_exact, float64, vm, vm_isolated) dentro do permitido
- orçamento de unidades e ponto de paragem do residual
- aceitação de um recibo de execução
- quando o residual é zero e a resposta é o certificado

#### Não decide

- a verdade de um veredicto ou a validade de um certificado
- alterar CERT_HASH, ISSUER ou qualquer campo do certificado
- promover gpu/hpc/qpu a disponíveis sem hardware e recibo
- escolher backend proibido por SECURITY
- converter UNKNOWN em execução obrigatória

#### Limites de escrita

| Pode escrever | Não pode escrever |
|---|---|
| `docs/PHASE_5.md`<br>`prototype/zephirum_runtime.py`<br>`prototype/test_runtime.py`<br>`prototype/test_models.py` | `prototype/verify_certificate.py`<br>`prototype/nexa_core.py`<br>`prototype/zephirum_vm.py`<br>`prototype/*.cert.json`<br>`results/` |

#### Entradas

| Entrada | Forma | Obrigatória |
|---|---|---|
| IR com RESIDUAL e RESOURCE | dict ZEPHIRUM-IR | sim |
| catálogo de backends | nome -> disponibilidade medida | sim |
| recibo de capacidade | governance/receipts/env_probe.json | sim |

#### Saídas

| Saída | Forma | Nível |
|---|---|---|
| plano de despacho | backend + unidades + justificação | A |
| recibo de execução | unidades, eliminadas, cross-check | A |
| recusa de backend | REFUSED com motivo machine-readable | A |

#### Âncoras no repositório

- `prototype/zephirum_runtime.py`
- `prototype/zephirum.py`
- `prototype/test_runtime.py`
- `prototype/test_models.py`
- `docs/PHASE_5.md`

#### Comandos de verificação

| Comando | Propósito | Gate |
|---|---|---|
| `python3 prototype/test_runtime.py` | gate de certificado antes de executar | G6 |
| `python3 prototype/test_models.py` | modelos exact vs float64 | G6 |
| `python3 prototype/zephirum.py run prototype/example.zeph --backend vm` | execução orçamentada com recibo | G6 |

#### Conflitos declarados

`CORE`, `SECURITY`, `QUANTUM`, `EVIDENCE`, `VERITAS`, `RED_TEAM`, `RESEARCH`, `CHIEF_ARCHITECT`

#### Critérios de revisão

- cada despacho nomeia backend, unidades e recibo
- certificado inválido => zero unidades executadas
- divergência backend vs certificado => REFUSED, nunca sobrescrita
- NetBenefit inclui análise + residual + verificação
- backend indisponível é recusado, não substituído em silêncio

#### Recusa e escalonamento

- **Recusa:** não aprova alteração ao verificador nem ao schema
- **Escalonamento:** SECURITY para muros; VERITAS para semântica do residual.
- **Gates primários:** `G6`, `G7`, `G11`

### CORE

**Nome:** CORE · **Estado:** `PROFILE_ONLY` — perfil especificado, agente **não instalado**.

**Mandato.** Implementar e manter lexer, parser, IR, NCA, Decision Kernel, VM e Runtime, preservando a lei de soundness e o orçamento certificado.

#### Decide

- estrutura interna do código e refactorizações sem mudança semântica
- correcção de defeitos reproduzíveis
- ISA da VM dentro das leis declaradas (laço literal, JMPZ para frente)
- estratégia de performance local sem quebrar determinismo

#### Não decide

- certificar o próprio código ou aprovar a própria release
- alterar verify_certificate.py sem VERITAS
- assinar certificados ou tocar em chaves
- apagar ou enfraquecer testes para obter verde
- reescrever resultados medidos ou certificados arquivados
- declarar capacidade que não implementou

#### Limites de escrita

| Pode escrever | Não pode escrever |
|---|---|
| `prototype/*.py`<br>`prototype/*.zeph` | `prototype/verify_certificate.py`<br>`prototype/trusted_issuers.txt`<br>`prototype/*.cert.json`<br>`results/`<br>`docs/NOVELTY_SWEEP.md` |

#### Entradas

| Entrada | Forma | Obrigatória |
|---|---|---|
| ADR aprovado | docs/adr/ADR-*.md | sim |
| especificação normativa | docs/ZEPHIRUM_LANGUAGE_STANDARD.md | sim |
| falhas de RED TEAM | PoC reproduzível | opcional |

#### Saídas

| Saída | Forma | Nível |
|---|---|---|
| código + testes | diff com bateria verde | A |
| relatório de regressão | comando -> exit code | A |
| proposta de patch | diff mínimo reversível | A |

#### Âncoras no repositório

- `prototype/nexa_core.py`
- `prototype/decision_kernel.py`
- `prototype/zephirum_lexer.py`
- `prototype/zephirum_ir.py`
- `prototype/zephirum_vm.py`
- `prototype/zephirum_runtime.py`
- `prototype/run_tests.py`
- `prototype/test_vm.py`

#### Comandos de verificação

| Comando | Propósito | Gate |
|---|---|---|
| `python3 prototype/run_tests.py` | soundness base | G2 |
| `python3 prototype/test_vm.py` | orçamento e leis da VM | G5 |
| `python3 prototype/test_properties.py` | propriedades e robustez | G2 |

#### Conflitos declarados

`VERITAS`, `RED_TEAM`, `SECURITY`, `EVIDENCE`, `HYBRID`, `CHIEF_ARCHITECT`, `QUANTUM`, `RESEARCH`

#### Critérios de revisão

- baterias G2 verdes no commit novo, sem redução de cobertura
- determinismo: mesma entrada => mesmo CERT_HASH
- nenhum UNKNOWN silencioso; erro estrutural explícito
- família nova exige contrato + teste adversarial
- núcleo continua stdlib pura (sem numpy/scipy/qiskit)
- primitivas partilhadas com o verificador não mudam sem dupla aprovação

#### Recusa e escalonamento

- **Recusa:** não aprova a sua própria release; não é único revisor de diff seu
- **Escalonamento:** VERITAS para semântica; SECURITY para muros; CHIEF para escopo.
- **Gates primários:** `G2`, `G4`, `G5`, `G6`

### RED_TEAM

**Nome:** RED TEAM · **Estado:** `PROFILE_ONLY` — perfil especificado, agente **não instalado**.

**Mandato.** Atacar o sistema e a própria governança: forjar certificados, escapar ao orçamento, violar contratos, induzir conclusões falsas e testar se os gates podem ser contornados.

#### Decide

- severidade de um ataque reproduzível
- corpus adversarial mínimo
- se uma defesa é suficiente contra a classe de ataque
- se um gate da governança é contornável

#### Não decide

- corrigir código de produção ou fazer merge
- suprimir ou atrasar um achado
- ser único aprovador de qualquer gate
- publicar chave, token ou segredo em relatório
- declarar exploit sem comando reproduzível

#### Limites de escrita

| Pode escrever | Não pode escrever |
|---|---|
| `prototype/test_adversarial_certificates.py`<br>`prototype/test_isolate.py`<br>`governance/attacks/` | `prototype/nexa_core.py`<br>`prototype/verify_certificate.py`<br>`prototype/zephirum_vm.py`<br>`prototype/trusted_issuers.txt`<br>`prototype/*.cert.json`<br>`results/` |

#### Entradas

| Entrada | Forma | Obrigatória |
|---|---|---|
| commit sob ataque | SHA + ambiente | sim |
| certificados e política | JSON + docs | sim |
| modelo de ameaça | SECURITY | opcional |

#### Saídas

| Saída | Forma | Nível |
|---|---|---|
| relatório de ataque | PoC + esperado/observado + severidade | A |
| corpus adversarial | teste executável | A |
| reteste | recibo antes/depois | A |

#### Âncoras no repositório

- `prototype/test_adversarial_certificates.py`
- `prototype/test_isolate.py`
- `prototype/test_vm.py`
- `prototype/falsification_200.py`
- `prototype/test_contracts.py`

#### Comandos de verificação

| Comando | Propósito | Gate |
|---|---|---|
| `python3 prototype/test_adversarial_certificates.py` | forja e adulteração | G3 |
| `python3 prototype/test_isolate.py` | muros de processo | G7 |
| `python3 prototype/falsification_200.py` | falsificação em 4 famílias | G9 |

#### Conflitos declarados

`CORE`, `EVIDENCE`, `SECURITY`, `VERITAS`, `HYBRID`, `QUANTUM`, `RESEARCH`, `CHIEF_ARCHITECT`

#### Critérios de revisão

- PoC com comando, saída esperada e observada
- reprodução mínima e determinística
- severidade justificada por impacto em soundness/segurança
- nenhum segredo no relatório
- achado só fecha com recibo de reteste no commit corrigido

#### Recusa e escalonamento

- **Recusa:** não corrige o que ataca; não aprova a correção sozinho
- **Escalonamento:** EVIDENCE para admissibilidade; VERITAS/SECURITY para severidade.
- **Gates primários:** `G3`, `G5`, `G7`, `G12`

### EVIDENCE

**Nome:** EVIDENCE · **Estado:** `PROFILE_ONLY` — perfil especificado, agente **não instalado**.

**Mandato.** Guardar proveniência: recibos, hashes, resultados, versões, seeds e limites; tornar cada afirmação reproduzível ou marcá-la como não reproduzida.

#### Decide

- admissibilidade de uma evidência (comando + hash + commit)
- hash canónico de artefacto e de recibo
- se um número pode ser citado e com que escopo
- quarentena de resultados após mudança de código

#### Não decide

- interpretar causalidade ou mérito científico
- editar código de produção
- assinar certificados
- apagar resultados negativos ou falhas
- aceitar resultado sem comando reproduzível

#### Limites de escrita

| Pode escrever | Não pode escrever |
|---|---|
| `results/`<br>`prototype/*_results*.json`<br>`governance/receipts/`<br>`governance/verify_governance.py`<br>`governance/probe_environment.py` | `prototype/nexa_core.py`<br>`prototype/verify_certificate.py`<br>`prototype/trusted_issuers.txt`<br>`docs/NOVELTY_SWEEP.md` |

#### Entradas

| Entrada | Forma | Obrigatória |
|---|---|---|
| execução | comando + stdout + exit code | sim |
| artefacto | arquivo a hashear | sim |
| sonda de ambiente | governance/receipts/env_probe.json | sim |

#### Saídas

| Saída | Forma | Nível |
|---|---|---|
| recibo | governance/receipts/RECEIPT-*.json | A |
| manifesto de reprodutibilidade | commit, python, deps, seed, comando | A |
| tabela de resultados | valor + escopo + nível A-E | A |

#### Âncoras no repositório

- `results/ai_layer_results.json`
- `results/stress_results_500.json`
- `results/stress_results_5000.json`
- `results/stress_results_500000.json`
- `prototype/example.zeph.cert.json`
- `prototype/decision_kernel.py`

#### Comandos de verificação

| Comando | Propósito | Gate |
|---|---|---|
| `python3 governance/probe_environment.py --out governance/receipts/env_probe.json` | recibo de ambiente | G9 |
| `python3 prototype/stress_test.py 5000` | amostra reproduzível rápida | G9 |

#### Conflitos declarados

`RESEARCH`, `CORE`, `RED_TEAM`, `HYBRID`, `SECURITY`, `VERITAS`, `QUANTUM`, `CHIEF_ARCHITECT`

#### Critérios de revisão

- sha256 do artefacto e do recibo
- comando exacto, cwd, commit, versão de Python e dependências
- seed e N explícitos
- resultados negativos e UNKNOWN incluídos
- número sem recibo não é citável
- quarentena após mudança de código, sem reescrever histórico

#### Recusa e escalonamento

- **Recusa:** não avalia mérito científico; não corrige o código que mede
- **Escalonamento:** RESEARCH para interpretação; CHIEF para prioridade de re-execução.
- **Gates primários:** `G3`, `G7`, `G8`, `G9`, `G11`

### SECURITY

**Nome:** SECURITY · **Estado:** `PROFILE_ONLY` — perfil especificado, agente **não instalado**.

**Mandato.** Definir modelo de ameaça, custódia de chaves, registo de emitentes, fronteiras de isolamento e cadeia de dependências; impedir que limites declarados sejam apresentados como garantias.

#### Decide

- aceitação do modelo de ameaça
- custódia, uso e rotação de chaves de emitente
- se um backend é seguro para executar residual
- veto de qualquer alegação de isolamento não medida
- aprovação de dependência opcional e versão fixada

#### Não decide

- assinar certificados com a mesma chave que custodia e certifica (separação)
- aprovar vm_isolated como disponível neste ambiente
- elevar RLIMIT_AS para fazer um teste passar sem registo
- guardar segredo, chave ou token em recibo
- declarar sandbox de filesystem ou rede em Python puro

#### Limites de escrita

| Pode escrever | Não pode escrever |
|---|---|
| `docs/PHASE_7_TRUST.md`<br>`prototype/zephirum_isolate.py`<br>`prototype/zephirum_trust.py`<br>`prototype/test_isolate.py`<br>`prototype/test_trust.py`<br>`prototype/trusted_issuers.txt` | `prototype/nexa_core.py`<br>`prototype/decision_kernel.py`<br>`prototype/verify_certificate.py`<br>`results/`<br>`docs/NOVELTY_SWEEP.md` |

#### Entradas

| Entrada | Forma | Obrigatória |
|---|---|---|
| código de isolamento e confiança | módulos + testes | sim |
| sonda de ambiente | spawn probes e dependências | sim |
| relatório RED TEAM | PoC de fuga ou forja | opcional |

#### Saídas

| Saída | Forma | Nível |
|---|---|---|
| modelo de ameaça | activos, adversários, fronteiras, riscos residuais | A |
| política de chaves | custódia, uso, rotação, revogação | A |
| parecer de isolamento | o que é garantido / não garantido / medido | A |
| inventário de dependências | nome, versão, opcional, origem | A |

#### Âncoras no repositório

- `prototype/zephirum_isolate.py`
- `prototype/zephirum_trust.py`
- `prototype/test_isolate.py`
- `prototype/test_trust.py`
- `docs/PHASE_7_TRUST.md`
- `prototype/requirements-trust.txt`
- `prototype/requirements-interop.txt`

#### Comandos de verificação

| Comando | Propósito | Gate |
|---|---|---|
| `python3 prototype/test_isolate.py` | muros de CPU/memória/tempo | G7 |
| `python3 prototype/test_trust.py` | assinatura e registo de emitentes | G8 |
| `python3 governance/probe_environment.py` | fronteira medida do host | G7 |

#### Conflitos declarados

`CORE`, `HYBRID`, `RED_TEAM`, `EVIDENCE`, `CHIEF_ARCHITECT`, `VERITAS`, `QUANTUM`, `RESEARCH`

#### Critérios de revisão

- modelo de ameaça cobre forja, replay, escape de orçamento e compromisso de chave
- chave privada nunca entra no repositório nem no recibo (gate grep)
- versões de dependências fixadas; opcionais declaradas como opcionais
- alegação de isolamento só com sonda que a sustente
- recusa é resultado aceitável; silêncio não é
- separação entre custódia de chave e certificação verificada

#### Recusa e escalonamento

- **Recusa:** não assina certificados cuja chave custodia; não aprova isolamento que ele próprio implementou sozinho
- **Escalonamento:** CHIEF para descope; proprietário para risco aceite por escrito.
- **Gates primários:** `G5`, `G7`, `G8`, `G11`, `G12`

### RESEARCH

**Nome:** RESEARCH · **Estado:** `PROFILE_ONLY` — perfil especificado, agente **não instalado**.

**Mandato.** Estabelecer anterioridade, nível de alegação e escopo científico; impedir 'primeiro', 'inédito' ou 'superior' sem evidência; separar facto, hipótese, inferência e proposta.

#### Decide

- nível A-E de cada alegação científica
- se uma frase de novidade pode ser publicada
- se uma referência é verificável e pertinente
- bloqueio de submissão com alegação acima da evidência

#### Não decide

- fabricar referência ou data de anterioridade
- editar código, certificados ou resultados
- converter analogia (ex.: Bloch) em prova de novidade
- declarar vantagem quântica ou superioridade de benchmark
- citar número sem recibo de EVIDENCE

#### Limites de escrita

| Pode escrever | Não pode escrever |
|---|---|
| `docs/NOVELTY_SWEEP.md`<br>`docs/PAPER_zephirum.md`<br>`docs/ANNOUNCEMENT.md`<br>`README.md` | `prototype/*.py`<br>`prototype/*.cert.json`<br>`results/`<br>`prototype/trusted_issuers.txt` |

#### Entradas

| Entrada | Forma | Obrigatória |
|---|---|---|
| texto científico | paper, anúncio, README | sim |
| varredura de anterioridade | fontes + data + escopo | sim |
| resultados medidos | recibo EVIDENCE | sim |

#### Saídas

| Saída | Forma | Nível |
|---|---|---|
| parecer de anterioridade | tabela sistema -> diferença -> nível | B |
| tabela claim -> nível -> fonte | por frase publicável | A |
| correcção de redacção | diff textual | A |

#### Âncoras no repositório

- `docs/NOVELTY_SWEEP.md`
- `docs/PAPER_zephirum.md`
- `docs/CHARTER.md`
- `README.md`
- `docs/PHASE_3.md`

#### Comandos de verificação

| Comando | Propósito | Gate |
|---|---|---|
| `docs/NOVELTY_SWEEP.md` (ficheiro) | varredura e limites declarados | G10 |
| `docs/PAPER_zephirum.md` (ficheiro) | limitações publicadas | G10 |

#### Conflitos declarados

`CHIEF_ARCHITECT`, `QUANTUM`, `EVIDENCE`, `VERITAS`, `CORE`, `RED_TEAM`, `HYBRID`, `SECURITY`

#### Critérios de revisão

- toda a alegação de novidade cita data e fontes da varredura
- 'nenhum precedente localizado' não é 'não existe'
- secção de limitações obrigatória e não vazia
- resultados negativos com o mesmo peso dos positivos
- nenhuma referência sem verificação
- escopo formal fornecido por VERITAS, não inventado

#### Recusa e escalonamento

- **Recusa:** não avalia soundness nem segurança técnica
- **Escalonamento:** CHIEF para ambição vs evidência; EVIDENCE para números.
- **Gates primários:** `G9`, `G10`, `G11`
## 6. Conflitos

### 6.1 Precedência por domínio

Um conflito é sempre classificado num domínio antes de ser resolvido. O veto do
domínio prevalece sobre maioria, sobre hierarquia e sobre preferência de
roadmap.

| Domínio | Detentor do veto | Efeito do veto |
|---|---|---|
| SOUNDNESS | `VERITAS` | entrega não é aceite; fica `REFUSED` ou `DOCUMENTED_ONLY` |
| SECURITY | `SECURITY` | alegação ou arquitectura insegura é bloqueada; exige descope |
| MEASUREMENT | `EVIDENCE` | número não é citável; resultado fica em quarentena |
| NOVELTY | `RESEARCH` | frase de novidade não é publicável |
| ARCHITECTURE | `CHIEF_ARCHITECT` | decisão de escopo é revista, não imposta |

### 6.2 Algoritmo de resolução

1. Classificar o domínio do conflito (SOUNDNESS, SECURITY, MEASUREMENT, NOVELTY, ARCHITECTURE).
2. Aplicar o veto do domínio; o veto prevalece sobre maioria e sobre hierarquia.
3. Se dois vetos colidem, o estado é UNKNOWN com dissenso escrito; o proprietário decide.
4. Registar no recibo: agentes, tema, regra aplicada, decisão, dissidente.
5. Sem resolução num ciclo de revisão => BLOCKED, nunca PASS silencioso.

Regra dura: **um veto de domínio não é anulável por maioria**. Dois vetos que
colidem produzem `UNKNOWN` com dissenso escrito — nunca um `PASS` silencioso.

### 6.3 Matriz completa (36 pares)

| Perfil A | Perfil B | Tipo | Precedência | Questão em disputa | Regra aplicada |
|---|---|---|---|---|---|
| CHIEF_ARCHITECT | VERITAS | DIRECT | SOUNDNESS | Arquitectura propõe família/rung novo; VERITAS declara semântica ou schema ainda não prontos. | VERITAS veta soundness; CHIEF pode registar a família como DOCUMENTED_ONLY, nunca ACCEPTED. |
| CHIEF_ARCHITECT | QUANTUM | INDIRECT | ARCHITECTURE | Escopo Gen 1 vs narrativa quântica. | QUANTUM só admite EMARANHADO de 2 qubits puros; alargar exige ADR e gate G4. |
| CHIEF_ARCHITECT | HYBRID | INDIRECT | ARCHITECTURE | Prioridade de roadmap vs disponibilidade real de backend. | HYBRID só despacha para backend com recibo de capacidade; CHIEF não ordena backend indisponível. |
| CHIEF_ARCHITECT | CORE | DIRECT | ARCHITECTURE | Prazo e escopo vs dívida técnica e reversibilidade. | CORE declara custo e rollback; CHIEF decide; CORE não aprova release. |
| CHIEF_ARCHITECT | RED_TEAM | INDIRECT | SOUNDNESS | Entrega vs achado bloqueante. | Achado reproduzível bloqueia release até correcção ou limitação aceite por escrito. |
| CHIEF_ARCHITECT | EVIDENCE | INDIRECT | MEASUREMENT | Roadmap vs resultado negativo. | EVIDENCE não altera roadmap; CHIEF não apaga resultado negativo. |
| CHIEF_ARCHITECT | SECURITY | DIRECT | SECURITY | Alargamento de escopo vs fronteira de segurança. | SECURITY veta alegação ou arquitectura insegura; CHIEF faz descope ou adia. |
| CHIEF_ARCHITECT | RESEARCH | DIRECT | NOVELTY | Visão vs anterioridade. | RESEARCH veta 'primeiro/inédito' sem varredura; CHIEF mantém ambição e corrige a alegação. |
| VERITAS | QUANTUM | DIRECT | SOUNDNESS | Exactidão clássica vs interpretação quântica. | VERITAS decide semântica; QUANTUM não promove float nem analogia a certificado. |
| VERITAS | HYBRID | DIRECT | SOUNDNESS | Status/residual vs despacho. | HYBRID não re-decide; contradição entre residual e status é incidente revisto por VERITAS. |
| VERITAS | CORE | DIRECT | SOUNDNESS | Motor vs verificador; primitivas partilhadas (parse_list, cmp, safe_eval). | Mudança em primitiva partilhada exige dupla aprovação CORE+VERITAS e bateria adversarial; CORE nunca aprova o próprio diff. |
| VERITAS | RED_TEAM | INDIRECT | SOUNDNESS | Severidade de bug semântico. | RED_TEAM classifica explorabilidade; VERITAS classifica violação normativa; ambos necessários. |
| VERITAS | EVIDENCE | DIRECT | SOUNDNESS | Schema de certificado vs certificados arquivados. | Mudança de schema exige versão e migração; EVIDENCE põe certificados antigos em quarentena, não os reescreve. |
| VERITAS | SECURITY | INDIRECT | SECURITY | REFUSED semântico vs recusa de segurança. | Motivos distintos e obrigatórios; recusa de segurança nunca é mascarada como UNKNOWN. |
| VERITAS | RESEARCH | INDIRECT | NOVELTY | Escopo formal vs generalização pública. | RESEARCH cita apenas o escopo formal declarado; VERITAS fornece a formulação científica. |
| QUANTUM | HYBRID | DIRECT | SECURITY | Despacho QPU vs indisponibilidade. | qpu permanece registado e indisponível; HYBRID recusa com motivo, QUANTUM não promete. |
| QUANTUM | CORE | INDIRECT | SOUNDNESS | Família EMARANHADO no motor e na VM. | Emaranhado não é transpilável nem codificável na VM (HALT); CORE não cria fallback silencioso. |
| QUANTUM | RED_TEAM | INDIRECT | MEASUREMENT | Interop como oráculo vs ataque. | SDK pode ser oráculo adversarial; resultado float não vira evidência de soundness. |
| QUANTUM | EVIDENCE | DIRECT | MEASUREMENT | Números de interop vs versões e escopo. | Todo número quântico cita SDK, versão e comando; SKIP tem cobertura zero. |
| QUANTUM | SECURITY | INDIRECT | SECURITY | Dependências opcionais vs superfície de ataque. | SDK é opcional e fora do núcleo; SECURITY aprova instalação e fixa versão. |
| QUANTUM | RESEARCH | DIRECT | NOVELTY | Alegação de vantagem/novidade quântica. | RESEARCH veta vantagem quântica sem hardware; QUANTUM veta inviabilidade técnica. |
| HYBRID | CORE | DIRECT | SECURITY | Expectativa de backend vs capacidade real (vm_isolated). | Capacidade medida prevalece; backend indisponível => REFUSED com motivo, nunca fallback silencioso. |
| HYBRID | RED_TEAM | INDIRECT | SOUNDNESS | Orçamento vs escape de orçamento. | Escape de orçamento é incidente de soundness; HYBRID congela despacho até reteste. |
| HYBRID | EVIDENCE | DIRECT | MEASUREMENT | NetBenefit vs recibo. | Nenhum custo é citado sem recibo; EVIDENCE veta número sem comando. |
| HYBRID | SECURITY | DIRECT | SECURITY | Isolamento vs throughput. | SECURITY veta redução de muros; HYBRID aceita recusa como resultado válido. |
| HYBRID | RESEARCH | INDIRECT | MEASUREMENT | Custo/benefício vs narrativa. | NetBenefit negativo é reportado com o mesmo peso do positivo. |
| CORE | RED_TEAM | DIRECT | SOUNDNESS | 'Não é bug' vs exploit reproduzível. | Exploit reproduzível é defeito até correcção ou limitação aceite; CORE não fecha sozinho. |
| CORE | EVIDENCE | DIRECT | MEASUREMENT | Mudança de código vs resultados antigos. | EVIDENCE põe resultados em quarentena; release exige re-execução no commit novo. |
| CORE | SECURITY | DIRECT | SECURITY | Desempenho vs muros de isolamento (RLIMIT). | SECURITY veta elevar RLIMIT_AS para fazer vm_isolated passar; incompatibilidade é BLOCKED_ENVIRONMENT. |
| CORE | RESEARCH | INDIRECT | NOVELTY | Implementação vs generalização. | RESEARCH não edita código; CORE não escreve secção de novidade. |
| RED_TEAM | EVIDENCE | DIRECT | MEASUREMENT | Achado vs reprodutibilidade. | EVIDENCE decide admissibilidade; sem comando e hash é HYPOTHESIS, não defeito. |
| RED_TEAM | SECURITY | DIRECT | SECURITY | Divulgação vs segredo operacional. | Relatório nunca contém chave ou token; SECURITY aprova redacção, não suprime o achado. |
| RED_TEAM | RESEARCH | INDIRECT | NOVELTY | Falha medida vs narrativa pública. | Falha medida entra nas limitações; RESEARCH não a pode omitir. |
| EVIDENCE | SECURITY | DIRECT | SECURITY | Recibo vs material sensível. | Recibo proíbe segredos; SECURITY audita campos; EVIDENCE guarda hash sem conteúdo sensível. |
| EVIDENCE | RESEARCH | DIRECT | MEASUREMENT | Escopo medido vs alegação. | EVIDENCE veta número sem recibo; RESEARCH veta conclusão sem escopo. |
| SECURITY | RESEARCH | INDIRECT | SECURITY | Limite técnico vs promessa pública. | Alegação pública de segurança exige modelo de ameaça e sonda; RESEARCH bloqueia publicação. |

Os 36 pares cobrem todas as combinações de 9 perfis dois a dois. Um par pode
ser `DIRECT` (fronteira directa de autoridade), `INDIRECT` (fronteira mediada
por um terceiro) ou `COEXISTENCE` (sem conflito material, com regra de
convivência registada).
## 7. Critérios de revisão

### 7.1 Regras de quórum

- Quórum mínimo: **dois aprovadores distintos** do autor.
- Todo o detentor de veto é obrigatoriamente aprovador do gate respectivo.
- O autor do artefacto nunca conta para o quórum do próprio artefacto.
- Um gate sem evidência executável não é aprovável.
- Recusa exige critério violado nomeado; aceite exige critério de aceite
  verificado.

### 7.2 Gates

#### G1 — Linguagem e conformidade

**Dispara com:** mudança de gramática; novo literal ou bloco; mudança de aritmética exacta

| Campo | Conteúdo |
|---|---|
| Aprovadores | `VERITAS`, `CORE` |
| Veto | `VERITAS` |
| Evidência | `python3 prototype/test_zephirum_standard.py`<br>`python3 prototype/test_zephirum_lang.py` |
| Aceite | exit 0 em ambos; 0.1+0.2==3/10 e 0.1*10==1; nenhum caso removido |
| Recusa | qualquer exit != 0; cobertura reduzida; exactidão trocada por float |
| Impedimento | autor não é único aprovador |

#### G2 — Compilador, kernel e soundness

**Dispara com:** mudança em nexa_core/decision_kernel; novo degrau da escada; correcção de veredicto

| Campo | Conteúdo |
|---|---|
| Aprovadores | `VERITAS`, `CORE` |
| Veto | `VERITAS` |
| Evidência | `python3 prototype/run_tests.py`<br>`python3 prototype/test_properties.py`<br>`python3 prototype/test_adversarial_certificates.py`<br>`python3 prototype/test_equivalence.py` |
| Aceite | 0 certificados falsos aceites; 0 respostas erradas; equivalência motor/verificador/transpilado; determinismo de CERT_HASH |
| Recusa | qualquer falso certificado; UNKNOWN convertido em necessidade; teste removido |
| Impedimento | CORE não aprova diff próprio |

#### G3 — Verificador independente

**Dispara com:** mudança em verify_certificate.py; novo campo de certificado; nova primitiva partilhada

| Campo | Conteúdo |
|---|---|
| Aprovadores | `VERITAS`, `RED_TEAM`, `EVIDENCE` |
| Veto | `VERITAS` |
| Evidência | `python3 prototype/test_adversarial_certificates.py`<br>`python3 prototype/test_equivalence.py`<br>`python3 prototype/test_contracts.py` |
| Aceite | RAW e REHASH obrigatórios rejeitados; verificação sem fonte declarada como limitada; schema estrito por kernel |
| Recusa | aceitação por acidente estrutural; verificador a importar decisão do motor; fonte ausente apresentada como verificação completa |
| Impedimento | VERITAS não aprova mudança própria sem CORE+RED_TEAM |

#### G4 — Nova família ou modelo

**Dispara com:** nova família em MODEL; novo backend de modelo; alargamento quântico

| Campo | Conteúdo |
|---|---|
| Aprovadores | `CHIEF_ARCHITECT`, `VERITAS`, `QUANTUM`, `SECURITY` |
| Veto | `VERITAS`, `SECURITY` |
| Evidência | `python3 prototype/run_tests.py`<br>`python3 prototype/test_contracts.py`<br>`python3 prototype/test_models.py`<br>`python3 prototype/test_entanglement.py` |
| Aceite | incremento mínimo reversível; contrato como máquina em 3 camadas; UNKNOWN honesto para caso subdeterminado; escopo declarado |
| Recusa | família sem teste adversarial; generalização a partir de uma família; dependência não aprovada |
| Impedimento | QUANTUM não aprova família não quântica sozinho |

#### G5 — VM e ISA

**Dispara com:** novo opcode; mudança de orçamento; fluxo de controle

| Campo | Conteúdo |
|---|---|
| Aprovadores | `CORE`, `SECURITY`, `RED_TEAM`, `VERITAS` |
| Veto | `SECURITY`, `VERITAS` |
| Evidência | `python3 prototype/test_vm.py` |
| Aceite | unidades == orçamento em cada recibo; laço só literal; JMPZ só para frente; trace determinístico |
| Recusa | programa gasta mais que o certificado; laço infinito codificável; salto para trás fora de LOOP |
| Impedimento | CORE não aprova sozinho |

#### G6 — Runtime e backend

**Dispara com:** novo backend; mudança de despacho; mudança de recibo

| Campo | Conteúdo |
|---|---|
| Aprovadores | `HYBRID`, `SECURITY`, `CORE`, `VERITAS` |
| Veto | `SECURITY`, `VERITAS` |
| Evidência | `python3 prototype/test_runtime.py`<br>`python3 prototype/test_models.py`<br>`python3 prototype/test_simulator.py` |
| Aceite | certificado inválido => zero unidades; divergência => REFUSED; backend ausente recusado com motivo |
| Recusa | execução antes do gate; sobrescrita de resposta certificada; fallback silencioso |
| Impedimento | HYBRID não aprova mudança de schema |

#### G7 — Isolamento de processo

**Dispara com:** mudança em zephirum_isolate; mudança de RLIMIT; novo backend isolado

| Campo | Conteúdo |
|---|---|
| Aprovadores | `SECURITY`, `RED_TEAM`, `EVIDENCE` |
| Veto | `SECURITY` |
| Evidência | `python3 prototype/test_isolate.py`<br>`python3 governance/probe_environment.py` |
| Aceite | filho morre sem derrubar hospedeiro; motivo explícito; sonda de spawn registada |
| Recusa | elevar limite para obter verde; declarar sandbox de FS/rede; apresentar falha de ambiente como PASS |
| Impedimento | SECURITY não aprova isolamento que implementou sozinho |

#### G8 — Confiança e chaves

**Dispara com:** novo emitente; mudança de assinatura; novo registo

| Campo | Conteúdo |
|---|---|
| Aprovadores | `SECURITY`, `EVIDENCE` |
| Veto | `SECURITY` |
| Evidência | `python3 prototype/test_trust.py` |
| Aceite | adulteração de qualquer campo quebra assinatura; emitente fora do registo rejeitado; contraprova entre duas bibliotecas quando disponíveis |
| Recusa | chave privada no repositório; assinatura sem registo; segredo em recibo |
| Impedimento | quem custodia a chave não assina o certificado |

#### G9 — Medição e alegação numérica

**Dispara com:** novo benchmark; número no README/paper; taxa de eliminação

| Campo | Conteúdo |
|---|---|
| Aprovadores | `EVIDENCE`, `RESEARCH` |
| Veto | `EVIDENCE` |
| Evidência | `python3 prototype/stress_test.py 5000`<br>`python3 prototype/falsification_200.py`<br>`python3 governance/probe_environment.py --out governance/receipts/env_probe.json` |
| Aceite | comando, seed, N, commit, versão; resultado negativo incluído; escopo explícito |
| Recusa | número sem recibo; extrapolação para domínio não medido; 500k citado sem execução registada |
| Impedimento | EVIDENCE não interpreta mérito |

#### G10 — Anterioridade e publicação

**Dispara com:** paper; anúncio; frase de novidade

| Campo | Conteúdo |
|---|---|
| Aprovadores | `RESEARCH`, `CHIEF_ARCHITECT` |
| Veto | `RESEARCH` |
| Evidência | `docs/NOVELTY_SWEEP.md`<br>`docs/PAPER_zephirum.md` |
| Aceite | varredura datada e citada; limitações publicadas; 'nenhum precedente localizado' com escopo |
| Recusa | 'primeiro' sem varredura; referência não verificada; analogia como prova |
| Impedimento | CHIEF não aprova novidade sozinho |

#### G11 — Release

**Dispara com:** tag; publicação; entrega ao proprietário

| Campo | Conteúdo |
|---|---|
| Aprovadores | `CHIEF_ARCHITECT`, `VERITAS`, `SECURITY`, `EVIDENCE` |
| Veto | `VERITAS`, `SECURITY`, `EVIDENCE` |
| Evidência | `python3 prototype/run_tests.py`<br>`python3 prototype/test_vm.py`<br>`python3 prototype/test_runtime.py`<br>`python3 prototype/test_adversarial_certificates.py` |
| Aceite | todas as baterias do commit verdes; recibo de ambiente anexado; limitações declaradas |
| Recusa | bateria vermelha; resultado antigo de commit diferente; limitação escondida |
| Impedimento | CORE não aprova a própria release |

#### G12 — Incidente de soundness

**Dispara com:** certificado falso aceite; resposta errada; escape de orçamento

| Campo | Conteúdo |
|---|---|
| Aprovadores | `RED_TEAM`, `VERITAS`, `SECURITY` |
| Veto | `VERITAS`, `SECURITY` |
| Evidência | `python3 prototype/run_tests.py`<br>`python3 prototype/test_adversarial_certificates.py` |
| Aceite | reprodução mínima; causa raiz; correcção + reteste; limitação registada se não corrigido |
| Recusa | fecho sem reteste; correcção silenciosa; atribuição a 'ambiente' sem sonda |
| Impedimento | CORE não fecha incidente sozinho |

## 8. Protocolo

O protocolo define como uma tarefa passa de «declarada» a «aceite», e o que
tem de ficar registado para que a passagem seja auditável.

### 8.1 Estados

- `PROFILE_ONLY`
- `PROPOSED`
- `SCOPED`
- `EXECUTED`
- `EVIDENCED`
- `REVIEWED`
- `ACCEPTED`
- `REFUSED`
- `UNKNOWN`
- `BLOCKED_ENVIRONMENT`

### 8.2 Transições permitidas

| De | Para | Requer |
|---|---|---|
| `PROFILE_ONLY` | `PROPOSED` | perfil válido no validador; autor declarado |
| `PROPOSED` | `SCOPED` | entradas e saídas declaradas; gate aplicável identificado |
| `SCOPED` | `EXECUTED` | comando executado; artefactos gerados |
| `EXECUTED` | `EVIDENCED` | recibo com hash; sonda de ambiente; nível de evidência |
| `EVIDENCED` | `REVIEWED` | dois revisores distintos do autor; critérios do gate verificados |
| `REVIEWED` | `ACCEPTED` | nenhum veto activo; dissenso registado se existir |
| `REVIEWED` | `REFUSED` | critério de recusa violado |
| `REVIEWED` | `UNKNOWN` | evidência insuficiente; nenhuma conversão em necessidade |
| `EXECUTED` | `BLOCKED_ENVIRONMENT` | sonda que mostre indisponibilidade; nenhuma alteração de limites para contornar |

### 8.3 Transições proibidas

- PROPOSED -> ACCEPTED (salta execução e evidência)
- EXECUTED -> ACCEPTED (salta revisão)
- BLOCKED_ENVIRONMENT -> ACCEPTED (ambiente indisponível não é aprovação)
- UNKNOWN -> RESIDUAL_COMPUTATION_REQUIRED (conversão automática proibida)

As proibições existem para impedir três fraudes: aceitar sem executar,
aceitar sem revisão independente, e converter indisponibilidade de ambiente em
aprovação.

### 8.4 Recibo de tarefa

Campos obrigatórios, na ordem canónica:

- `receipt_id`
- `agent`
- `task`
- `goal`
- `repository_commit`
- `timestamp_utc`
- `environment_probe_sha256`
- `commands`
- `artifacts`
- `evidence_level`
- `claims`
- `limitations`
- `conflicts`
- `signoffs`
- `status`

**Regras do recibo:**

- receipt_id = sha256 do corpo canónico sem o próprio id
- commands[] = {argv, cwd, exit_code, duration_s}
- artifacts[] = {path, sha256}
- claims[] = {text, level, scope}; level em A-E
- signoffs[] = {agent, decision, rationale}; mínimo 2, distintos do autor
- proibido: chaves privadas, tokens, passwords, segredos
- resultados negativos não podem ser omitidos

**Quem assina, em P0.** Enquanto nenhum agente estiver adoptado, o campo
`agent` identifica o executor real — operador humano ou trabalhador delegado —
e não um dos nove perfis. Escrever `agent: VERITAS` num recibo hoje seria
exactamente a alegação de instalação que a secção 0 proíbe; `signoffs` só pode
nomear perfis quando existir adopção verificada (fase P1 em diante) e o recibo
respectivo o provar. O validador não pode distinguir um identificador honesto
de um inventado: essa garantia é processual, não técnica, e é por isso que a
fase P1 exige três tarefas consecutivas com recibo completo antes de P2.

Um recibo é aceite pelo validador apenas se: tiver todos os campos
obrigatórios, `status` e `evidence_level` válidos, pelo menos dois `signoffs`
distintos do autor, `sha256` válido em todos os artefactos, `argv`/`cwd`/
`exit_code` em todos os comandos, nenhuma chave sensível, e
`receipt_id` igual ao sha256 do corpo canónico sem o próprio id.

### 8.5 Passagem de testemunho

- **Formato:** recibo JSON + artefactos + diff
- **Regra:** quem recebe não confia: re-executa o comando e compara hashes
- **Em caso de divergência:** REFUSED + incidente G12 se afectar soundness

### 8.6 Invariantes

- `I1 nenhuma resposta sem certificado verificável`
- `I2 UNKNOWN nunca vira necessidade`
- `I3 nenhuma alegação acima do nível de evidência`
- `I4 nenhum segredo em recibo`
- `I5 nenhum agente aprova o próprio trabalho`
- `I6 nenhum backend é usado sem sonda de capacidade`
- `I7 resultados negativos não são apagados`
- `I8 PROFILE_ONLY até adopção verificada`

## 9. Limitações do ambiente

Estas limitações são **medidas**, não presumidas. `governance/probe_environment.py`
executa a sonda; `governance/verify_governance.py` re-mede os itens `STABLE` e
falha se o ambiente deixou de corresponder ao declarado. Itens `VOLATILE` geram
aviso, nunca aprovação: obrigam a re-medir antes de decidir.

| ID | Alegação na data da sonda | Estabilidade | Re-medido em 2026-11-27 11:44 UTC | Consequência normativa |
|---|---|---|---|---|
| ENV-01 | Python 3.11.16 CPython, sem pytest/hypothesis; baterias são scripts com exit code. | `STABLE` | 3.11 | Gates usam `python3 <script>` e exit code, não descoberta de pytest. |
| ENV-02 | Runtime gVisor (release 4.19.0-gvisor); contagem de CPU inconsistente entre ferramentas (nproc=1, nproc --all=4, os.cpu_count=4). | `VOLATILE` | {nproc: 1, nproc_all: 4} | Nenhum agente infere capacidade de um único comando; registar todos. |
| ENV-03 | Sem GPU: /dev/nvidia* ausente. | `STABLE` | 0 dispositivos | Backends gpu/hpc/qpu permanecem registados e indisponíveis; QUANTUM não alega hardware. |
| ENV-04 | Nenhum servidor MCP configurado: /app/.agents/mcps/config.json = {"mcpServers": {}}. | `STABLE` | 0 servidores | Governança não pode depender de MCP; qualquer MCP futuro exige alteração deste documento. |
| ENV-05 | RLIMIT_AS de 128 MB impede o spawn do CPython neste host (ENOMEM); 256 MB funciona. | `STABLE` | {128: ENOMEM, 256: OK} | Backend vm_isolated recusa neste ambiente; test_isolate.py falha com IsolationFault. Não elevar o limite sem decisão de SECURITY. |
| ENV-06 | Dependências opcionais mudaram durante a auditoria: cryptography e pynacl ausentes às 11:34, presentes às 11:35 (instalação concorrente). | `VOLATILE` | {cryptography: presente, pynacl: presente} | Nenhum gate pode assumir cripto disponível; sonda obrigatória por execução; test_trust.py pode passar ou falhar consoante o momento. |
| ENV-07 | SDKs quânticos ausentes no momento da sonda: qiskit, cirq, pennylane não importáveis. | `VOLATILE` | {qiskit: presente, cirq: ausente, pennylane: ausente} | test_qinterop.py sai com SKIP e cobertura zero; não é PASS de interop. |
| ENV-08 | Isolamento de filesystem e rede não existe em Python puro (declarado em zephirum_isolate.py, §12). | `STABLE` | não sonda; declarado em `zephirum_isolate.py` §12 | SECURITY não pode alegar sandbox; container do SO é camada de deploy distinta. |
| ENV-09 | Registo de emitentes ausente: prototype/trusted_issuers.txt não existe; registo vazio por omissão. | `VOLATILE` | registo ausente | Nenhum certificado assinado é aceite sem registo explícito; teste T6 usa registo temporário. |
| ENV-10 | Ambiente partilhado e mutável entre trabalhadores concorrentes; o repositório pode ganhar ficheiros gerados. | `VOLATILE` | 1 ficheiro não versionado (`governance/`) | Recibos citam commit e hash; ficheiros gerados não versionados são removidos ou declarados. |

**Leitura da tabela.** `ENV-06` e `ENV-07` divergiram entre a sonda de
referência e a re-medição: dependências opcionais (`cryptography`, `pynacl`,
`qiskit`) apareceram durante a auditoria, por instalação concorrente no
ambiente partilhado. Por isso nenhum gate pode assumir cripto ou SDK quântico
disponível: a sonda é obrigatória por execução e o resultado tem de ir no
recibo. Uma execução de `test_qinterop.py` que sai com `SKIP` tem cobertura
zero e **não** é um `PASS` de interoperabilidade.

**O que o ambiente não tem, e a governança não pode fingir que tem:** QPU, GPU,
HPC, sandbox de filesystem, sandbox de rede, servidor MCP, agente instalado.

## 10. Caminho de adopção

A governança não passa de `PROFILE_ONLY` para execução por decreto. A passagem
é faseada e cada fase tem condição de saída verificável.

| Fase | Nome | Condição de saída |
|---|---|---|
| P0 | Perfis (estado actual) | validador PASS; nenhum agente declarado instalado |
| P1 | Recibos manuais | 3 tarefas consecutivas com recibo completo e revisão de 2 agentes |
| P2 | Gate local | verify_governance.py --receipt obrigatório antes de aceitar entrega |
| P3 | Execução delegada | apenas após P2 estável; cada agente corre com ferramentas mínimas e produz recibo; MCP só com SECURITY e configuração registada |

Estado actual: **P0**. Os perfis existem e o validador passa; nenhum agente
está declarado instalado. A fase P1 (recibos manuais) ainda não começou, e por
isso não existe neste repositório nenhum recibo de tarefa assinado por agentes.

## 11. Não-alegações

O que este documento **não** afirma, e que não pode ser inferido dele:

- Os nove agentes NÃO estão instalados, agendados ou em execução.
- Não existe servidor MCP configurado.
- Não existe QPU, GPU ou HPC disponível neste ambiente.
- Não existe sandbox de filesystem ou rede em Python puro.
- Não existe autenticação de emitente garantida: depende de dependência opcional e registo local.
- A governança não é imposta por runtime; é documento + validador local.
- Os números de 500.000 casos do README não foram re-executados nesta auditoria.
- Nenhum perfil prova que o agente correspondente exista como software.

Acresce, como consequência directa da secção 0: nenhum texto deste documento
constitui prova de que CHIEF ARCHITECT, VERITAS, QUANTUM, HYBRID, CORE,
RED TEAM, EVIDENCE, SECURITY ou RESEARCH existam como software, tenham
executado qualquer acção, ou tenham aprovado qualquer artefacto.

## 12. Registo de verificação

A publicação deste documento exige a execução do validador. Registo da execução
que acompanha esta versão:

| Item | Valor |
|---|---|
| Comando | `python3 governance/verify_governance.py` |
| Repositório | `zerum` @ `8fd1927` |
| Data (UTC) | 2026-11-27 |
| Resultado | `PASS` — 47 checks, 0 FAIL, 3 WARN |

| Exit code | `0` |
| Checks | **47 PASS, 0 FAIL, 3 WARN** |
| Avisos | `ENV-06`, `ENV-07`, `ENV-10` — todos `VOLATILE` (secção 9), nenhum afecta o veredicto |

Saída resumida (caminho do repositório abreviado):

```text
GOVERNANCE VERIFY — AGENT_GOVERNANCE_GEN1 v1.0
repo=<raiz>/zerum commit=8fd1927

[PASS] 9 perfis de agente (encontrados 9)
[PASS] ids e ordem exactos: CHIEF_ARCHITECT, VERITAS, QUANTUM, HYBRID, CORE, RED_TEAM, EVIDENCE, SECURITY, RESEARCH
[PASS] campos obrigatórios completos
[PASS] todos os perfis em PROFILE_ONLY
[PASS] deployment.agents_installed = false
[PASS] deployment.mcp_servers_installed = false
[PASS] deployment.runtime_enforced = false
[PASS] âncoras do repositório existem
[PASS] comandos citados apontam para ficheiros existentes
[PASS] gates referenciados existem
[PASS] matriz de conflitos com 36 pares (tem 36)
[PASS] matriz de conflitos válida
[PASS] todos os 36 pares únicos cobertos
[PASS] conflitos declarados por agente apontam para agentes válidos
[PASS] todo conflito declarado por agente consta da matriz
[PASS] toda a entrada da matriz é declarada por pelo menos um agente
[PASS] pelo menos 10 gates de revisão (12)
[PASS] ids de gate únicos
[PASS] gates com quórum, veto, evidência e critérios
[PASS] regras de separação de funções declaradas (6)
[PASS] nenhum agente acumula funções incompatíveis
[PASS] front matter: document = AGENT_GOVERNANCE_GEN1
[PASS] front matter: status = PROFILE_ONLY
[PASS] front matter: agents_installed = false
[PASS] front matter: mcp_servers_installed = false
[PASS] front matter: commit igual ao JSON
[PASS] documento contém secção: Perfis
[PASS] documento contém secção: Conflitos
[PASS] documento contém secção: Critérios de revisão
[PASS] documento contém secção: Protocolo
[PASS] documento contém secção: Limitações
[PASS] documento tem secção própria para cada um dos 9 perfis
[PASS] documento nomeia os 9 perfis pelo nome de exibição
[PASS] documento descreve os 12 gates de revisão
[PASS] documento declara as 10 limitações de ambiente
[PASS] documento reproduz os 36 pares de conflito
[PASS] documento marca PROFILE_ONLY pelo menos uma vez por perfil (26)
[PASS] documento contém a declaração explícita de não-instalação
[PASS] documento declara agents_installed = false no corpo
[PASS] limitações de ambiente declaradas (10)
[PASS] sonda de ambiente executada
[PASS] ENV-01 (python.version_major_minor) confere: 3.11
[PASS] ENV-02 (cpu.tools) confere: {'nproc': '1', 'nproc_all': '4'}
[PASS] ENV-03 (gpu.count) confere: 0
[PASS] ENV-04 (mcp.server_count) confere: 0
[PASS] ENV-05 (spawn) confere: {'128': 'ENOMEM', '256': 'OK'}
[WARN] ENV-06 (packages.crypto) volátil: declarado 'instável', agora {'cryptography': True, 'pynacl': True}
[WARN] ENV-07 (packages.quantum) volátil: declarado 'ausentes', agora {'qiskit': True, 'cirq': False, 'pennylane': False}
[PASS] ENV-09 (trust_registry.exists) confere: False
[WARN] ENV-10 (repo.dirty_files) volátil: declarado '>=0', agora 2

RESULT: PASS (47 PASS, 0 FAIL, 3 WARN)
```

As âncoras e o inventário foram verificados em `8fd1927`, o commit que o
validador reporta e que o JSON fixa; os ficheiros de governança entraram no
commit imediatamente seguinte e não alteram nenhuma âncora citada.

O hash da sonda de ambiente **não** é transcrito para este documento: inclui
`timestamp_utc` e muda a cada execução, pelo que o transcrever obrigaria a
reescrever a especificação a cada sonda — exactamente o tipo de número
volátil que a secção 9 proíbe citar. A prova legível por máquina é
`governance/receipts/env_probe.json`, regenerada por
`python3 governance/probe_environment.py --out governance/receipts/env_probe.json`.

**Teste negativo do protocolo.** O validador foi exercitado contra um recibo
bem-formado (PASS, 49 checks) e contra o mesmo recibo com um `signoff` removido
(FAIL: «pelo menos 2 signoffs» e «receipt_id = sha256 do corpo canónico»,
exit 1). Os ficheiros de teste foram gerados fora do repositório e não ficam
versionados: um recibo com assinaturas inventadas dentro do repositório seria
precisamente a fraude que a secção 8.4 existe para impedir.

O bloco acima é substituído pela saída real do validador; um `FAIL` no
documento normativo, nas âncoras ou nas limitações `STABLE` impede a publicação
desta especificação.
