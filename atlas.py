from dataclasses import dataclass
from math import isfinite

@dataclass(frozen=True)
class Project:
    name: str
    delay_days: float
    blockers: int
    coverage: float
    utilization: float

    def __post_init__(self):
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Project name required")
        for value in (self.delay_days, self.coverage, self.utilization):
            if type(value) not in (int, float) or not isfinite(value):
                raise ValueError("Measurements must be finite numbers")
        if self.delay_days < 0 or type(self.blockers) is not int or self.blockers < 0:
            raise ValueError("Delay and blockers must be nonnegative")
        if not (0 <= self.coverage <= 100 and 0 <= self.utilization <= 100):
            raise ValueError("Percentages must be between 0 and 100")

def assess(project: Project) -> dict:
    factors = {
        "schedule": project.delay_days * 2,
        "blockers": project.blockers * 8,
        "coverage": (100 - project.coverage) * 0.5,
        "capacity": max(0, project.utilization - 80) * 0.8,
    }
    score = min(100, sum(factors.values()))
    level = "critical" if score >= 65 else "high" if score >= 40 else "moderate" if score >= 20 else "low"
    actions = {
        "schedule": "Review milestone recovery options.",
        "blockers": "Assign blocker owners and resolution dates.",
        "coverage": "Review test coverage gaps and critical scenarios.",
        "capacity": "Review workload and resource allocation.",
    }
    return {"project": project.name, "score": score, "level": level,
            "factors": factors, "recommendations": [actions[k] for k in factors if factors[k] > 0]}

def rank_portfolio(projects: list[Project]) -> list[dict]:
    return sorted((assess(p) for p in projects), key=lambda r: r["score"], reverse=True)
