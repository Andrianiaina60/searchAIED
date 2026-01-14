# app/vectorstore/chroma.py

import chromadb
from langchain_chroma import Chroma  # ← IMPORTANT : langchain_chroma (pas langchain_community)
from langchain_core.documents import Document
from app.llm.factory import get_embeddings
from app.config import settings


def get_vectorstore():
    client = chromadb.PersistentClient(path=settings.chroma_path)
    embedding_function = get_embeddings()
    
    return Chroma(
        client=client,
        collection_name=settings.collection_name,
        embedding_function=embedding_function,
    )


def index_sample_content(vectorstore):
    """Indexe du contenu éducatif exemple"""
    docs = [
        Document(
            page_content="Les fractions : numérateur / dénominateur. Exemple : 3/4 = trois quarts.",
            metadata={"type": "texte", "sujet": "fractions", "niveau": "basique"}
        ),
        Document(
            page_content="Vidéo Khan Academy sur les fractions : https://www.khanacademy.org/math/arithmetic/fraction-arithmetic",
            metadata={"type": "video", "sujet": "fractions", "duree": "~8 min"}
        ),
        Document(
            page_content="Diagramme : camembert fraction 3/4 (pizza partagée)",
            metadata={"type": "image", "sujet": "fractions", "url": "https://example.com/pizza-fraction.jpg"}
        ),
        # Ajoute plus de docs si besoin
    ]
    vectorstore.add_documents(docs)
    print("Exemples de contenu éducatif indexés dans Chroma.")