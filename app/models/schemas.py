from pydantic import BaseModel
from typing import List

class ParagraphOut(BaseModel):
    id: int
    text: str

class SearchResult(BaseModel):
    ids: List[int]

class DictionaryEntry(BaseModel):
    word: str
    count: int
    definitions: List[str]

class DictionaryResponse(BaseModel):
    top: List[DictionaryEntry]

class SearchBody(BaseModel):
    words: List[str]
    op: str = "or" # default or operator

class SearchParaResponse(BaseModel):
    id: int
    text: str