"""Safe reading and writing of JSON data files."""

import json
import os
from pathlib import Path

from utils.errors import DataFileError

DATA_FOLDER = Path(__file__).resolve().parent.parent / "data"


class FileDatabase:
    """Stores one dictionary of records in one JSON file."""

    def __init__(self, filename):
        self._path = DATA_FOLDER / filename

    def load(self):
        """Return all records, or an empty dictionary if no file."""
        try:
            with open(self._path, "r", encoding="utf-8") as file:
                data = json.load(file)
        except FileNotFoundError:
            return {}
        except (OSError, ValueError) as error:
            raise DataFileError(
                f"{self._path.name} is damaged or cannot be read."
            ) from error
        if not isinstance(data, dict):
            raise DataFileError(f"{self._path.name} has the wrong format.")
        return data

    def save(self, data):
        """Write to a temporary file, then replace the original."""
        temp_path = self._path.with_suffix(".tmp")
        try:
            self._path.parent.mkdir(exist_ok=True)
            with open(temp_path, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4)
            os.replace(temp_path, self._path)
        except (OSError, TypeError) as error:
            raise DataFileError(f"Could not save {self._path.name}.") from error
        finally:
            temp_path.unlink(missing_ok=True)

    def initialise(self):
        """Create the file if missing, and check it can be read."""
        records = self.load()
        if not self._path.exists():
            self.save(records)

    def add(self, record, prefix):
        """Create a record and return its new ID."""
        records = self.load()
        record_id = self.next_id(records, prefix)
        records[record_id] = record
        self.save(records)
        return record_id

    def get(self, record_id):
        """Read one record."""
        records = self.load()
        if record_id not in records:
            raise RecordNotFoundError(f"No record with ID {record_id}.")
        return records[record_id]

    def update(self, record_id, changes):
        """Change some fields of one record."""
        records = self.load()
        if record_id not in records:
            raise RecordNotFoundError(f"No record with ID {record_id}.")
        records[record_id].update(changes)
        self.save(records)

    def delete(self, record_id):
        """Permanently remove a record that has no history."""
        records = self.load()
        if record_id not in records:
            raise RecordNotFoundError(f"No record with ID {record_id}.")
        del records[record_id]
        self.save(records)

    @staticmethod
    def next_id(records, prefix):
        """Return the next ID, such as U001 or U002."""
        numbers = [int(key[len(prefix):]) for key in records]
        return f"{prefix}{max(numbers, default=0) + 1:03d}"
   
    from utils.errors import DataFileError, RecordNotFoundError
