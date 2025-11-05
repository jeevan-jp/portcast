from fastapi import FastAPI, Depends, BackgroundTasks, status
from contextlib import asynccontextmanager
from sqlmodel import Session
from app.models.schemas import ParagraphOut, SearchBody
from app.services.paragraph_service import ParagraphService
from app.clients import ParagraphClient, DictionaryClient

from .db import create_db_and_tables, get_session

def get_service(session: Session = Depends(get_session)) -> ParagraphService:
    return ParagraphService(session, ParagraphClient(), DictionaryClient())

# use lifespan instead of onevent to handle startup/shutdown
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup code
    create_db_and_tables()
    yield
    # Shutdown code (if any)

# pass lifespan to FastAPI app
app = FastAPI(lifespan=lifespan)

@app.get("/portcast/ping")
def portcasthealth():
    return { "success": True, "message": "Pong!" }

# When this endpoint is hit, it should fetch 1 paragraph from
# http://metaphorpsum.com/ with 50 sentences and store it in a
# persistent storage layer and return it.
@app.get("/fetch", response_model=ParagraphOut, status_code=status.HTTP_202_ACCEPTED)
def fetch_paragraph(background_tasks: BackgroundTasks, svc: ParagraphService = Depends(get_service)):
    return svc.fetch_and_store(background_tasks)

# search through stored paragraphs
# ◦ allow providing multiple words and one of the two operators: 'or' or 'and'
# ▪ “one”, “two”, “three”, with the “or” operator should return any
# paragraphs that have at least one the words “one”, “two” or “three”
@app.post("/search")
def search_keywords(body: SearchBody, svc: ParagraphService = Depends(get_service)):
    print(f"Searching for words: {body.words} with op: {body.op}")
    results = svc.search(body.words, body.op)
    return { "success": True, "data": results }

# Should return the definition of the top 10 words (frequency)
# found in all the paragraphs currently stored in the system.
# ◦ Word definition should be retrieved from https://dictionaryapi.dev/
@app.get("/dictionary")
async def dictionary(session: Session = Depends(get_session)):
    print("Fetching top 10 words with definitions")
    svc = ParagraphService(session, ParagraphClient(), DictionaryClient())
    try:
        top_words = await svc.top_words_with_defs(topK=10)
        return { "success": True, "dictionary": top_words }
    except Exception as err:
        print(f"Error in /dictionary: {err}")
