#!/usr/bin/env python3
"""
ENVIRONMENT PROBE — evidência executável das limitações do ambiente local.

A governança Gen 1 não pode afirmar capacidades de memória: cada gate que
depende do ambiente (dependências opcionais, isolamento de processo, SDK
quântico, MCP) tem de produzir um recibo datado, com valores observados.

Este script NÃO instala nada, NÃO altera o repositório e NÃO contacta a rede
por omissão. Só mede o que está presente e devolve JSON canónico com hash.

Uso:
    python3 governance/probe_environment.py
    python3 governance/probe_environment.py --out governance/receipts/env_probe.json
    python3 governance/probe_environment.py --network      # opcional, explícito

Saída: JSON com `probe_hash` = SHA-256 do corpo canónico (sem o próprio hash).
Exit 0 = sonda executada (mesmo que o ambiente seja limitado).
Exit 2 = falha interna da sonda.
"""
import argparse
import glob
import hashlib
import json
import os
import platform
import subprocess
import sys
import time
from datetime import datetime, timezone

PROBE_VERSION = "1.0"
MCP_CONFIG = "/app/.agents/mcps/config.json"
OPTIONAL_DEPS = (
    "qiskit", "cirq", "pennylane",
    "cryptography", "pynacl",
    "numpy", "scipy", "sympy",
    "pytest", "hypothesis", "z3",
)
RLIMIT_PROBES_MB = (128, 256)


def _canonical(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=True,
                      separators=(",", ":"))


def _digest(obj):
    return hashlib.sha256(_canonical(obj).encode("utf-8")).hexdigest()


def _version_of(name):
    try:
        from importlib import metadata
        dist = "pynacl" if name == "pynacl" else name
        return metadata.version(dist)
    except Exception:
        return None


IMPORT_NAMES = {"pynacl": "nacl"}


def _packages():
    out = {}
    for name in OPTIONAL_DEPS:
        module = IMPORT_NAMES.get(name, name)
        try:
            __import__(module)
            out[name] = {"importable": True, "version": _version_of(name)}
        except Exception:
            out[name] = {"importable": False, "version": None}
    return out


def _mcp():
    info = {"config_path": MCP_CONFIG, "exists": os.path.exists(MCP_CONFIG),
            "server_count": None, "servers": []}
    if info["exists"]:
        try:
            with open(MCP_CONFIG) as fh:
                cfg = json.load(fh)
            servers = cfg.get("mcpServers") or {}
            info["server_count"] = len(servers)
            info["servers"] = sorted(servers)
        except Exception as exc:
            info["error"] = "%s: %s" % (type(exc).__name__, exc)
    return info


def _spawn_probe(limit_mb):
    """Tenta lançar um filho Python com RLIMIT_AS = limit_mb.

    Devolve {"limit_mb", "outcome": "OK"|"ENOMEM"|"OTHER", "detail"}.
    É a sonda que explica por que `--backend vm_isolated` recusa neste host.
    """
    import resource

    def preexec(mb=limit_mb):
        resource.setrlimit(resource.RLIMIT_AS, (mb * 1024 * 1024,) * 2)

    try:
        proc = subprocess.run(
            [sys.executable, "-c", "import json,fractions;print('ok')"],
            capture_output=True, text=True, timeout=30, preexec_fn=preexec)
        if proc.returncode == 0:
            return {"limit_mb": limit_mb, "outcome": "OK",
                    "detail": proc.stdout.strip()}
        return {"limit_mb": limit_mb, "outcome": "OTHER",
                "detail": (proc.stderr or "").strip()[-300:]}
    except OSError as exc:
        outcome = "ENOMEM" if getattr(exc, "errno", None) == 12 else "OTHER"
        return {"limit_mb": limit_mb, "outcome": outcome,
                "detail": "%s: %s" % (type(exc).__name__, exc)}


def _meminfo():
    out = {}
    try:
        with open("/proc/meminfo") as fh:
            for line in fh:
                key = line.split(":", 1)[0]
                if key in ("MemTotal", "MemAvailable", "MemFree"):
                    out[key] = line.split(":", 1)[1].strip()
    except Exception:
        pass
    return out


