#!/usr/bin/env python3
from hash_policy import CANONICAL, LEGACY, digest, verify

body = {"answer": 1, "question": "sum > 3", "unicode": "é"}
legacy = digest(body, LEGACY)
canonical = digest(body, CANONICAL)
assert len(legacy) == 64
assert len(canonical) == 64
assert legacy != canonical
assert verify(body, legacy, LEGACY)
assert verify(body, canonical, CANONICAL)
try:
    digest(body, "sha1")
except ValueError:
    pass
else:
    raise AssertionError("unknown algorithm was accepted")
print("hash policy v1/v2: PASS")
