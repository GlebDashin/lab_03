import json
from datetime import date
import pytest
from src.model import Classroom, CorruptedFileError, UnsupportedVersionError
from src.storage import open_data, save_data

def test_round_trip(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    room = Classroom(
        id="101",
        name="Аудитория 101",
        category="Лекционная",
        date=date(2020, 9, 1),
        floor=1,
        building=2
    )

    data = (1, {"101": room})

    save_data(data)

    assert open_data() == data

def test_corrupted_json(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    with open("storage.json", "w", encoding="utf-8") as file:
        file.write("invalid json")

    with pytest.raises(CorruptedFileError):
        open_data()

def test_unsupported_version(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    data = {
        "format_version": 999,
        "items": {}
    }

    with open("storage.json", "w", encoding="utf-8") as file:
        json.dump(data, file)

    with pytest.raises(UnsupportedVersionError):
        open_data()