from fastapi import status
from respx import mock
from utils import get_sample_paragraph

# Test: check /dictionary works
def test_fetch_stores_paragraph(client):
    with mock() as m:
        m.get("http://metaphorpsum.com/paragraphs/1/50").respond(200, text=get_sample_paragraph())
        r = client.get("/fetch")
    assert r.status_code == status.HTTP_202_ACCEPTED
    body = r.json()
    assert body["id"] > 0
