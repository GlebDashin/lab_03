import json
from dataclasses import asdict
from datetime import date

from model import Classroom, CorruptedFileError, UnsupportedVersionError


def open_data() -> tuple[int, dict[str, Classroom]]:
    """Получение кортежа БД из json файла"""
    try:
        with open("storage.json", encoding="utf-8") as file:
            data = json.load(file)
    except json.JSONDecodeError:
        raise CorruptedFileError("Некорректный json")

    if not isinstance(data, dict) or "format_version" not in data:
        raise CorruptedFileError("Неверная версия")
    
    format_version = data["format_version"]

    if type(format_version) is not int or format_version != 1:
        raise UnsupportedVersionError("Неподдерживаемая версия")
    
    classrooms={}

    try:
        if not isinstance(data["items"], dict):
            raise CorruptedFileError("Некорректный формат items")
        
        for id in data["items"]:
            classroom_data = data["items"][id]
            classroom_data["date"] = date.fromisoformat(classroom_data["date"])
            classroom_data = Classroom(**classroom_data)

            if id != classroom_data.id:
                raise CorruptedFileError("Идентификаторы не совпадают")
            
            classrooms[id] = classroom_data
    except (KeyError, TypeError, ValueError):
        raise CorruptedFileError("Некорректные данные аудитории")
    
    return format_version, classrooms

def save_data(data: tuple[int, dict[str, Classroom]]) -> None:
    """Сохранение кортежа БД в json файл"""
    format_version, classrooms = data

    items ={}
    for id in classrooms:
        classroom_data = asdict(classrooms[id])
        classroom_data["date"] = classroom_data["date"].isoformat()
        items[id] = classroom_data

    json_data = {
        "format_version": format_version,
        "items": items
    }

    with open("storage.json", "w", encoding="utf-8") as file:
        json.dump(json_data, file)