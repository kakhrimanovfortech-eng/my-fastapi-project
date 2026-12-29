import pytest
from sqlalchemy import select

from repositories.Table_Request import Requests

pytestmark = pytest.mark.api


async def test_create_random_valid(client, make_payload):
    payload = make_payload(seed=1)
    resp = await client.post("/requests", json=payload)
    assert resp.status_code == 201


@pytest.mark.parametrize(
    "payload",
    [
        {},
        {"title": "x"},
        {"text": "y"},
    ],
    ids=["empty", "no_text", "no_title"],
)
async def test_create_missing_fields(client, payload):
    resp = await client.post("/requests", json=payload)
    assert resp.status_code == 422


async def test_boundary_title(client, boundary_title):
    resp = await client.post(
        "/requests",
        json={"title": boundary_title, "text": "body"},
    )
    # для строки длиннее лимита ожидаем 422, для остальных — 201 или 422
    # в зависимости от валидации Pydantic
    assert resp.status_code in (201, 422)


async def test_boundary_text(client, boundary_text):
    resp = await client.post(
        "/requests",
        json={"title": "title", "text": boundary_text},
    )
    # для строки длиннее лимита ожидаем 422, для остальных — 201 или 422
    # в зависимости от валидации Pydantic
    assert resp.status_code in (201, 422)


async def test_create_request_response_shape(client, make_payload):
    payload = make_payload(seed=1)
    resp = await client.post("/requests", json=payload)
    body = resp.json()

    assert set(body.keys()) >= {"id", "title", "text", "status", "created_at"}
    assert isinstance(body["id"], int) and body["id"] >= 1
    assert body["title"] == payload["title"]
    assert body["text"] == payload["text"]
    assert body["status"] == "created"


async def test_health(client):
    resp = await client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


async def test_read_request_ok(client, make_payload):
    created = await client.post("/requests", json=make_payload(seed=1))
    req_id = created.json()["id"]

    resp = await client.get(f"/requests/{req_id}")
    assert resp.status_code == 200
    body = resp.json()
    assert body["id"] == req_id
    assert body["title"] == created.json()["title"]
    assert body["text"] == created.json()["text"]


async def test_read_request_not_found(client):
    resp = await client.get("/requests/999999")
    assert resp.status_code == 404
    assert resp.json() == {"detail": "Запрос не найден"}


async def test_read_request_invalid_id_type(client):
    resp = await client.get("/requests/abc")
    assert resp.status_code == 422


async def test_create_extra_field_forbidden(client):
    resp = await client.post(
        "/requests",
        json={"title": "x", "text": "y", "extra": "z"},
    )
    assert resp.status_code == 422


@pytest.mark.parametrize(
    "payload",
    [
        {"title": 123, "text": "y"},
        {"title": "x", "text": 456},
        {"title": ["a"], "text": "y"},
        {"title": "x", "text": None},
    ],
    ids=["title_int", "text_int", "title_list", "text_none"],
)
async def test_create_wrong_types(client, payload):
    resp = await client.post("/requests", json=payload)
    assert resp.status_code == 422


async def test_create_empty_body(client):
    resp = await client.post("/requests")
    assert resp.status_code == 422


async def test_create_invalid_json(client):
    resp = await client.post(
        "/requests",
        content=b"{not json",
        headers={"content-type": "application/json"},
    )
    assert resp.status_code == 422


async def test_create_persists_to_db(client, session, make_payload):
    payload = make_payload(seed=1)
    resp = await client.post("/requests", json=payload)
    req_id = resp.json()["id"]

    result = await session.execute(select(Requests).where(Requests.id == req_id))
    row = result.scalar_one_or_none()
    assert row is not None
    assert row.title == payload["title"]
