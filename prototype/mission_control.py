#!/usr/bin/env python3
"""
MISSION CONTROL — camada de execução auditável (Gen 1).
=======================================================

O painel Serena Mission Control (Lovable) planeja e distribui, mas não
executa. Esta é a peça que falta: um executor mínimo, com níveis de
autonomia, bloqueio de comandos perigosos e cadeia de registo imutável.

Níveis de autonomia (arquitetura de 3 níveis):
  nível 1 — autónomo:        apenas leitura (ls, cat, git status/log/diff, testes)
  nível 2 — supervisionado:  escrita em workspace, git add/commit/branch, testes
  nível 3 — aprovação humana: push, deploy, publicação, exclusão — o executor
                             NÃO executa; devolve needs_approval=True

Regras:
  1. Falha de validação de segurança BLOQUEIA (fail-closed).
  2. Cada acção entra numa cadeia hash-linked (SHA-256); alterar uma linha
     quebra a cadeia inteira.
  3. Nada é simulado: exit code, stdout/stderr e duração são reais.
  4. Dependências respeitadas: tarefa com dependência falhada é SKIPPED.

Uso:
  python3 mission_control.py "ls prototype" --level 1
  python3 mission_control.py --mission missao.json
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import time

LEVEL_NAMES = {1: "autonomous_read", 2: "supervised_branch",
               3: "human_approval"}

# comandos permitidos por nível (prefixo, case-sensitive)
READ_ALLOW = ("ls", "cat", "head", "tail", "grep", "find", "wc", "git status",
              "git log", "git diff", "git branch", "python3 -m pytest",
              "python3 conformance", "echo", "pwd", "which")
WRITE_ALLOW = ("python3 ", "mkdir", "cp ", "mv ", "touch ", "git add",
               "git checkout -b", "git commit", "sh install.sh", "gcc ",
               "unzip ", "tee ")

# padrões SEMPRE bloqueados (qualquer nível) — exigem aprovação humana
DANGER = [
    (re.compile(r"git\s+push[^\n]*\b(main|master)\b"), "push to main"),
    (re.compile(r"\brm\s+-rf?\s+/(\s|$)"), "rm -rf /"),
    (re.compile(r"\b(sudo|su)\b"), "privilege escalation"),
    (re.compile(r"curl\s+http://"), "plaintext http"),
    (re.compile(r"\b(shutdown|reboot|mkfs|dd\s+if=)\b"), "destructive system op"),
    (re.compile(r"(deploy|publish|release)\b.*(--force|-f)\b"), "forced deploy"),
]


def _canon(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"))


def _seal(entry):
    h = hashlib.sha256(_canon(entry).encode()).hexdigest()
    entry = dict(entry)
    entry["hash"] = h
    return entry


def verify_chain(entries):
    """Confere a cadeia inteira; devolve (ok, índice_da_primeira_falha)."""
    prev = "genesis"
    for i, e in enumerate(entries):
        body = {k: v for k, v in e.items() if k != "hash"}
        if body.get("prev_hash") != prev:
            return False, i
        if _seal(body)["hash"] != e.get("hash"):
            return False, i
        prev = e["hash"]
    return True, -1


class Executor:
    def __init__(self, workspace, timeout=60):
        self.workspace = os.path.abspath(workspace)
        self.timeout = timeout
        self.chain = []

    # ---------------------------------------------------------- validation
    def _check(self, cmd, level):
        for rx, label in DANGER:
            if rx.search(cmd):
                return False, "needs human approval: %s" % label, True
        allow = READ_ALLOW if level == 1 else READ_ALLOW + WRITE_ALLOW
        if not any(cmd.strip().startswith(a) for a in allow):
            return False, "command not allowed at level %d (%s)" % (
                level, LEVEL_NAMES[level]), False
        return True, "allowed", False

    # ---------------------------------------------------------- execution
    def execute(self, cmd, level=1):
        allowed, reason, needs_approval = self._check(cmd, level)
        entry = {
            "seq": len(self.chain),
            "ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "cmd": cmd,
            "level": level,
            "level_name": LEVEL_NAMES[level],
            "allowed": allowed,
            "reason": reason,
            "needs_approval": needs_approval,
            "exit": None,
            "duration_ms": 0,
            "stdout_tail": "",
            "stderr_tail": "",
            "prev_hash": self.chain[-1]["hash"] if self.chain else "genesis",
        }
        if allowed:
            t0 = time.time()
            try:
                p = subprocess.run(cmd, shell=True, cwd=self.workspace,
                                   capture_output=True, text=True,
                                   timeout=self.timeout)
                entry["exit"] = p.returncode
                entry["stdout_tail"] = p.stdout[-500:]
                entry["stderr_tail"] = p.stderr[-500:]
            except subprocess.TimeoutExpired:
                entry["exit"] = "TIMEOUT"
                entry["stderr_tail"] = "timeout after %ss" % self.timeout
            entry["duration_ms"] = int((time.time() - t0) * 1000)
        entry = _seal(entry)
        self.chain.append(entry)
        return entry

    # ---------------------------------------------------------- missions
    def run_mission(self, tasks):
        """tasks: [{"id","cmd","level","depends_on":[...]}]"""
        results = {}
        for t in tasks:
            deps = t.get("depends_on", [])
            broken = [d for d in deps if results.get(d, {}).get("exit") != 0]
            if broken:
                results[t["id"]] = {"id": t["id"], "status": "SKIPPED",
                                    "why": "dependency failed: %s" % broken}
                continue
            e = self.execute(t["cmd"], int(t.get("level", 1)))
            results[t["id"]] = {"id": t["id"], "status": "RAN",
                                "exit": e["exit"],
                                "needs_approval": e["needs_approval"],
                                "hash": e["hash"]}
        ok, idx = verify_chain(self.chain)
        receipt = {
            "mission_ok": ok and all(
                r.get("exit") == 0 or r.get("status") == "SKIPPED"
                for r in results.values()),
            "chain_ok": ok, "chain_broken_at": idx,
            "tasks": results, "chain_len": len(self.chain),
            "head_hash": self.chain[-1]["hash"] if self.chain else None,
        }
        receipt["receipt_hash"] = hashlib.sha256(
            _canon(receipt).encode()).hexdigest()
        return receipt


def main(argv):
    if "--mission" in argv:
        path = argv[argv.index("--mission") + 1]
        tasks = json.load(open(path, encoding="utf-8"))
        ex = Executor(os.getcwd())
        receipt = ex.run_mission(tasks)
        print(json.dumps(receipt, indent=2, ensure_ascii=False))
        return 0 if receipt["mission_ok"] else 1
    level = 1
    if "--level" in argv:
        level = int(argv[argv.index("--level") + 1])
        argv = [a for i, a in enumerate(argv) if a != "--level" and
                (i == 0 or argv[i - 1] != "--level")]
    cmd = " ".join(argv[1:]) or "pwd"
    ex = Executor(os.getcwd())
    e = ex.execute(cmd, level)
    print(json.dumps({k: e[k] for k in ("cmd", "level_name", "allowed",
                                        "reason", "exit", "duration_ms",
                                        "stdout_tail", "needs_approval")},
                     indent=2, ensure_ascii=False))
    return 0 if e["allowed"] and e["exit"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
