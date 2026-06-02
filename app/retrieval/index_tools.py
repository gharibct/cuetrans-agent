from openai import OpenAI
from qdrant_client.models import PointStruct

from app.config import EMBEDDING_MODEL, COLLECTION_NAME
from app.tools.registry import TOOLS
from app.retrieval.qdrant_store import ensure_collection

openai_client = OpenAI()


def tool_to_text(tool: dict) -> str:
    return f"""
Product: {tool["product_code"]}
Tool: {tool["name"]}
Category: {tool["category"]}
Description: {tool["description"]}
Parameters: {", ".join(tool["parameters"])}
Required: {", ".join(tool["required"])}
"""


def get_embedding(text: str) -> list[float]:
    response = openai_client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=text
    )
    return response.data[0].embedding


def index_tools():
    qdrant = ensure_collection()

    points = []

    for idx, tool in enumerate(TOOLS):
        text = tool_to_text(tool)
        vector = get_embedding(text)

        points.append(
            PointStruct(
                id=idx + 1,
                vector=vector,
                payload=tool
            )
        )

    qdrant.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )

    print(f"Indexed {len(points)} tools into Qdrant.")


if __name__ == "__main__":
    index_tools()