# evals/

Regression evals that catch an agent making the codebase worse.

| Eval | What it protects |
|---|---|
| `run_evals.py` | runs the docker core tests + causal reach + refusal codes |
| `refusal_codes.txt` | the canonical list of refusal codes; a new code must be added here with a test |

Run: `python evals/run_evals.py`
