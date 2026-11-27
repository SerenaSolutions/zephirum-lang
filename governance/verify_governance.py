#!/usr/bin/env python3
"""
VERIFY GOVERNANCE — validador local do protocolo AGENT_GOVERNANCE_GEN1.

O que este script faz (e não faz):
  FAZ: verifica a coerência interna dos perfis, a existência das âncoras no
       repositório, a completude da matriz de conflitos (36 pares), a
       separação de funções, os gates de revisão e a concordância entre o
       documento normativo e o JSON (front matter, 9 perfis, 12 gates,
       36 conflitos, 10 limitações de ambiente).
  FAZ: re-mede as limitações de ambiente marcadas STABLE e falha se o
       ambiente deixou de corresponder ao que a governança declara.
  FAZ: valida um recibo de tarefa (--receipt) contra o schema do protocolo.
  NÃO FAZ: executar agentes, instalar dependências, contactar a rede,
           alterar o repositório ou impor política em runtime.

Uso:
    python3 governance/verify_governance.py
    python3 governance/verify_governance.py --no-env
    python3 governance/verify_governance.py --receipt governance/receipts/RECEIPT-x.json

Exit 0 = todos os checks PASS (avisos não falham).
Exit 1 = pelo menos um FAIL.
"""
import argparse
import hashlib
import json
import os
import re
import shlex
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_JSON = os.path.join(HERE, "agents.gen1.json")
DEFAULT_MD = os.path.join(os.path.dirname(HERE), "docs", "AGENT_GOVERNANCE_GEN1.md")
AGENT_IDS = ["CHIEF_ARCHITECT", "VERITAS", "QUANTUM", "HYBRID", "CORE",
             "RED_TEAM", "EVIDENCE", "SECURITY", "RESEARCH"]
PRECEDENCE = {"SOUNDNESS", "SECURITY", "MEASUREMENT", "NOVELTY", "ARCHITECTURE"}
STATES = {"PROFILE_ONLY", "PROPOSED", "SCOPED", "EXECUTED", "EVIDENCED",
          "REVIEWED", "ACCEPTED", "REFUSED", "UNKNOWN", "BLOCKED_ENVIRONMENT"}
EVIDENCE_LEVELS = {"A", "B", "C", "D", "E"}
FORBIDDEN_KEYS = {"PRIVATE_KEY", "SECRET", "TOKEN", "PASSWORD", "API_KEY",
                  "PRIVATE_KEY_HEX", "SEED"}
HEX64 = re.compile(r"^[0-9a-f]{64}$")


class Report:
    def __init__(self):
        self.passes = 0
        self.fails = []
        self.warns = []

    def ok(self, msg):
        self.passes += 1
        print("[PASS] %s" % msg)

    def fail(self, msg):
        self.fails.append(msg)
        print("[FAIL] %s" % msg)

    def warn(self, msg):
        self.warns.append(msg)
        print("[WARN] %s" % msg)

    def check(self, cond, msg):
        if cond:
            self.ok(msg)
        else:
            self.fail(msg)
        return cond


