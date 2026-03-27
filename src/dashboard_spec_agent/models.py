from dataclasses import asdict, dataclass
from typing import List


@dataclass
class DashboardSpec:
    title: str
    objective: str
    audience: str
    kpis: List[str]
    filters: List[str]
    visualizations: List[str]
    notes: List[str]

    def to_dict(self) -> dict:
        return asdict(self)
