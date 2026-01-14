from typing import TypedDict, Annotated, List
from langchain_core.messages import BaseMessage
import operator


class StudentState(TypedDict):
    student_id: str
    messages: Annotated[List[BaseMessage], operator.add]
    performance: dict               # {"taux_reussite": 65, "faiblesses": ["fractions", "pourcentages"]}
    style_apprentissage: str        # "visuel", "auditif", "lecture", etc.
    query: str                      # question ou sujet demandé
    retrieved_docs: List[dict]
    recommendation: dict            # résultat final