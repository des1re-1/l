import json
from logic import validate_records # type: ignore


def load_records(path):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    validate_records(data)
    return data


def save_records(path, records):
    # перед сохранением тоже можно проверить
    validate_records(records)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)