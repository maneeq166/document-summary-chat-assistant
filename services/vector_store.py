from pathlib import Path
import os

from dotenv import load_dotenv

from langchain_huggingface import HuggingFaceEndpointEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")

embeddings = HuggingFaceEndpointEmbeddings(
    repo_id="sentence-transformers/all-MiniLM-L6-v2",
    huggingfacehub_api_token=HF_TOKEN
)


VECTOR_STORE_PATH = Path("storage/vectorstores")


def create_vector_store(chunks, document_id):

    documents = []

    for chunk in chunks:

        documents.append(
            Document(
                page_content=chunk["text"],
                metadata={
                    "document_id": document_id,
                    "page": chunk["page"],
                    "chunk_id": chunk["chunk_id"]
                }
            )
        )

    vector_store = FAISS.from_documents(
        documents,
        embeddings
    )

    save_path = VECTOR_STORE_PATH / document_id

    vector_store.save_local(
        str(save_path)
    )

    return vector_store


def load_vector_store(document_id):

    save_path = VECTOR_STORE_PATH / document_id

    if not save_path.exists():
        raise FileNotFoundError(
            f"No vector store found for document_id: {document_id}"
        )

    vector_store = FAISS.load_local(
        folder_path=str(save_path),
        embeddings=embeddings,
        allow_dangerous_deserialization=True
    )

    return vector_store
