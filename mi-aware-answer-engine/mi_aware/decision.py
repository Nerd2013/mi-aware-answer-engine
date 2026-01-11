from enum import Enum
from dataclasses import dataclass
from typing import Optional


class DecisionStatus(Enum):
    TRUST = "TRUST"
    QUALIFY = "QUALIFY"
    REJECT = "REJECT"


@dataclass
class Decision:
    status: DecisionStatus
    answer_text: Optional[str]
    reason: str