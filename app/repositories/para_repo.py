import json
from typing import Iterable, List
from sqlmodel import Session, select
from sqlalchemy import func  # sqlmodel exposes SQLAlchemy core under the hood
from app.models.models import Paragraphs
from app.models.schemas import SearchParaResponse

class ParagraphRepository:
    def __init__(self, session: Session):
        self.session = session

    def add(self, text: str) -> Paragraphs:
        p = Paragraphs(text=text)
        self.session.add(p)
        self.session.commit()
        self.session.refresh(p)
        return p
    
    def get(self, pid: int) -> Paragraphs | None:
        return self.session.get(Paragraphs, pid)

    def search_paras(self, words: List[str], op: str = "or") -> list[dict[str, str | int]]:

        # Note: For limited use case we can use LOWER(text) with like '%word%'
        # Advanced: For better perf in MySQL, we can use FULLTEXT index with MATCH...AGAINST.
        conditions = [func.lower(Paragraphs.text).like(f"%{w}%") for w in words]
        print(f"Search conditions: {conditions}")
        if op == "and":
            from sqlalchemy import and_ as AND
            criterion = AND(*conditions)
        else:
            from sqlalchemy import or_ as OR
            criterion = OR(*conditions)

        stmt = select(Paragraphs.id, Paragraphs.text).where(criterion)
        print(stmt)
        rows = self.session.exec(stmt).all()

        data = [{"id": r[0], "text": r[1]} for r in rows]

        return data

    def all_texts(self) -> Iterable[str]:
        stmt = select(Paragraphs.text)
        for (text,) in self.session.exec(stmt):
            yield text