def _nproc():
    """nproc e nproc --all podem discordar em runtimes gVisor."""
    def run(args):
        try:
            p = subprocess.run(args, capture_output=True, text=True, timeout=15)
            return p.stdout.strip() if p.returncode == 0 else None
        except Exception:
            return None
    return {"nproc": run(["nproc"]), "nproc_all": run(["nproc", "--all"])}


def _cgroup():
    out = {}
    for path in ("/sys/fs/cgroup/cpu/cpu.cfs_quota_us",
                 "/sys/fs/cgroup/cpu/cpu.cfs_period_us",
                 "/sys/fs/cgroup/memory/memory.limit_in_bytes",
                 "/sys/fs/cgroup/memory/memory.usage_in_bytes"):
        try:
            with open(path) as fh:
                out[path] = fh.read().strip()
        except Exception:
            out[path] = None
    return out


def _git(repo):
    def run(args):
        try:
            p = subprocess.run(["git", "-C", repo] + args, capture_output=True,
                               text=True, timeout=30)
            return p.stdout.strip() if p.returncode == 0 else None
        except Exception:
            return None
    status = run(["status", "--porcelain"])
    return {
        "commit": run(["rev-parse", "HEAD"]),
        "commit_short": run(["rev-parse", "--short", "HEAD"]),
        "branch": run(["rev-parse", "--abbrev-ref", "HEAD"]),
        "dirty_files": len(status.splitlines()) if status else 0,
    }


def _network_probe():
    import urllib.request
    try:
        with urllib.request.urlopen("https://pypi.org", timeout=5) as resp:
            return {"reachable": True, "status": resp.status}
    except Exception as exc:
        return {"reachable": False, "detail": "%s: %s" % (type(exc).__name__, exc)}


def build(repo, network=False):
    cpu_affinity = None
    if hasattr(os, "sched_getaffinity"):
        try:
            cpu_affinity = len(os.sched_getaffinity(0))
        except Exception:
            cpu_affinity = None
    body = {
        "probe_version": PROBE_VERSION,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "python": {
            "version": platform.python_version(),
            "implementation": platform.python_implementation(),
            "executable": sys.executable,
        },
        "platform": {
            "system": platform.system(),
            "machine": platform.machine(),
            "release": platform.release(),
        },
        "cpu": {
            "os_cpu_count": os.cpu_count(),
            "affinity_count": cpu_affinity,
            "tools": _nproc(),
            "cgroup": _cgroup(),
        },
        "memory": _meminfo(),
        "gpu_devices": sorted(glob.glob("/dev/nvidia*")),
        "packages": _packages(),
        "mcp": _mcp(),
        "spawn_probes": [_spawn_probe(mb) for mb in RLIMIT_PROBES_MB],
        "trust_registry_file": {
            "path": "prototype/trusted_issuers.txt",
            "exists": os.path.exists(os.path.join(repo, "prototype",
                                                  "trusted_issuers.txt")),
        },
        "repo": _git(repo),
        "network": _network_probe() if network else {"probed": False},
    }
    body["probe_hash"] = _digest(body)
    return body


def main(argv=None):
    ap = argparse.ArgumentParser(description="Sonda de ambiente da governança Gen 1")
    ap.add_argument("--repo", default=os.path.dirname(os.path.dirname(
        os.path.abspath(__file__))), help="raiz do repositório zerum")
    ap.add_argument("--out", help="grava o recibo JSON neste caminho")
    ap.add_argument("--network", action="store_true",
                    help="sonda a rede explicitamente (desligado por omissão)")
    args = ap.parse_args(argv)
    try:
        body = build(os.path.abspath(args.repo), network=args.network)
    except Exception as exc:
        print("PROBE INTERNAL ERROR: %s: %s" % (type(exc).__name__, exc),
              file=sys.stderr)
        return 2
    text = json.dumps(body, indent=2, ensure_ascii=False, sort_keys=True)
    if args.out:
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        with open(args.out, "w") as fh:
            fh.write(text + "\n")
        print("WROTE:", args.out)
        print("PROBE_HASH:", body["probe_hash"])
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
