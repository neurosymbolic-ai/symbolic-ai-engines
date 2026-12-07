"""Self-contained Justification Truth Maintenance System (JTMS) & AGM Belief Revision.

Grounded in Alchourron, Gardenfors & Makinson (JSL 1985), Darwiche & Pearl (AIJ 1997),
and AGM-Bench (Ariyani, Bouraoui, Booth, & Schockaert, ICLR 2026) — where pure LLMs
generally satisfy single-step Success and Consistency, yet systematically violate
Inclusion (inventing unrequested beliefs) and Preservation (wiping out unrelated facts),
and fail multi-step iterated Darwiche-Pearl revision.
Zero external dependencies (Python 3.10+ stdlib only).
"""

from collections import deque
from typing import Dict, List, Set


class AGMTruthMaintenanceEngine:
    """Implements AGM Contraction + Revision via a CPU Justification Dependency DAG."""

    def __init__(self) -> None:
        self.facts: Dict[str, str] = {}
        self.depends_on: Dict[str, Set[str]] = {}

    def assert_premise(self, fact_id: str, value: str) -> List[str]:
        """AGM Revision: if fact_id changes, cascade-retract all dependent conclusions first."""
        retracted: List[str] = []
        if fact_id in self.facts and self.facts[fact_id] != value:
            retracted = self._cascade_contract(fact_id)
        self.facts[fact_id] = value
        return retracted

    def assert_derived(self, derived_id: str, value: str, support_ids: Set[str]) -> None:
        """Records a derived belief strictly justified by active support_ids."""
        if all(s in self.facts for s in support_ids):
            self.facts[derived_id] = value
            self.depends_on[derived_id] = set(support_ids)

    def _cascade_contract(self, root_id: str) -> List[str]:
        """BFS traversal over dependency DAG to purge all 'Zombie' downstream derivations."""
        purged: List[str] = []
        queue = deque([root_id])
        while queue:
            curr = queue.popleft()
            for node, supports in list(self.depends_on.items()):
                if curr in supports and node in self.facts:
                    del self.facts[node]
                    del self.depends_on[node]
                    purged.append(node)
                    queue.append(node)
        return purged

    def project_clean_context(self) -> str:
        """Synthesizes a Zombie-Free prompt snapshot containing ONLY active verified beliefs."""
        return " | ".join(f"{k}={v}" for k, v in sorted(self.facts.items()))


if __name__ == "__main__":
    jtms = AGMTruthMaintenanceEngine()

    # Turn 2 & Turn 6: Assert premise F1 and derive D1 -> D2, plus independent premise F2
    jtms.assert_premise("F1_Helvetia_Status", "APPROVED")
    jtms.assert_derived("D1_Helvetia_Eligible", "TRUE", {"F1_Helvetia_Status"})
    jtms.assert_derived("D2_PO_442_Friday_Pay", "CLEARED", {"D1_Helvetia_Eligible"})
    jtms.assert_premise("F2_Alpine_PO_443_Pay", "CLEARED")
    turn_6_ctx = jtms.project_clean_context()
    print("[Turn 6 Context ]:", turn_6_ctx)

    # Turn 12: Revise F1 to SANCTIONED -> cascades contraction of D1 & D2 while preserving F2
    purged_nodes = jtms.assert_premise("F1_Helvetia_Status", "SANCTIONED")
    turn_18_ctx = jtms.project_clean_context()
    print("[Turn 12 Purged ]:", purged_nodes)
    print("[Turn 18 Context]:", turn_18_ctx)

    # Verify AGM Success, Consistency, Inclusion, and Preservation invariants
    assert jtms.facts["F1_Helvetia_Status"] == "SANCTIONED", "AGM Success failed"
    assert "D1_Helvetia_Eligible" not in jtms.facts, "Zombie derivation D1 survived contraction"
    assert "D2_PO_442_Friday_Pay" not in jtms.facts, "Zombie derivation D2 survived contraction"
    assert jtms.facts.get("F2_Alpine_PO_443_Pay") == "CLEARED", "AGM Preservation violated on F2"
    assert set(jtms.facts.keys()) == {"F1_Helvetia_Status", "F2_Alpine_PO_443_Pay"}, "AGM Inclusion violated"
    assert "CLEARED" not in jtms.facts.get("D2_PO_442_Friday_Pay", "")
