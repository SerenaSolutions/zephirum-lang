#!/usr/bin/env python3
"""Versioned integrity hashing for ZEPHIRUM receipts and certificates."""
import hashlib
import json

LEGACY = "sha256-v1"
CANONICAL = "sha3-256-v2"


def canonical_bytes(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":")).encode("utf-8")


def digest(value, version=CANONICAL):
    payload = canonical_bytes(value)
    if version == LEGACY:
        return hashlib.sha256(payload).hexdigest()
    if version == CANONICAL:
        return hashlib.sha3_256(payload).hexdigest()
    raise ValueError("unsupported hash version: %s" % version)


def verify(value, expected, version):
    return digest(value, version) == expected
