"""
RAG-based long-term memory for virtual companion conversations.
Uses FAISS for local vector storage and DashScope embeddings.
"""
import os
from pathlib import Path
from typing import Optional

from langchain_community.embeddings import DashScopeEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document
from django.conf import settings

FAISS_INDEX_DIR = Path(settings.BASE_DIR) / 'data' / 'faiss'


def _get_index_path(conversation_id: int) -> Path:
    """Return the path for a conversation's FAISS index."""
    return FAISS_INDEX_DIR / str(conversation_id)


def _get_embeddings():
    return DashScopeEmbeddings(
        model='text-embedding-v2',
        dashscope_api_key=settings.DASHSCOPE_API_KEY,
    )


def save_messages_to_memory(conversation_id: int, messages: list[dict]) -> None:
    """
    Vectorize and save messages to FAISS long-term memory.

    Args:
        conversation_id: The conversation's DB ID
        messages: List of {'role': str, 'content': str} dicts
    """
    if not messages:
        return

    embeddings = _get_embeddings()
    index_path = _get_index_path(conversation_id)

    documents = [
        Document(
            page_content=f"[{msg['role']}]: {msg['content']}",
            metadata={'role': msg['role'], 'conversation_id': conversation_id},
        )
        for msg in messages
    ]

    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    split_docs = splitter.split_documents(documents)

    if index_path.exists():
        vectorstore = FAISS.load_local(
            str(index_path),
            embeddings,
            allow_dangerous_deserialization=True,
        )
        vectorstore.add_documents(split_docs)
    else:
        index_path.mkdir(parents=True, exist_ok=True)
        vectorstore = FAISS.from_documents(split_docs, embeddings)

    vectorstore.save_local(str(index_path))


def retrieve_relevant_memories(conversation_id: int, query: str, k: int = 5) -> list[str]:
    """
    Retrieve top-k relevant past messages for a query.

    Args:
        conversation_id: The conversation's DB ID
        query: Current user input to find relevant context for
        k: Number of results to return

    Returns:
        List of relevant message strings
    """
    index_path = _get_index_path(conversation_id)
    if not index_path.exists():
        return []

    embeddings = _get_embeddings()
    vectorstore = FAISS.load_local(
        str(index_path),
        embeddings,
        allow_dangerous_deserialization=True,
    )
    docs = vectorstore.similarity_search(query, k=k)
    return [doc.page_content for doc in docs]


def build_rag_context(conversation_id: int, query: str) -> Optional[str]:
    """
    Build a context string from long-term memory to inject into the prompt.

    Returns None if no relevant memories found.
    """
    memories = retrieve_relevant_memories(conversation_id, query)
    if not memories:
        return None
    return (
        "【长期记忆 - 相关历史对话片段】\n"
        + "\n".join(f"- {m}" for m in memories)
        + "\n【以上为参考记忆，请结合当前对话作出回应】\n"
    )
