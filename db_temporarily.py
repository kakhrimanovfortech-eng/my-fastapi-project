from schemas.ProcessingRequestRead import ReqRead

db: dict[int, ReqRead] = {
    1: ReqRead(title="Книга", description="Та самая первая книга Дж. Р.Р. Мартина, выпущенная в печать!", date="27-11-2021T16-23-09Z"),
    2: ReqRead(title="Ручка", description="Ручка как ручка, иногда протекает", date="27-11-2021T16-23-09Z"),
    3: ReqRead(
        title="Молоко",
        description="Белое...",
        date="27-11-2021T16-23-09Z"
    ),
    4: ReqRead(
        title="Дневник",
        description="Закрыт",
        date="27-11-2021T16-23-09Z"
    ),
}