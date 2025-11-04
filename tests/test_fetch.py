from fastapi import status
from respx import mock

def test_fetch_stores_paragraph(client):
    with mock() as m:
        print(m)
        m.get("https://metaphorpsum.com/paragraphs/1/50").respond(200, text="Hello world. Hello again!")
        r = client.get("/fetch")
    assert r.status_code == status.HTTP_200_OK
    body = r.json()
    assert body["id"] > 0
    assert "Hello world" in body["text"]
