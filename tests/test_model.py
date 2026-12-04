from datetime import date

import pytest

from src.model import (
    Catalog,
    Classroom,
    DuplicateIDError,
    EntityNotFoundError,
    InvalidEntityError,
)


def test_add():
    catalog = Catalog()

    room = Classroom(
        id="101",
        name="Аудитория 101",
        category="Лекционная",
        date=date(2020, 9, 1),
        floor=1,
        building=2
    )

    catalog.add(room)

    assert len(catalog) == 1
    assert catalog.get("101") == room
    assert "101" in catalog

def test_duplicate_id():
    catalog = Catalog()

    room = Classroom(
        id="101",
        name="Аудитория 101",
        category="Лекционная",
        date=date(2020, 9, 1),
        floor=1,
        building=2
    )

    catalog.add(room)

    with pytest.raises(DuplicateIDError):
        catalog.add(room)

    assert len(catalog) == 1

def test_invalid_entity():
    with pytest.raises(InvalidEntityError):
        Classroom(
            id="",
            name="Аудитория 101",
            category="Лекционная",
            date=date(2020, 9, 1),
            floor=1,
            building=2
        )

def test_get():
    catalog = Catalog()

    room = Classroom(
        id="101",
        name="Аудитория 101",
        category="Лекционная",
        date=date(2020, 9, 1),
        floor=1,
        building=2
    )

    catalog.add(room)

    assert catalog.get("101") == room

def test_get_not_found():
    catalog = Catalog()

    with pytest.raises(EntityNotFoundError):
        catalog.get("999")

def test_remove():
    catalog = Catalog()

    room = Classroom(
        id="101",
        name="Аудитория 101",
        category="Лекционная",
        date=date(2020, 9, 1),
        floor=1,
        building=2
    )

    catalog.add(room)
    catalog.remove("101")

    assert len(catalog) == 0
    assert "101" not in catalog

def test_remove_not_found():
    catalog = Catalog()

    with pytest.raises(EntityNotFoundError):
        catalog.remove("999")

def test_find_by_category():
    catalog = Catalog()

    room1 = Classroom(
        id="101",
        name="Аудитория 101",
        category="Лекционная",
        date=date(2020, 9, 1),
        floor=1,
        building=2
    )

    room2 = Classroom(
        id="102",
        name="Аудитория 102",
        category="Лабораторная",
        date=date(2020, 9, 1),
        floor=1,
        building=2
    )

    catalog.add(room1)
    catalog.add(room2)

    result = catalog.find_by_category("Лекционная")

    assert len(result) == 1
    assert result[0] == room1   

def test_find_by_name():
    catalog = Catalog()

    room = Classroom(
        id="101",
        name="Аудитория 101",
        category="Лекционная",
        date=date(2020, 9, 1),
        floor=1,
        building=2
    )

    catalog.add(room)

    result = catalog.find_by_name("АУДИТОРИЯ")

    assert len(result) == 1
    assert result[0] == room

def test_find_not_found():
    catalog = Catalog()

    assert len(catalog.find_by_name("999")) == 0
    assert len(catalog.find_by_category("Неизвестная")) == 0

def test_len():
    catalog = Catalog()

    assert len(catalog) == 0

    room = Classroom(
        id="101",
        name="Аудитория 101",
        category="Лекционная",
        date=date(2020, 9, 1),
        floor=1,
        building=2
    )

    catalog.add(room)

    assert len(catalog) == 1

def test_iter():
    catalog = Catalog()

    room1 = Classroom(
        id="102",
        name="Аудитория 102",
        category="Лекционная",
        date=date(2020, 9, 1),
        floor=1,
        building=2
    )

    room2 = Classroom(
        id="101",
        name="Аудитория 101",
        category="Лекционная",
        date=date(2020, 9, 1),
        floor=1,
        building=2
    )

    catalog.add(room1)
    catalog.add(room2)

    assert list(catalog) == [room1, room2]

def test_contains():
    catalog = Catalog()

    room = Classroom(
        id="101",
        name="Аудитория 101",
        category="Лекционная",
        date=date(2020, 9, 1),
        floor=1,
        building=2
    )

    catalog.add(room)

    assert "101" in catalog
    assert "999" not in catalog