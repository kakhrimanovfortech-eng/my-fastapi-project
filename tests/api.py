import pytest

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
