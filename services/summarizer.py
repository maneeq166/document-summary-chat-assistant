from typing import List
import asyncio

from pydantic import BaseModel, Field

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

from services.llm import llm


class SummaryResponse(BaseModel):
    summary: str = Field(
        description="Summary of the document."
    )


class KeyPointsResponse(BaseModel):
    key_points: List[str] = Field(
        description="Important key points from the document."
    )


summary_prompt = ChatPromptTemplate.from_template(
"""
You are an expert document summarizer.

Generate a {summary_type} summary.

Length:
- SHORT: ~150 words
- MEDIUM: ~300 words
- LONG: ~500 words

Keep the exact length as stated above.

Preserve important facts, names, dates, numbers and conclusions.

Return your response ONLY in the format below.

{format_instructions}

Document:
{document}
"""
)


keypoint_prompt = ChatPromptTemplate.from_template(
"""
You are an expert document analyst.

Extract 8-15 concise key points.

Preserve important names, dates and numbers.

Do not invent information.

Return your response ONLY in the format below.

{format_instructions}

Document:
{document}
"""
)


summary_parser = PydanticOutputParser(
    pydantic_object=SummaryResponse
)

keypoint_parser = PydanticOutputParser(
    pydantic_object=KeyPointsResponse
)


summary_chain = summary_prompt | llm | summary_parser
keypoint_chain = keypoint_prompt | llm | keypoint_parser


async def generate_summary(document, summary_type):
    response = await summary_chain.ainvoke({
        "document": document,
        "summary_type": summary_type,
        "format_instructions": summary_parser.get_format_instructions(),
    })
    return response.summary


async def generate_key_points(document):
    response = await keypoint_chain.ainvoke({
        "document": document,
        "format_instructions": keypoint_parser.get_format_instructions(),
    })
    return response.key_points


async def summarize_document(chunks):
    document = "\n\n".join(
        chunk["text"]
        for chunk in chunks
    )

    short, medium, long_, key_points = await asyncio.gather(
        generate_summary(document, "SHORT"),
        generate_summary(document, "MEDIUM"),
        generate_summary(document, "LONG"),
        generate_key_points(document),
    )

    return {
        "short_summary": short,
        "medium_summary": medium,
        "long_summary": long_,
        "key_points": key_points
    }