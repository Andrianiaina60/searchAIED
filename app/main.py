# app/main.py
from fastapi import FastAPI

from app.api.v1.endpoints import student_agent  # ← import du router

app = FastAPI(
    title="SearchAIED - Agent Éducatif Personnalisé",
    description="Agent IA pour évaluation et recommandations d'apprentissage",
    version="0.1.0",
)

# Inclure les routes
app.include_router(student_agent.router, prefix="/api/v1")

@app.get("/health")
def health_check():
    return {"status": "healthy", "message": "Agent éducatif opérationnel 🚀"}