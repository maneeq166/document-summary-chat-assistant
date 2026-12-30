import sqlite3
import json

DB_PATH = "database/document.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn



def save_document(
    document_id,
    filename,
    summary
):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO documents(
            document_id,
            filename,
            summary_short,
            summary_medium,
            summary_long,
            key_points
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            document_id,
            filename,
            summary["short_summary"],
            summary["medium_summary"],
            summary["long_summary"],
            json.dumps(summary["key_points"])
        )
    )

    conn.commit()
    conn.close()


def get_document(document_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM documents
        WHERE document_id = ?
        """,
        (document_id,)
    )

    document = cursor.fetchone()

    conn.close()

    return document



def save_chat(
    session_id,
    document_id,
    role,
    message
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO chat_history(
            session_id,
            document_id,
            role,
            message
        )
        VALUES (?, ?, ?, ?)
        """,
        (
            session_id,
            document_id,
            role,
            message
        )
    )

    conn.commit()
    conn.close()


def get_chat_history(
    session_id,
    document_id
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT role, message
        FROM chat_history
        WHERE session_id = ?
        AND document_id = ?
        ORDER BY id
        """,
        (
            session_id,
            document_id
        )
    )

    rows = cursor.fetchall()

    conn.close()

    history = []

    for role, message in rows:
        history.append({
            "role": role,
            "message": message
        })

    return history


def clear_chat(
    session_id,
    document_id
):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM chat_history
        WHERE session_id = ?
        AND document_id = ?
        """,
        (
            session_id,
            document_id
        )
    )

    conn.commit()
    conn.close()


def get_summary(document_id):

    document = get_document(document_id)

    if document is None:
        return None

    return {
        "short_summary": document["summary_short"],
        "medium_summary": document["summary_medium"],
        "long_summary": document["summary_long"],
        "key_points": json.loads(document["key_points"])
    }
