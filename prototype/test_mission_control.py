#!/usr/bin/env python3
"""
Bateria da camada de execução do Mission Control (Gen 1).
T1 leitura autónoma · T2 bloqueio de nível · T3 aprovação humana (push main)
T4 timeout · T5 dependências · T6 adulteração da cadeia · T7 recibo da missão
"""
import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mission_control import Executor, verify_chain, _seal


def main():
    tmp = tempfile.mkdtemp()
    open(os.path.join(tmp, "f.txt"), "w").write("ok\n")
    ok_count = 0

    # T1: nível 1 lê
    ex = Executor(tmp)
    e = ex.execute("cat f.txt", 1)
    assert e["allowed"] and e["exit"] == 0 and "ok" in e["stdout_tail"], e
    print("T1 PASS — leitura autónoma executa e registra")
    ok_count += 1

    # T2: nível 1 recusa escrita
    e = ex.execute("touch novo.txt", 1)
    assert not e["allowed"] and "not allowed at level 1" in e["reason"], e
    assert not os.path.exists(os.path.join(tmp, "novo.txt"))
    print("T2 PASS — nível 1 recusa escrita (fail-closed)")
    ok_count += 1

    # T3: push para main exige aprovação humana, nunca executa
    e = ex.execute("git push origin main", 2)
    assert e["needs_approval"] and e["exit"] is None, e
    print("T3 PASS — push para main: needs_approval, zero execução")
    ok_count += 1

    # T4: timeout real
    ex2 = Executor(tmp, timeout=1)
    e = ex2.execute("python3 -c \"import time; time.sleep(5)\"", 2)
    assert e["exit"] == "TIMEOUT", e
    print("T4 PASS — timeout enforçado")
    ok_count += 1

    # T5: dependência falhada -> SKIPPED
    ex3 = Executor(tmp)
    receipt = ex3.run_mission([
        {"id": "a", "cmd": "false", "level": 1},
        {"id": "b", "cmd": "echo nao_deveria", "level": 1,
         "depends_on": ["a"]},
    ])
    assert receipt["tasks"]["b"]["status"] == "SKIPPED", receipt
    assert receipt["mission_ok"] is False
    print("T5 PASS — dependência falhada bloqueia a tarefa seguinte")
    ok_count += 1

    # T6: adulterar a cadeia quebra a verificação
    ex4 = Executor(tmp)
    ex4.execute("echo um", 1)
    ex4.execute("echo dois", 1)
    ok, idx = verify_chain(ex4.chain)
    assert ok and idx == -1
    forged = [dict(x) for x in ex4.chain]
    forged[0]["cmd"] = "echo FORJADO"
    ok, idx = verify_chain(forged)
    assert not ok and idx == 0
    print("T6 PASS — adulteração detectada na cadeia hash-linked")
    ok_count += 1

    # T7: recibo determinístico e cadeia intacta
    ex5 = Executor(tmp)
    r1 = ex5.run_mission([{"id": "x", "cmd": "echo receita", "level": 1}])
    assert r1["chain_ok"] and r1["tasks"]["x"]["exit"] == 0, r1
    assert len(r1["receipt_hash"]) == 64
    print("T7 PASS — recibo da missão selado (SHA-256)")
    ok_count += 1

    print("\nRESULTADO: PASS — %d/7 camada de execução auditável" % ok_count)
    return 0


if __name__ == "__main__":
    sys.exit(main())
