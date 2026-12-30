from langchain_text_splitters import RecursiveCharacterTextSplitter

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=150,
    separators=[
        "\n\n",
        "\n",
        ". ",
        " ",
        ""
    ]
)


def chunking(pages):

    chunks = []

    for page in pages:

        page_chunks = text_splitter.split_text(
            page["text"]
        )

        for i, chunk in enumerate(page_chunks):

            chunks.append({
                "page": page["page"],
                "chunk_id": i + 1,
                "text": chunk
            })

    return chunks
