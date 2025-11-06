import time
from fastapi import status
from respx import mock
from utils import get_sample_paragraph

# Test: check /dictionary works
def test_dictionary(client):
  with mock() as m:
      m.get("http://metaphorpsum.com/paragraphs/1/50").respond(200, text=get_sample_paragraph())
      r = client.get("/fetch")
      time.sleep(2) # wait for 202 to complete
  r = client.get('/dictionary')
  assert r.status_code == status.HTTP_200_OK
  body = r.json()

  assert body["success"] == True
  assert len(body["dictionary"]) > 0
  assert body["dictionary"][0].get("word") is not None
  assert body["dictionary"][0].get("count") > 0
