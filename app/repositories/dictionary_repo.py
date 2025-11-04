from typing import List, Tuple
from sqlmodel import Session, select
from app.models.models import DictionaryWord

class DictionaryRepository:
    def __init__(self, session: Session):
        self.session = session

    def increment_counts(self, word_counts: List[Tuple[str, int]]) -> None:
        """
        Upsert-like behavior in two phases to stay portable:
        - Try to update existing rows
        - Insert missing, then update again if needed
        For MySQL, you can replace with a single ON DUPLICATE KEY UPDATE.
        """
        if not word_counts:
            return

        words = [w for w, _ in word_counts]
        existing = {
            dw.word: dw
            for dw in self.session.exec(
                select(DictionaryWord).where(DictionaryWord.word.in_(words)) # type: ignore
            ).all()
        }

        # Update existing
        for word, inc in word_counts:
            if word in existing:
                existing[word].count += inc

        # Insert new
        for word, inc in word_counts:
            if word not in existing:
                self.session.add(DictionaryWord(word=word, count=inc))

        self.session.commit()

    def top_words(self, k: int = 10) -> List[DictionaryWord]:
        stmt = select(DictionaryWord).order_by(DictionaryWord.count.desc(), DictionaryWord.word.asc()).limit(k) # type: ignore
        return list(self.session.exec(stmt).all())