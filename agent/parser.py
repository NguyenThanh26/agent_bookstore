from pydantic import BaseModel, Field
from typing import Optional
from langchain_openai import ChatOpenAI
# from langchain.output_parsers import PydanticOutputParser
from langchain_core.output_parsers import PydanticOutputParser

from langchain_openai import ChatOpenAI

_llm = None


def get_llm():
    global _llm
    if _llm is None:
        _llm = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0
        )
    return _llm

# llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

class AddToCartEntity(BaseModel):
    book_name: str = Field(..., description="Tên sách người dùng muốn mua")
    quantity: Optional[int] = Field(None, description="Số lượng sách, nếu có")

parser = PydanticOutputParser(pydantic_object=AddToCartEntity)

PROMPT = """
Bạn là bộ trích xuất thông tin.
Chỉ trích thông tin, KHÔNG giải thích.

Câu người dùng: {text}

{format_instructions}
"""

def parse_add_to_cart(text: str) -> AddToCartEntity:
    prompt = PROMPT.format(
        text=text,
        format_instructions=parser.get_format_instructions()
    )
    result = get_llm().invoke(prompt)
    return parser.parse(result.content)
