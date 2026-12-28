import random

from faker import Faker

_fake = Faker()


def random_request_payload(seed: int | None = None) -> dict:
    """Валидный payload с рандомизированными значениями."""
    if seed is not None:
        random.seed(seed)
        Faker.seed(seed)

    return {
        "title": _fake.sentence(nb_words=4)[:150],
        "text": _fake.text(max_nb_chars=10_000),
    }


def boundary_values(max_length: int = 150) -> list:
    """Граничные значения для строкового поля"""
    return [
        "",  # пустая строка
        " ",  # пробел
        "a",  # один символ
        "a" * max_length,  # ровно максимум
        "a" * (max_length + 1),  # на один больше максимума
        "a" * (max_length - 1),  # на один меньше
        "'; DROP TABLE requests;--",  # спецсимволы / инъекция
        "\x00\x01\x02",  # нулевые байты
    ]


def boundary_title_values() -> list:
    """Граничные значения для строкового поля title."""
    return boundary_values(150)


def boundary_text_values() -> list:
    """Граничные значения для строкового поля title."""
    return boundary_values(10_000)


def missing_field_payloads() -> list[dict]:
    """Payload'ы с отсутствующими обязательными полями."""
    return [
        {},
        {"title": "только заголовок"},
        {"text": "только текст"},
        {"title": None, "text": "текст"},
    ]
