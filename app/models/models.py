from sqlmodel import Field, SQLModel
from typing import Optional
from .mixins import TimestampMixin
from sqlalchemy import Column, Text

# columns: id(int, primary key), created_at(datetime), updated_at(datetime), text(TEXT)
class Paragraphs(TimestampMixin, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    text: str = Field(sa_column=Column(Text))

class DictionaryWord(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    word: str = Field(index=True)
    count: int = Field(default=0, index=True)
