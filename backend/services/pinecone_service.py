import os
import uuid
from dotenv import load_dotenv
from pinecone import Pinecone

load_dotenv()


PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
PINECONE_INDEX_NAME = os.getenv(
    "PINECONE_INDEX_NAME",
    "ai-agent-builder"
)

PINECONE_NAMESPACE = os.getenv(
    "PINECONE_NAMESPACE",
    "knowledge-base"
)


if not PINECONE_API_KEY:
    raise RuntimeError(
        "PINECONE_API_KEY is missing in .env"
    )


pc = Pinecone(
    api_key=PINECONE_API_KEY
)


def get_index():
    return pc.Index(PINECONE_INDEX_NAME)


# =========================================================
# STORE TEXT
# =========================================================

def store_text(
    text: str,
    metadata: dict | None = None,
    record_id: str | None = None,
    namespace: str | None = None
):

    if not text or not text.strip():
        raise ValueError("Text cannot be empty")

    index = get_index()

    record_id = record_id or str(uuid.uuid4())

    record = {
        "_id": record_id,
        "text": text
    }

    if metadata:
        record.update(metadata)

    index.upsert_records(
        namespace=namespace or PINECONE_NAMESPACE,
        records=[record]
    )

    return {
        "success": True,
        "id": record_id
    }


# =========================================================
# STORE MULTIPLE DOCUMENTS
# =========================================================

def store_documents(
    documents: list[dict],
    namespace: str | None = None
):

    if not documents:
        raise ValueError("No documents provided")

    index = get_index()

    records = []

    for document in documents:

        text = document.get("text", "").strip()

        if not text:
            continue

        record = {
            "_id": document.get(
                "id",
                str(uuid.uuid4())
            ),
            "text": text
        }

        metadata = document.get("metadata", {})

        if metadata:
            record.update(metadata)

        records.append(record)

    if not records:
        raise ValueError(
            "No valid documents found"
        )

    index.upsert_records(
        namespace=namespace or PINECONE_NAMESPACE,
        records=records
    )

    return {
        "success": True,
        "count": len(records)
    }


# =========================================================
# SEARCH
# =========================================================

def search_text(
    query: str,
    top_k: int = 5,
    namespace: str | None = None
):

    if not query or not query.strip():
        return []

    index = get_index()

    results = index.search(
        namespace=namespace or PINECONE_NAMESPACE,
        query={
            "inputs": {
                "text": query
            },
            "top_k": top_k
        }
    )

    matches = []

    for result in results.get("result", {}).get("hits", []):

        fields = result.get("fields", {})

        matches.append({
            "id": result.get("_id"),
            "score": result.get("_score"),
            "text": fields.get("text", ""),
            "metadata": fields
        })

    return matches


# =========================================================
# STATS
# =========================================================

def get_stats():

    index = get_index()

    return index.describe_index_stats()