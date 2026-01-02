from dataclasses import dataclass, field
from typing import List

@dataclass
class AgentState:
    question: str
    intent: str = ""
    retrieved_docs: List[str] = field(default_factory=list)
    answer: str = ""
    reflection: str = ""