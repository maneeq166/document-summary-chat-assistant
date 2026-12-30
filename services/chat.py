from langchain_core.prompts import ChatPromptTemplate

from services.vector_store import load_vector_store
from services.llm import llm

from database.database import (
    get_chat_history,
    save_chat,
    get_document
)


chat_prompt = ChatPromptTemplate.from_template(
"""
You are an intelligent document assistant.

Conversation History:
{history}

Context:
{context}

Question:
{question}

Answer ONLY from the provided document context.

If the answer is not present in the document, reply:

"I couldn't find this information in the uploaded document."
"""
)


SUMMARY_KEYWORDS = [
    "summary",
    "summarize",
    "summarise",
    "short summary",
    "medium summary",
    "long summary",
    "key points",
    "overview"
]


def wants_summary(question: str):

    question = question.lower()

    return any(
        keyword in question
        for keyword in SUMMARY_KEYWORDS
    )


def build_summary_context(question, document):

    question = question.lower()

    if "short" in question:
        return document[2]

    if "medium" in question:
        return document[3]

    if "long" in question:
        return document[4]

    if "key" in question:
        return document[5]

    return document[3]


def chat_with_document(
    document_id,
    session_id,
    question
):


    if wants_summary(question):

        document = get_document(document_id)

        context = build_summary_context(
            question,
            document
        )

    else:

        vector_store = load_vector_store(document_id)

        retriever = vector_store.as_retriever(
            search_kwargs={"k": 4}
        )

        docs = retriever.invoke(question)

        context = "\n\n".join(
            doc.page_content
            for doc in docs
        )


    history = get_chat_history(
        session_id,
        document_id
    )

    history_text = ""

    for message in history:

        history_text += (
            f"{message['role']}: "
            f"{message['message']}\n"
        )


    chain = chat_prompt | llm

    response = chain.invoke({

        "history": history_text,

        "context": context,

        "question": question

    })


    save_chat(
        session_id=session_id,
        document_id=document_id,
        role="user",
        message=question
    )

    save_chat(
        session_id=session_id,
        document_id=document_id,
        role="assistant",
        message=response.content
    )

    return {
        "answer": response.content
    }
