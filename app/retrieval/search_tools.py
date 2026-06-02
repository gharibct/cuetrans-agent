from openai import OpenAI
from qdrant_client.models import Filter, FieldCondition, MatchValue

from app.config import (
    EMBEDDING_MODEL,
    COLLECTION_NAME,
    PRODUCT_CODE
)

from app.retrieval.qdrant_store import ensure_collection

openai_client = OpenAI()


def get_embedding(text: str):
    response = openai_client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=text
    )

    return response.data[0].embedding


def search_tools(question: str, limit: int = 5):
    qdrant = ensure_collection()

    vector = get_embedding(question)

    results = qdrant.query_points(
        collection_name=COLLECTION_NAME,
        query=vector,
        limit=limit,

        query_filter=Filter(
            must=[
                FieldCondition(
                    key="product_code",
                    match=MatchValue(value=PRODUCT_CODE)
                )
            ]
        )
    )

    tools = []

    for result in results.points:
        tools.append({
            "score": round(result.score, 3),
            "tool_name": result.payload["name"],
            "description": result.payload["description"],
            "parameters": result.payload["parameters"]
        })

    return tools


if __name__ == "__main__":

    question = "How many journey plans for driver Ravi last month?"

    results = search_tools(question)

    print("\nTop matching tools:\n")

    for tool in results:
        print(tool)