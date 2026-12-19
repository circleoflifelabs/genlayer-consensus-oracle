# { "Depends": "py-genlayer:test" }
"""ConsensusOracle - original GenLayer Intelligent Contract by Veldo (@veldoprtm).
Anyone opens a natural-language claim with evidence URLs; validators adjudicate
it via the Equivalence Principle as SUPPORTED, REFUTED or INCONCLUSIVE with a
confidence score and rationale. Verdicts are stored on-chain for other
contracts/UIs. Claims are append-only for a public audit trail."""
from genlayer import *
import json

class ConsensusOracle(gl.Contract):
    claims: TreeMap[u256, str]
    verdicts: TreeMap[u256, str]
    next_id: u256

    def __init__(self):
        self.next_id = u256(1)

    @gl.public.write
    def open_claim(self, statement: str, evidence_urls: str) -> u256:
        claim_id = self.next_id
        self.claims[claim_id] = json.dumps({"statement": statement, "evidence": [u.strip() for u in evidence_urls.split(',') if u.strip()], "author": str(gl.message.sender_address)})
        self.next_id = u256(int(claim_id) + 1)
        return claim_id

    @gl.public.write
    def adjudicate(self, claim_id: u256) -> str:
        claim = json.loads(self.claims[claim_id])
        def judge() -> str:
            evidence = ''
            for url in claim['evidence'][:3]:
                try:
                    evidence += gl.nondet.web.get(url).body.decode('utf-8')[:4000]
                except Exception:
                    evidence += '[could not fetch ' + url + ']'
            task = 'You are an impartial adjudicator. Claim: ' + claim['statement'] + ' Evidence: ' + evidence + ' Reply ONLY JSON: {"verdict": "SUPPORTED"|"REFUTED"|"INCONCLUSIVE", "confidence": 0-100, "rationale": "one sentence"}'
            return gl.nondet.exec_prompt(task)
        result = gl.eq_principle.prompt_comparative(judge, principle='Equivalent if same verdict and confidence differs by at most 15 points; rationale wording may differ.')
        self.verdicts[claim_id] = result
        return result

    @gl.public.view
    def get_claim(self, claim_id: u256) -> str:
        return self.claims.get(claim_id, '')

    @gl.public.view
    def get_verdict(self, claim_id: u256) -> str:
        return self.verdicts.get(claim_id, '')
