from dataclasses import dataclass
from datetime import date


class CatalogError(Exception):
    pass


class InvalidEntityError(CatalogError, ValueError):
    pass


class DuplicateIDError(CatalogError, ValueError):
    pass


class EntityNotFoundError(CatalogError, LookupError):
    pass


class UnsupportedVersionError(CatalogError):
    pass


class CorruptedFileError(CatalogError):
    pass

@dataclass
class Classroom:
    id: str
    name: str
    category: str
    date: date
    floor: int
    building: int

    def __post_init__(self):
        if not isinstance(self.id, str) or not self.id.strip():
            raise InvalidEntityError("Некорректный id")

        if not isinstance(self.name, str) or not self.name.strip():
            raise InvalidEntityError("Некорректное название")

        if not isinstance(self.category, str) or not self.category.strip():
            raise InvalidEntityError("Некорректная категория")

        if not isinstance(self.date, date):
            raise InvalidEntityError("Некорректная дата")

        if type(self.floor) is not int:
            raise InvalidEntityError("Некорректный этаж")

        if type(self.building) is not int:
            raise InvalidEntityError("Некорректный корпус")

class Catalog:
    def __init__(self, classrooms=None):
        if classrooms is not None:
            self.classrooms = classrooms
        else:
            self.classrooms = {}

    def add(self, item: Classroom) -> None:
        if not isinstance(item, Classroom):
            raise TypeError("Ожидается объект Classroom")

        if item.id in self.classrooms:
            raise DuplicateIDError("id занят")
        self.classrooms[item.id] = item

    def get(self, item_id: str) -> Classroom:
        if item_id not in self.classrooms:
            raise EntityNotFoundError("Аудитория не найдена")
        return self.classrooms[item_id]
    
    def remove(self, item_id: str) -> None:
        if item_id not in self.classrooms:
            raise EntityNotFoundError("Аудитория не найдена")

        del self.classrooms[item_id]

    def find_by_category(self, category: str) -> list[Classroom]:
        return [
            item for item in self.classrooms.values()
            if item.category == category
        ]

    def find_by_name(self, query: str) -> list[Classroom]:
        query = query.casefold()

        return [
            item for item in self.classrooms.values()
            if query in item.name.casefold()
        ]

    def __len__(self) -> int:
        return len(self.classrooms)

    def __iter__(self):
        return iter(self.classrooms.values())

    def __contains__(self, item_id: str) -> bool:
        return item_id in self.classrooms

