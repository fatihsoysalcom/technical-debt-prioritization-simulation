import dataclasses
from typing import List

@dataclasses.dataclass
class TechnicalDebtItem:
    name: str
    business_impact: int  # 1-10 (How much it affects revenue/users)
    development_cost: int # 1-10 (Effort required to fix)
    risk_level: int       # 1-10 (Probability of outage/failure)

    @property
    def priority_score(self) -> float:
        """
        Calculates ROI of paying off technical debt based on business value,
        risk mitigation, and implementation cost.
        """
        # Higher impact and risk, combined with lower cost, increases the priority score.
        return (self.business_impact * 1.5 + self.risk_level * 2.0) / max(self.development_cost, 1)

def evaluate_tech_debt_backlog(items: List[TechnicalDebtItem]) -> List[TechnicalDebtItem]:
    """
    Sorts technical debt items using a strategic framework rather than
    pure subjective code aesthetics, aligning with Engineering Manager expectations.
    """
    return sorted(items, key=lambda x: x.priority_score, reverse=True)

if __name__ == "__main__":
    # Simulating a backlog of technical debt identified by the engineering team
    backlog = [
        TechnicalDebtItem(
            name="Legacy monolith reporting module (Slow queries)",
            business_impact=8,  # Directly affects enterprise clients
            development_cost=6,
            risk_level=7        # Risk of DB connection pool exhaustion
        ),
        TechnicalDebtItem(
            name="Outdated internal CSS framework",
            business_impact=2,  # Only affects internal admin tools slightly
            development_cost=3,
            risk_level=1
        ),
        TechnicalDebtItem(
            name="Untested payment gateway webhook retry logic",
            business_impact=10, # Revenue-critical
            development_cost=4,
            risk_level=9        # High risk of silent transaction failures
        ),
    ]

    prioritized_backlog = evaluate_tech_debt_backlog(backlog)

    print("--- Engineering Manager Technical Debt Prioritization ---\n")
    for idx, item in enumerate(prioritized_backlog, 1):
        print(f"{idx}. {item.name}")
        print(f"   - Business Impact: {item.business_impact}/10")
        print(f"   - Development Cost: {item.development_cost}/10")
        print(f"   - Risk Level: {item.risk_level}/10")
        print(f"   - Calculated Priority Score: {item.priority_score:.2f}\n")
