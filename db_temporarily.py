from schemas.ProcessingRequestRead import ReqRead
from datetime import datetime


db: dict[int, ReqRead] = {
    1: ReqRead(title="Книга", description="Та самая первая книга Дж. Р.Р. Мартина, выпущенная в печать!", date=datetime.now()),
    2: ReqRead(title="Ручка", description="Ручка как ручка, иногда протекает", date=datetime.now()),
    3: ReqRead(
        title="Молоко",
        description="Белое...",
        date=datetime.now()
    ),
    4: ReqRead(
        title="Дневник",
        description="Закрыт",
        date=datetime.now()
    ),
}