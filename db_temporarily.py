from datetime import datetime, timezone

from schemas.ProcessingRequestRead import ProcessingRequestRead as ReqRead

db: dict[int, ReqRead] = {
    1: ReqRead(
        id=1,
        title="Книга",
        description="Та самая первая книга Дж. Р.Р. Мартина, выпущенная в печать!",
        date=datetime.now(timezone.utc),
    ),
    2: ReqRead(
        id=2,
        title="Ручка",
        description="Ручка как ручка, иногда протекает",
        date=datetime.now(timezone.utc),
    ),
    3: ReqRead(
        id=3, title="Молоко", description="Белое...", date=datetime.now(timezone.utc)
    ),
    4: ReqRead(
        id=4, title="Дневник", description="Закрыт", date=datetime.now(timezone.utc)
    ),
}
