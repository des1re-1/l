from pathlib import Path
from tempfile import TemporaryDirectory
from storage import save_records, load_records # type: ignore

records = [
    {"id": 1, "title": "A", "category": "x", "amount": 1, "completed": False},
    {"id": 2, "title": "B", "category": "y", "amount": 2, "completed": True},
]

with TemporaryDirectory() as d:
    path = Path(d) / "data.json"
    save_records(path, records)
    loaded = load_records(path)
    assert loaded == records

print("ok")