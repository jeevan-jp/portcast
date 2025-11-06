import time
from fastapi import status
from respx import mock
from utils import get_sample_paragraph

# Test: check /search works
def test_search(client):
  with mock() as m:
      m.get("http://metaphorpsum.com/paragraphs/1/50").respond(200, text=get_sample_paragraph())
      r = client.get("/fetch")
      time.sleep(2) # wait for 202 to complete
  r = client.post('/search', json={"words": ["concave", "hardly"], "op": "and"})
  assert r.status_code == status.HTTP_200_OK
  body = r.json()

  assert body["success"] == True
  assert len(body["data"]) > 0
  assert body["data"][0].get("text") is not None
