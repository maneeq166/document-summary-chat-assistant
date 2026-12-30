import re

def clean_text(text: str):
    text = text.strip()
    text = re.sub(r"[ ]{2,}", " ", text)

    text = re.sub(r"\n{2,}", "\n", text)
    lines = text.split("\n")


    text = " ".join(
        line.strip()
        for line in lines
        if line.strip()
    )

    text = re.sub(r"\s+([.,!?;:])", r"\1", text)

    text = re.sub(r"([.,!?])([A-Za-z])", r"\1 \2", text)



    return text
