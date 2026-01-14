from pydantic import BaseModel
from typing import Dict, List, Optional


class StudentInput(BaseModel):
    student_id: str
    performance: Dict
    style_apprentissage: str = "visuel"
    query: Optional[str] = None


class StudentOutput(BaseModel):
    analysis: dict
    retrieved_docs: List[dict]
    recommendation: dict