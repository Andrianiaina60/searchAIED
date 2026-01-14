# app/agents/nodes.py

from typing import List, Dict
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.documents import Document

from app.llm.factory import get_llm
from app.agents.prompts import ANALYSE_PERF_PROMPT, RECOMMANDATION_PROMPT
from app.agents.state import StudentState
from app.vectorstore.chroma import get_vectorstore


# Instances globales (chargées une seule fois au démarrage du module)
llm = get_llm(temperature=0.75)
llm_json = llm | JsonOutputParser()


def analyze_performance(state: StudentState) -> Dict:
    """
    Analyse les performances de l'étudiant et identifie les faiblesses principales.
    Retourne un dictionnaire JSON avec l'analyse.
    """
    chain = ANALYSE_PERF_PROMPT | llm_json
    
    result = chain.invoke({
        "performance": state["performance"],
        "style": state["style_apprentissage"],
        "query": state.get("query", "")
    })
    
    # Sécurité : s'assurer que result est bien un dict
    if not isinstance(result, dict):
        result = {"error": "L'analyse n'a pas retourné un JSON valide", "raw": result}
    
    return {"analysis": result}


def retrieve_content(state: StudentState) -> Dict:
    """
    Récupère les documents pertinents depuis Chroma en fonction des faiblesses et/ou de la query.
    """
    vectorstore = get_vectorstore()
    
    faiblesses = state["performance"].get("faiblesses", [])
    query = state.get("query") or " ".join(faiblesses) or "apprentissage général"
    
    if not query.strip():
        query = "mathématiques basiques"  # fallback pour éviter recherche vide
    
    # Recherche de similarité
    docs: List[Document] = vectorstore.similarity_search(query, k=6)
    
    # Conversion en dicts serialisables (pour LangGraph / JSON)
    retrieved = [doc.dict() for doc in docs]
    
    return {"retrieved_docs": retrieved}


def generate_recommendation(state: StudentState) -> Dict:
    """
    Génère la recommandation personnalisée (texte + blague + suggestion vidéo/image/texte)
    """
    chain = RECOMMANDATION_PROMPT | llm
    
    response = chain.invoke({
        "docs": state.get("retrieved_docs", []),
        "faiblesses": state["performance"].get("faiblesses", []),
        "style": state["style_apprentissage"],
        "query": state.get("query", "")
    })
    
    return {
        "recommendation": {
            "content": response.content,
            "style_used": state["style_apprentissage"],
            "timestamp": "auto-généré"  # tu pourras ajouter datetime ici plus tard
        }
    }