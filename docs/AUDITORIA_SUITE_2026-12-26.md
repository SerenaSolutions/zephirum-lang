# Auditoria da suíte de testes — 26/12/2026

**Defeito relatado:** erro no código do ZEPHIRUM.
**Resultado:** confirmado. Não era um erro de lógica de linguagem, era um erro
estrutural na suíte que impedia qualquer verificação de rodar.

## 1. Sintoma

```
$ python -m pytest tests -q
INTERNALERROR> tests/test_kem.py:7: raise SystemExit(0)
INTERNALERROR> SystemExit: 0
1 error in 0.81s
```

A suíte não falhava: ela **abortava na coleta**. Nenhum teste rodava. Um erro
assim é pior que um teste vermelho, porque o gate de CI parece existir e não
verifica nada.

## 2. Causa raiz

Três arquivos tratavam dependência opcional ausente como evento fatal:

| Arquivo | Mecanismo | Efeito sob pytest |
|---|---|---|
| `tests/test_kem.py` | `raise SystemExit(0)` no nível do módulo | INTERNALERROR, mata a coleta |
| `tests/test_modulos_orfaos.py` | `except Exception` contava extra ausente como FALHA | falso vermelho permanente |
| `tests/test_qroute.py` | import de `qiskit_ibm_runtime` dentro da função | erro em vez de pulo |

Além disso, quatro provas em formato de script (`test_auditkit.py`,
`test_cirq.py`, `test_protocols.py`, `test_modulos_orfaos.py`) eram coletadas
pelo pytest, embora o CI já as executasse pelo caminho de script. O CI só
passava porque instalava todas as dependências opcionais de uma vez; em
qualquer ambiente parcial, a suíte morria.

## 3. Correção

1. `tests/conftest.py` declara `collect_ignore` para as quatro provas em
   formato de script. Elas continuam rodando pelo caminho que o CI já usa.
2. `test_kem.py` usa `pytest.importorskip("pqcrypto")`: extra ausente é pulo
   declarado, com motivo visível no relatório.
3. `test_modulos_orfaos.py` separa `ImportError` em contador de pulos. O
   contador de falhas volta a significar falha.
4. `test_qroute.py` usa `pytest.importorskip("qiskit_ibm_runtime")`.
5. `vercel.json` recebe `ignoreCommand` que cancela build de branches
   `dependabot/*`, que estouravam o limite de 100 deploys/dia do plano free
   (cada push dispara 5 projetos ligados ao mesmo repositório).

## 4. Medição

| Estado | Resultado |
|---|---|
| Antes | coleta abortada, 0 testes executados |
| Depois da correção da coleta | 261 passam, 2 falham, 2 pulam |
| Depois da correção dos pulos | **262 passam, 3 pulam, 0 falham** |

Reprodução:

```
pip install -e . pqcrypto
python -m pytest tests -q
```

## 5. Regra que passa a valer

Dependência opcional ausente é **pulo com motivo**, nunca falha e nunca
abort. Falha significa afirmação falsa, não ambiente incompleto. Um gate que
não consegue distinguir as duas coisas não é gate.
