import os
import httpx
from typing import List

from dotenv import load_dotenv

load_dotenv()

class ParagraphClient:
    def __init__(self, base_url: str = os.getenv('PARAGRAPH_API', ''), timeout=10.0):
        self.base_url = base_url
        self.timeout = timeout

    def fetch_paragraph(self, count: int = 1, sentences: int = 50) -> str:
        url = f"{self.base_url}/{count}/{sentences}"
        print(f"Fetching paragraph from {url}")
        with httpx.Client(timeout=self.timeout, follow_redirects=True) as client:
            r = client.get(url)
            r.raise_for_status()
            return r.text

class DictionaryClient:
    def __init__(self, base_url: str = os.getenv('DICTIONARY_API', '')):
        self.base_url = base_url

    async def get_definitions(self, word: str) -> List[str]:
        url = f"{self.base_url}/{word}"
        print(f"Fetching definitions for word: {word} from {url}")
        async with httpx.AsyncClient(timeout=10.0, follow_redirects=True) as client:
            r = await client.get(url)
            if r.status_code != 200:
                return []
            data = r.json()
            defs = []
            for entry in data:
                for meaning in entry.get("meanings", []):
                    for d in meaning.get("definitions", []):
                        if "definition" in d:
                            defs.append(d["definition"])
            # unique and truncate
            seen = set()
            out = []
            for d in defs:
                if d not in seen:
                    seen.add(d)
                    out.append(d)
            return out[:3]
