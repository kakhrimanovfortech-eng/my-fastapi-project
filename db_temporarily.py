from datetime import datetime, timezone

from schemas.ProcessingRequestRead import ProcessingRequestRead as ReqRead

db: dict[int, ReqRead] = {
    1: ReqRead(
        id=1,
        title="Книга",
        text="Та самая первая книга Дж. Р.Р. Мартина, выпущенная в печать!",
        created_at=datetime.now(timezone.utc),
    ),
    2: ReqRead(
        id=2,
        title="Ручка",
        text="Ручка как ручка, иногда протекает",
        created_at=datetime.now(timezone.utc),
    ),
    3: ReqRead(
        id=3, title="Молоко", text="Белое...", created_at=datetime.now(timezone.utc)
    ),
    4: ReqRead(
        id=4, title="Дневник", text="Закрыт", created_at=datetime.now(timezone.utc)
    ),
}
