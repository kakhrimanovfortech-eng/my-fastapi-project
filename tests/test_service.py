from datetime import datetime, timezone

import pytest

from schemas.ProcessingRequestCreate import ProcessingRequestCreate
from service.request_service import RequestService

pytestmark = pytest.mark.service


# ---------- get_item ----------


async def test_get_item_returns_existing_record(session):
    service = RequestService(session)
    created = await service.write(ProcessingRequestCreate(title="t", text="body"))

    fetched = await service.get_item(created.id)

    assert fetched.id == created.id
    assert fetched.title == "t"
    assert fetched.text == "body"


async def test_get_item_missing_raises_key_error(session):
    service = RequestService(session)

    with pytest.raises(KeyError):
        await service.get_item(999_999)


# ---------- write ----------


async def test_write_persists_record_with_id(session):
    service = RequestService(session)

    record = await service.write(ProcessingRequestCreate(title="t", text="body"))

    assert record.id is not None
    assert isinstance(record.id, int)
    assert record.id > 0
    assert record.title == "t"
    assert record.text == "body"


async def test_write_sets_status_created(session):
    service = RequestService(session)

    record = await service.write(ProcessingRequestCreate(title="t", text="body"))

    assert record.status == "created"


async def test_write_strips_title(session):
    service = RequestService(session)

    record = await service.write(ProcessingRequestCreate(title="  abc  ", text="body"))

    assert record.title == "abc"


async def test_write_does_not_strip_text(session):
    service = RequestService(session)

    record = await service.write(ProcessingRequestCreate(title="t", text="  body  "))

    assert record.text == "  body  "


async def test_write_sets_timezone_aware_created_at(session):
    service = RequestService(session)
    before = datetime.now(timezone.utc)

    record = await service.write(ProcessingRequestCreate(title="t", text="body"))

    after = datetime.now(timezone.utc)

    assert record.created_at.tzinfo is not None
    assert before <= record.created_at <= after


async def test_write_returns_record_readable_via_get_item(session):
    service = RequestService(session)

    created = await service.write(ProcessingRequestCreate(title="t", text="body"))
    fetched = await service.get_item(created.id)

    assert fetched.id == created.id
    assert fetched.title == created.title
    assert fetched.text == created.text
    assert fetched.status == created.status


# ---------- delete_all_entries ----------


async def test_delete_all_entries_removes_everything(session):
    service = RequestService(session)
    a = await service.write(ProcessingRequestCreate(title="a", text="1"))
    b = await service.write(ProcessingRequestCreate(title="b", text="2"))

    await service.delete_all_entries()

    with pytest.raises(KeyError):
        await service.get_item(a.id)
    with pytest.raises(KeyError):
        await service.get_item(b.id)


async def test_delete_all_entries_on_empty_table_is_noop(session):
    service = RequestService(session)

    await service.delete_all_entries()  # не должно поднять исключение
