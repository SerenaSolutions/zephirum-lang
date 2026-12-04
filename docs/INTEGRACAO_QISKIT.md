# Integração ZEPHIRUM ↔ Qiskit

**Estado:** adaptador experimental; a execução descrita nesta página é local, via Qiskit Aer.

## Objetivo

O adaptador traduz o subconjunto de portas declarado em um programa ZYQL para
um `qiskit.QuantumCircuit`. O núcleo do ZEPHIRUM não depende de Qiskit Aer
para importar o módulo ou validar a disponibilidade do SDK.

## Instalação

Para instalar o pacote com o SDK Qiskit:

```bash
pip install zephirum
```

Para habilitar também a simulação local com Qiskit Aer e as dependências de
integração de hardware declaradas pelo projeto:

```bash
pip install "zephirum[hardware]"
```

## Exemplo de simulação local

```python
from zephirum.adapters import qiskit_backend

programa = {
    "qubits": 2,
    "gates": [
        {"op": "h", "qubits": [0]},
        {"op": "cx", "qubits": [0, 1]},
    ],
}

if not qiskit_backend.disponivel():
    raise RuntimeError("Instale o SDK: pip install zephirum")

if not qiskit_backend.simulador_disponivel():
    raise RuntimeError('Instale o simulador: pip install "zephirum[hardware]"')

resultado = qiskit_backend.executar(programa, shots=1024, seed=7)
parecer = qiskit_backend.verificar(resultado)

assert parecer["valido"]
print(resultado["contagens"])
```

## Contrato atual

- Portas de um qubit: `h`, `x`, `y`, `z`, `s`, `sdg`, `t`, `tdg`.
- Rotações: `rx`, `ry`, `rz`, com `theta` numérico.
- Portas de dois qubits: `cx`, `cz`, `swap`.
- Limite declarado pelo adaptador: 1 a 24 qubits.
- Simulação: Qiskit Aer local, com número de shots e semente explícitos.
- Recibo: SHA3-256 sobre o conteúdo do resultado; detecta alteração do conteúdo,
  mas não comprova autoria nem substitui assinatura digital.

## Limites importantes

- `executar()` executa somente no simulador local Aer. Não submete jobs a uma QPU.
- A presença de Qiskit não implica que Qiskit Aer esteja instalado. O adaptador
  informa separadamente essa capacidade por `simulador_disponivel()`.
- A instalação do extra `hardware` disponibiliza dependências opcionais, mas
  não configura credenciais IBM Quantum nem comprova acesso a hardware.
- A compatibilidade com hardware real, transpilation por backend, filas, custos,
  calibração e resultados físicos precisa de testes específicos e evidências
  por dispositivo antes de ser anunciada como funcionalidade validada.

## Testes

A suíte `tests/test_adaptador_qiskit.py` cobre tradução, estados de referência,
reprodutibilidade por semente, integridade do recibo e recusa de programas fora
do contrato. Também cobre o diagnóstico quando Qiskit Aer está ausente.

Execute no ambiente de desenvolvimento:

```bash
pip install -e ".[hardware,test]"
pytest -q tests/test_adaptador_qiskit.py
```
