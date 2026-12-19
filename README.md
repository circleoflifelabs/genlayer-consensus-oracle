# GenLayer Consensus Oracle

An original GenLayer Intelligent Contract by **Veldo** ([@veldoprtm](https://x.com/veldoprtm)), GenLayer Portal participant `veldopratama`.

## Why
Many on-chain disputes are not arithmetic. They ask: *does this evidence support this claim?* Traditional smart contracts cannot read the web or judge natural language. GenLayer Intelligent Contracts can, with validators reaching consensus on the meaning of a non-deterministic result through the Equivalence Principle.

## What it does
1. `open_claim(statement, evidence_urls)` stores a claim and up to a comma-separated list of evidence URLs, append-only.
2. `adjudicate(claim_id)` fetches the first 3 evidence pages, asks an LLM to judge the claim, and constrains the answer to JSON: `SUPPORTED | REFUTED | INCONCLUSIVE`, confidence `0-100`, and a one-sentence rationale.
3. Validators agree via `prompt_comparative`: equivalent answers share the verdict and confidence within 15 points; rationale wording may differ.
4. `get_claim` / `get_verdict` expose results for other contracts and UIs.

## Design choices
- Small verdict enum + numeric confidence makes validator agreement realistic.
- Evidence is capped (3 URLs, 4000 chars each) to bound cost and prompt size.
- Append-only claims preserve a public audit trail; disputes open a new claim referencing the old one.
- No funds are held, no external API key is required, and no mainnet value is at risk in this testnet prototype.

## Use cases
Prediction-market resolution, grant milestone verification, content-moderation appeals, insurance claim triage, and DAO proposal fact-checking.

## Files
- `consensus_oracle.py` — the Intelligent Contract.

## Roadmap
- Stake-weighted dispute rounds, evidence hashing, verdict expiry, and a small web UI for opening and browsing claims.

Built for the GenLayer Builders program. Feedback welcome via X @veldoprtm.
