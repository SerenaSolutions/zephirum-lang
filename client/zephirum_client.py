"""Cliente Python do ZEPHIRUM Core.

Fala HTTP com o núcleo (ZCA, ponte OpenQASM 3 e verificador) sem dependência
externa. Nenhum float em decisão: o cliente transporta strings exatas.

Uso:
    from zephirum_client import Zephirum
    z = Zephirum()                        # usa ZEPHIRUM_URL do ambiente
    z.health()
    z.zca("limite", {"valor": "1.2", "limite": "1"})
    z.qasm3("OPENQASM 3.0; qubit[1] q; h q[0]; t q[0];")
    z.verify(cert, cert["hash"])

CLI:
    python3 zephirum_client.py health
    python3 zephirum_client.py zca limite valor=1.2 limite=1
    python3 zephirum_client.py qasm3 'OPENQASM 3.0; qubit[1] q; h q[0];'
"""
from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request

PADRAO_URL = "https://superagent-bf2cf472.base44.app/functions"


class ZephirumErro(RuntimeError):
    """Falha de transporte ou resposta inválida do núcleo."""


class Zephirum:
    def __init__(self, base_url: str | None = None, timeout: int = 45):
        self.base_url = (base_url or os.environ.get("ZEPHIRUM_URL") or PADRAO_URL).rstrip("/")
        self.timeout = timeout

    # ---------- transporte ----------
    def _pedir(self, rota: str, corpo: dict | None = None) -> dict:
        url = f"{self.base_url}/{rota}"
        dados = None if corpo is None else json.dumps(corpo).encode("utf-8")
        req = urllib.request.Request(url, data=dados, method="GET" if corpo is None else "POST")
        if dados is not None:
            req.add_header("content-type", "application/json")
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as r:
                return json.loads(r.read().decode("utf-8") or "{}")
        except urllib.error.HTTPError as e:
            try:
                return json.loads(e.read().decode("utf-8") or "{}")
            except Exception as exc:  # resposta não-JSON
                raise ZephirumErro(f"HTTP {e.code} em {rota}") from exc
        except Exception as exc:
            raise ZephirumErro(f"falha de rede em {rota}: {exc}") from exc

    # ---------- API ----------
    def health(self) -> dict:
        return self._pedir("zephirumZca")

    def regras(self) -> dict:
        return self._pedir("zephirumZca")

    def zca(self, op: str, args: dict | None = None) -> dict:
        """Executa uma regra do motor. Devolve veredito, prova e recibo."""
        if not isinstance(op, str) or not op:
            raise ValueError("op é obrigatório")
        return self._pedir("zephirumZca", {"op": op, "args": args or {}})

    def qasm3(self, programa: str) -> dict:
        """Decide se o circuito precisa de QPU: 1 Clifford, 0 não-Clifford, REFUSED."""
        if not isinstance(programa, str) or not programa.strip():
            raise ValueError("programa vazio")
        return self._pedir("zephirumQasm3", {"qasm": programa})

    def verify(self, cert: dict, hash_informado: str) -> dict:
        """Recalcula o recibo. Não confia em quem emitiu."""
        return self._pedir("zephirumVerify", {"cert": cert, "hash": hash_informado})

    # ---------- conveniências ----------
    def decidir(self, programa: str) -> str:
        """Veredito legível do circuito: 'clifford', 'nao_clifford' ou 'refused'."""
        r = self.qasm3(programa)
        v = r.get("veredito")
        return {1: "clifford", 0: "nao_clifford"}.get(v, "refused")

    def conferir(self, resposta: dict) -> bool:
        """Atalho: verifica o recibo contido numa resposta do motor."""
        cert = resposta.get("cert") or {}
        if not cert.get("hash"):
            return False
        return bool(self.verify(cert, cert["hash"]).get("ok"))


def _cli(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    z = Zephirum()
    comando, resto = argv[0], argv[1:]
    if comando == "health":
        d = z.health()
        print(json.dumps({k: d.get(k) for k in ("servico", "versao", "estado")}, indent=2, ensure_ascii=False))
        return 0
    if comando == "zca":
        if not resto:
            print("uso: zca <op> chave=valor ...")
            return 2
        op, pares = resto[0], resto[1:]
        args = dict(p.split("=", 1) for p in pares if "=" in p)
        d = z.zca(op, args)
        print(json.dumps({k: d.get(k) for k in ("veredito", "resultado", "ref", "prova")}, indent=2, ensure_ascii=False))
        return 0 if d.get("veredito") != "REFUSED" else 1
    if comando == "qasm3":
        if not resto:
            print("uso: qasm3 '<programa>'")
            return 2
        d = z.qasm3(resto[0])
        print(json.dumps({"veredito": d.get("veredito"), "motivo": d.get("motivo") or d.get("ref")}, indent=2, ensure_ascii=False))
        return 0
    print(f"comando desconhecido: {comando}")
    return 2


if __name__ == "__main__":
    raise SystemExit(_cli(sys.argv[1:]))