def canonical(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=True,
                      separators=(",", ":"))


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def load_json(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def check_agents(doc, repo, rep):
    agents = doc.get("agents") or []
    ids = [a.get("id") for a in agents]
    rep.check(len(agents) == 9, "9 perfis de agente (encontrados %d)" % len(agents))
    rep.check(ids == AGENT_IDS, "ids e ordem exactos: %s" % ", ".join(AGENT_IDS))

    required = ("display_name", "mandate", "decides", "cannot_decide", "may_write",
                "must_not_write", "inputs", "outputs", "repo_anchors", "commands",
                "conflicts", "review_criteria", "recusal", "escalation",
                "primary_gates", "deployment_status")
    missing = []
    for a in agents:
        for key in required:
            if key not in a or a[key] in (None, "", []):
                missing.append("%s.%s" % (a.get("id"), key))
    rep.check(not missing, "campos obrigatórios completos" +
              ("" if not missing else " — falta: %s" % ", ".join(missing)))

    bad_status = [a["id"] for a in agents
                  if a.get("deployment_status") != "PROFILE_ONLY"]
    rep.check(not bad_status, "todos os perfis em PROFILE_ONLY" +
              ("" if not bad_status else " — %s" % bad_status))

    dep = doc.get("deployment") or {}
    rep.check(dep.get("agents_installed") is False, "deployment.agents_installed = false")
    rep.check(dep.get("mcp_servers_installed") is False,
              "deployment.mcp_servers_installed = false")
    rep.check(dep.get("runtime_enforced") is False, "deployment.runtime_enforced = false")

    missing_paths = []
    for a in agents:
        for rel in a.get("repo_anchors", []):
            if not os.path.exists(os.path.join(repo, rel)):
                missing_paths.append("%s -> %s" % (a["id"], rel))
    rep.check(not missing_paths, "âncoras do repositório existem" +
              ("" if not missing_paths else " — %s" % "; ".join(missing_paths)))

    bad_cmds = []
    for a in agents:
        for c in a.get("commands", []):
            if not command_paths_exist(c.get("cmd", ""), repo):
                bad_cmds.append("%s -> %s" % (a["id"], c.get("cmd")))
    rep.check(not bad_cmds, "comandos citados apontam para ficheiros existentes" +
              ("" if not bad_cmds else " — %s" % "; ".join(bad_cmds)))

    unknown_gates = []
    gate_ids = {g["id"] for g in doc.get("review_gates", [])}
    for a in agents:
        for g in a.get("primary_gates", []):
            if g not in gate_ids:
                unknown_gates.append("%s -> %s" % (a["id"], g))
        for c in a.get("commands", []):
            if c.get("gate") and c["gate"] not in gate_ids:
                unknown_gates.append("%s -> %s" % (a["id"], c["gate"]))
    rep.check(not unknown_gates, "gates referenciados existem" +
              ("" if not unknown_gates else " — %s" % unknown_gates))


def command_paths_exist(cmd, repo):
    if not cmd:
        return False
    if cmd.startswith("file:"):
        return os.path.exists(os.path.join(repo, cmd[5:]))
    try:
        argv = shlex.split(cmd)
    except ValueError:
        return False
    if not argv:
        return False
    if argv[0] != "python3":
        return False
    if len(argv) < 2 or not os.path.exists(os.path.join(repo, argv[1])):
        return False
    skip_next = False
    for token in argv[2:]:
        if skip_next:
            skip_next = False
            continue
        if token in ("--out", "--backend", "-o"):
            skip_next = True
            continue
        if token.startswith("-"):
            continue
        if "/" in token and not os.path.exists(os.path.join(repo, token)):
            return False
    return True


def check_conflicts(doc, rep):
    agents = {a["id"]: a for a in doc["agents"]}
    matrix = doc.get("conflict_matrix") or []
    rep.check(len(matrix) == 36, "matriz de conflitos com 36 pares (tem %d)" % len(matrix))
    seen = set()
    problems = []
    for e in matrix:
        a, b = e.get("a"), e.get("b")
        if a not in agents or b not in agents or a == b:
            problems.append("par inválido %s/%s" % (a, b))
            continue
        key = tuple(sorted((a, b)))
        if key in seen:
            problems.append("par duplicado %s/%s" % (a, b))
        seen.add(key)
        if e.get("type") not in ("DIRECT", "INDIRECT", "COEXISTENCE"):
            problems.append("tipo inválido em %s/%s" % (a, b))
        if e.get("precedence") not in PRECEDENCE:
            problems.append("precedência inválida em %s/%s" % (a, b))
        if not e.get("rule") or len(e["rule"]) < 20:
            problems.append("regra vazia em %s/%s" % (a, b))
    rep.check(not problems, "matriz de conflitos válida" +
              ("" if not problems else " — %s" % problems[:6]))
    rep.check(len(seen) == 36, "todos os 36 pares únicos cobertos")

    declared = set()
    for a in doc["agents"]:
        for other in a.get("conflicts", []):
            if other not in agents or other == a["id"]:
                declared.add("INVALID:%s->%s" % (a["id"], other))
            else:
                declared.add(tuple(sorted((a["id"], other))))
    invalid = [d for d in declared if isinstance(d, str)]
    rep.check(not invalid, "conflitos declarados por agente apontam para agentes válidos")
    rep.check(all(not isinstance(d, str) and d in seen for d in declared),
              "todo conflito declarado por agente consta da matriz")
    rep.check(all(d in declared for d in seen),
              "toda a entrada da matriz é declarada por pelo menos um agente")


def check_gates(doc, rep):
    gates = doc.get("review_gates") or []
    ids = [g.get("id") for g in gates]
    rep.check(len(gates) >= 10, "pelo menos 10 gates de revisão (%d)" % len(gates))
    rep.check(len(ids) == len(set(ids)), "ids de gate únicos")
    agents = {a["id"] for a in doc["agents"]}
    problems = []
    for g in gates:
        if len(g.get("approvers", [])) < 2:
            problems.append("%s: menos de 2 aprovadores" % g["id"])
        if not set(g.get("veto_holders", [])) <= set(g.get("approvers", [])):
            problems.append("%s: veto fora dos aprovadores" % g["id"])
        if not set(g.get("approvers", [])) <= agents:
            problems.append("%s: aprovador desconhecido" % g["id"])
        if not g.get("evidence"):
            problems.append("%s: sem evidência" % g["id"])
        if not g.get("accept") or not g.get("refuse"):
            problems.append("%s: sem critérios de aceite/recusa" % g["id"])
    rep.check(not problems, "gates com quórum, veto, evidência e critérios" +
              ("" if not problems else " — %s" % problems[:6]))


def check_separation(doc, rep):
    sod = doc.get("separation_of_duties") or {}
    rules = sod.get("rules") or []
    rep.check(len(rules) >= 5, "regras de separação de funções declaradas (%d)" % len(rules))
    problems = []
    for r in rules:
        left = set(r.get("generators", []) + r.get("attackers", []) +
                   r.get("measurers", []) + r.get("architects", []) +
                   r.get("custodians", []))
        right = set(r.get("certifiers", []) + r.get("signers", []) +
                    r.get("fixers", []) + r.get("interpreters", []))
        # Para S2/S6 os dois lados são certifiers vs signers/custodians.
        if r["id"] in ("S2", "S6"):
            left = set(r.get("certifiers", []))
            right = set(r.get("signers", []) + r.get("custodians", []))
        if r.get("assert_disjoint") and (left & right):
            problems.append("%s: sobreposição %s" % (r["id"], sorted(left & right)))
    rep.check(not problems, "nenhum agente acumula funções incompatíveis" +
              ("" if not problems else " — %s" % problems))


def probe_values():
    sys.path.insert(0, HERE)
    from probe_environment import build
    repo = os.path.dirname(HERE)
    return build(repo)


def measured(body, key):
    if key == "python.version_major_minor":
        return ".".join(body["python"]["version"].split(".")[:2])
    if key == "cpu.tools":
        return body["cpu"]["tools"]
    if key == "gpu.count":
        return len(body["gpu_devices"])
    if key == "mcp.server_count":
        return body["mcp"]["server_count"]
    if key == "spawn":
        return {str(p["limit_mb"]): p["outcome"] for p in body["spawn_probes"]}
    if key == "packages.crypto":
        return {k: body["packages"][k]["importable"] for k in ("cryptography", "pynacl")}
    if key == "packages.quantum":
        return {k: body["packages"][k]["importable"] for k in ("qiskit", "cirq", "pennylane")}
    if key == "trust_registry.exists":
        return body["trust_registry_file"]["exists"]
    if key == "repo.dirty_files":
        return body["repo"]["dirty_files"]
    return None


def check_environment(doc, rep):
    envs = doc.get("environment_limitations") or []
    rep.check(len(envs) >= 8, "limitações de ambiente declaradas (%d)" % len(envs))
    body = probe_values()
    rep.ok("sonda de ambiente executada (probe_hash=%s...)" % body["probe_hash"][:12])
    for e in envs:
        key = e.get("probe_key")
        if not key or key in ("code.claim",):
            continue
        got = measured(body, key)
        expected = e.get("expected")
        if got == expected:
            rep.ok("%s (%s) confere: %s" % (e["id"], key, got))
        elif e.get("stability") == "STABLE":
            rep.fail("%s (%s) divergiu: esperado %r, medido %r — actualizar a governança"
                     % (e["id"], key, expected, got))
        else:
            rep.warn("%s (%s) volátil: declarado %r, agora %r"
                     % (e["id"], key, expected, got))
    return body


def check_document(doc, md_path, rep):
    if not os.path.exists(md_path):
        rep.fail("documento normativo ausente: %s" % md_path)
        return
    text = open(md_path, encoding="utf-8").read()
    fm = {}
    if text.startswith("---"):
        block = text.split("---", 2)[1]
        for line in block.splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                fm[k.strip()] = v.strip()
    rep.check(fm.get("document") == "AGENT_GOVERNANCE_GEN1",
              "front matter: document = AGENT_GOVERNANCE_GEN1")
    rep.check(fm.get("status") == "PROFILE_ONLY", "front matter: status = PROFILE_ONLY")
    rep.check(fm.get("agents_installed") == "false",
              "front matter: agents_installed = false")
    rep.check(fm.get("mcp_servers_installed") == "false",
              "front matter: mcp_servers_installed = false")
    rep.check(fm.get("repository_commit") == doc["document"]["repository"]["commit_short"],
              "front matter: commit igual ao JSON")
    for needle in ("Perfis", "Conflitos", "Critérios de revisão", "Protocolo",
                   "Limitações"):
        rep.check(needle.lower() in text.lower(),
                  "documento contém secção: %s" % needle)


def check_document_consistency(doc, md_path, rep):
    """Confirma que o documento normativo cobre o JSON: perfis, gates,
    conflitos e limitações, sem omissões silenciosas."""
    if not os.path.exists(md_path):
        return  # ausência já reportada por check_document
    text = open(md_path, encoding="utf-8").read()

    missing = [a["id"] for a in doc["agents"] if ("### %s" % a["id"]) not in text]
    rep.check(not missing, "documento tem secção própria para cada um dos 9 perfis" +
              ("" if not missing else " — falta %s" % missing))

    missing = [a["id"] for a in doc["agents"] if a["display_name"] not in text]
    rep.check(not missing, "documento nomeia os 9 perfis pelo nome de exibição" +
              ("" if not missing else " — falta %s" % missing))

    missing = [g["id"] for g in doc["review_gates"]
               if ("#### %s —" % g["id"]) not in text]
    rep.check(not missing, "documento descreve os 12 gates de revisão" +
              ("" if not missing else " — falta %s" % missing))

    missing = [e["id"] for e in doc["environment_limitations"]
               if e["id"] not in text]
    rep.check(not missing, "documento declara as 10 limitações de ambiente" +
              ("" if not missing else " — falta %s" % missing))

    missing = []
    for e in doc["conflict_matrix"]:
        row = re.compile(r"^\|\s*%s\s*\|\s*%s\s*\|"
                         % (re.escape(e["a"]), re.escape(e["b"])), re.M)
        if not row.search(text):
            missing.append("%s/%s" % (e["a"], e["b"]))
    rep.check(not missing, "documento reproduz os 36 pares de conflito" +
              ("" if not missing else " — falta %s" % missing[:6]))

    n_profile_only = text.count("PROFILE_ONLY")
    rep.check(n_profile_only >= len(doc["agents"]),
              "documento marca PROFILE_ONLY pelo menos uma vez por perfil (%d)"
              % n_profile_only)

    rep.check("Perfis não são agentes instalados" in text,
              "documento contém a declaração explícita de não-instalação")
    rep.check("agents_installed = false" in text,
              "documento declara agents_installed = false no corpo")


def walk_keys(obj, found):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k.upper() in FORBIDDEN_KEYS:
                found.append(k)
            walk_keys(v, found)
    elif isinstance(obj, list):
        for v in obj:
            walk_keys(v, found)


def check_receipt(path, doc, rep):
    rep.ok("a validar recibo: %s" % path)
    r = load_json(path)
    req = doc["protocol"]["receipt_required_fields"]
    missing = [f for f in req if f not in r]
    rep.check(not missing, "recibo tem campos obrigatórios" +
              ("" if not missing else " — falta %s" % missing))
    rep.check(r.get("status") in STATES, "estado do recibo válido: %r" % r.get("status"))
    rep.check(r.get("evidence_level") in EVIDENCE_LEVELS,
              "nível de evidência A-E: %r" % r.get("evidence_level"))
    sign = r.get("signoffs") or []
    rep.check(len(sign) >= 2, "pelo menos 2 signoffs")
    rep.check(all(s.get("agent") != r.get("agent") for s in sign),
              "autor não assina o próprio recibo")
    arts = r.get("artifacts") or []
    bad_art = [a for a in arts if not HEX64.match(str(a.get("sha256", "")))]
    rep.check(not bad_art, "artefactos com sha256 válido")
    cmds = r.get("commands") or []
    rep.check(all({"argv", "cwd", "exit_code"} <= set(c) for c in cmds),
              "comandos com argv/cwd/exit_code")
    secrets = []
    walk_keys(r, secrets)
    rep.check(not secrets, "recibo sem chaves sensíveis" +
              ("" if not secrets else " — %s" % secrets))
    rid = r.get("receipt_id")
    if rid:
        body = {k: v for k, v in r.items() if k != "receipt_id"}
        rep.check(rid == hashlib.sha256(canonical(body).encode()).hexdigest(),
                  "receipt_id = sha256 do corpo canónico")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Validador da governança Gen 1")
    ap.add_argument("--json", default=DEFAULT_JSON)
    ap.add_argument("--md", default=DEFAULT_MD)
    ap.add_argument("--repo", default=os.path.dirname(HERE))
    ap.add_argument("--receipt", action="append", default=[])
    ap.add_argument("--no-env", action="store_true")
    args = ap.parse_args(argv)

    doc = load_json(args.json)
    rep = Report()
    print("GOVERNANCE VERIFY — %s v%s" % (doc["document"]["id"],
                                          doc["document"]["version"]))
    print("repo=%s commit=%s\n" % (os.path.abspath(args.repo),
                                   doc["document"]["repository"]["commit_short"]))
    check_agents(doc, os.path.abspath(args.repo), rep)
    check_conflicts(doc, rep)
    check_gates(doc, rep)
    check_separation(doc, rep)
    check_document(doc, args.md, rep)
    check_document_consistency(doc, args.md, rep)
    if args.no_env:
        rep.warn("sonda de ambiente ignorada (--no-env)")
    else:
        check_environment(doc, rep)
    for path in args.receipt:
        check_receipt(path, doc, rep)

    print("\nRESULT: %s (%d PASS, %d FAIL, %d WARN)" %
          ("PASS" if not rep.fails else "FAIL", rep.passes,
           len(rep.fails), len(rep.warns)))
    if rep.fails:
        for f in rep.fails:
            print("  - %s" % f)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
