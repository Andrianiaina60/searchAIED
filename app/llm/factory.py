from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from app.config import settings


def get_llm(temperature: float = 0.7, model: str = "gpt-4o-mini"):
    return ChatOpenAI(
        model=model,
        temperature=temperature,
        api_key=settings.openai_api_key,
    )


def get_embeddings():
    return OpenAIEmbeddings(
        api_key=settings.openai_api_key,
        model="text-embedding-3-small",
    )