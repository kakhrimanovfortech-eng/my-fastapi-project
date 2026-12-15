from schemas import ProcessingRequestRead as RequestRead

rd = RequestRead.ProcessingRequestRead

db: dict[int, rd] = {
    1: rd(title="Книга", description="Та самая первая книга Дж. Р.Р. Мартина, выпущенная в печать!", date="27-11-2021T16-23-09Z"),
    2: rd(title="Ручка", description="Ручка как ручка, иногда протекает", date="27-11-2021T16-23-09Z"),
    3: rd(
        title="Молоко",
        description="Белое...",
        date="27-11-2021T16-23-09Z"
    ),
    4: rd(
        title="Дневник",
        description="Закрыт",
        date="27-11-2021T16-23-09Z"
    ),
}