import re
import asyncio
from collections import Counter
from typing import List, Dict
from sqlmodel import Session
from app.repositories.para_repo import ParagraphRepository
from app.repositories.dictionary_repo import DictionaryRepository
from app.clients import ParagraphClient, DictionaryClient
from fastapi import BackgroundTasks

TOKEN_REGEX = re.compile(r"[a-zA-Z']+")

class ParagraphService:
    def __init__(self, session: Session, paragraph_client: ParagraphClient, dictionary_client: DictionaryClient):
        self.para_repo = ParagraphRepository(session)
        self.dict_repo = DictionaryRepository(session)
        self.paragraph_client = paragraph_client
        self.dictionary_client = dictionary_client

    # fetch paragraph, store it in db. Tokenize and count words, store counts in background
    def fetch_and_store(self, background_tasks: BackgroundTasks) -> Dict:
        # fetch paragraph from external API
        text = self.paragraph_client.fetch_paragraph(count=1, sentences=50).strip()

        # save paragraph in db
        saved = self.para_repo.add(text=text)

        # tokenize and count
        tokens = TOKEN_REGEX.findall(text.lower())
        tokens = [t for t in tokens if len(t) > 1]
        counts = Counter(tokens)

        # store count of words in background
        background_tasks.add_task(self.dict_repo.increment_counts, list(counts.items()))
        print('task added to bg')

        return {"id": saved.id, "text": saved.text}

    # search paragraphs for words with 'and'/'or' logic
    def search(self, words: List[str], op: str) -> list[dict[str, str | int]]:
        op = op.lower().strip()

        # default to 'or' if invalid
        if op not in ("and", "or"):
            op = "or"

        # normalize words
        words = [w.lower() for w in words if w and w.strip()]
        if not words:
            return []

        # perform search and return
        return self.para_repo.search_paras(words, op)

    # read top 10 from dictionary table and fetch meanings
    async def top_words_with_defs(self, topK: int = 10) -> List[Dict]:
        # fetch top K words from db
        top = self.dict_repo.top_words(topK)

        # call external api to get definitions(parallelize)
        tasks = [self.dictionary_client.get_definitions(row.word) for row in top]
        definitions = await asyncio.gather(*tasks)

        # prepare result 
        result = []
        for index in range(len(top)):
            row = top[index]
            result.append({"word": row.word, "count": row.count, "definitions": definitions[index]})

        return result
