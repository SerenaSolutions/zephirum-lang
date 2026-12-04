# Cliente Python — ZEPHIRUM Core

Fala HTTP com o núcleo (motor ZCA, ponte OpenQASM 3 e verificador). Sem dependência externa.

## Usar

```python
from zephirum_client import Zephirum

z = Zephirum()                                  # lê ZEPHIRUM_URL do ambiente
r = z.zca("limite", {"valor": "1.2", "limite": "1"})
print(r["veredito"], r["resultado"]["margem"])   # 1  1/5
print(z.conferir(r))                             # True, recibo verificado
z.decidir("OPENQASM 3.0; qubit[1] q; h q[0]; t q[0];")   # 'nao_clifford'
```

## CLI

```bash
python3 zephirum_client.py health
python3 zephirum_client.py zca ppm_mgm3 ppm=25 massa_molar=46.01
python3 zephirum_client.py qasm3 'OPENQASM 3.0; qubit[1] q; h q[0];'
```

## Testes

```bash
python3 -m pytest test_zephirum_client.py -q                    # contrato local
ZEPHIRUM_LIVE=1 python3 -m pytest test_zephirum_client.py -q    # integração ao vivo
```

## Regras

1. Nenhum float em decisão: o cliente transporta strings exatas.
2. `decidir()` traduz o trivalente: `clifford`, `nao_clifford`, `refused`.
3. `conferir()` verifica o recibo no servidor, nunca confia no que chegou.
4. Falha de rede vira `ZephirumErro`, nunca exceção crua de biblioteca.
