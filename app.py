import uuid
import requests
import streamlit as st

BACKEND_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="AI Document Assistant",
    page_icon="📄",
    layout="wide"
)


if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "document_id" not in st.session_state:
    st.session_state.document_id = None

if "messages" not in st.session_state:
    st.session_state.messages = []

if "summary" not in st.session_state:
    st.session_state.summary = None


st.title("📄 AI Document Assistant")
st.caption("Upload a document and chat with it.")

st.divider()


uploaded_file = st.file_uploader(
    "Upload PDF / DOCX / Image",
    type=["pdf", "docx", "png", "jpg", "jpeg"]
)

if uploaded_file:

    if st.button("Upload Document"):

        with st.spinner("Uploading document..."):

            files = {
                "file": (
                    uploaded_file.name,
                    uploaded_file.getvalue(),
                    uploaded_file.type
                )
            }

            response = requests.post(
                f"{BACKEND_URL}/upload",
                files=files
            )

        if response.status_code == 200:

            data = response.json()

            st.session_state.document_id = data["document_id"]
            st.session_state.summary = data["summary"]
            st.session_state.messages = []

            st.success("Document uploaded successfully!")

        else:

            st.error("Upload failed.")


if st.session_state.summary:

    summary = st.session_state.summary

    st.header("📑 Document Summary")

    with st.expander("Short Summary", expanded=True):
        st.write(summary["short_summary"])

    with st.expander("Medium Summary"):
        st.write(summary["medium_summary"])

    with st.expander("Long Summary"):
        st.write(summary["long_summary"])

    with st.expander("Key Points"):

        for point in summary["key_points"]:
            st.markdown(f"- {point}")

    st.divider()


if st.session_state.document_id:

    st.header("💬 Chat")

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input("Ask something about the document...")

    if question:

        st.session_state.messages.append(
            {
                "role": "user",
                "content": question
            }
        )

        with st.chat_message("user"):
            st.markdown(question)

        with st.spinner("Thinking..."):

            payload = {

                "document_id": st.session_state.document_id,

                "session_id": st.session_state.session_id,

                "question": question

            }

            response = requests.post(
                f"{BACKEND_URL}/chat",
                json=payload
            )

        if response.status_code == 200:

            answer = response.json()["answer"]

        else:

            answer = "Something went wrong."

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

        with st.chat_message("assistant"):
            st.markdown(answer)
