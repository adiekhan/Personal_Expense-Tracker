"""Storage layer. Shows ABSTRACTION and INHERITANCE."""
import json
from abc import ABC, abstractmethod
from pathlib import Path

from .models import Expense


class BaseStorage(ABC):
    """Abstract class: defines WHAT a storage must do, not HOW."""

    @abstractmethod
    def load(self) -> list[Expense]:
        ...

    @abstractmethod
    def save(self, expenses: list[Expense]) -> None:
        ...


class JSONStorage(BaseStorage):
    """Saves expenses in a JSON file."""

    def __init__(self, filepath: str = "data/expenses.json"):
        self.filepath = Path(filepath)

    def load(self) -> list[Expense]:
        if not self.filepath.exists():
            return []
        try:
            raw = json.loads(self.filepath.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            print("Warning: data file is corrupted. Starting with an empty list.")
            return []
        return [Expense.model_validate(item) for item in raw]

    def save(self, expenses: list[Expense]) -> None:
        self.filepath.parent.mkdir(parents=True, exist_ok=True)
        data = [e.model_dump(mode="json") for e in expenses]
        self.filepath.write_text(json.dumps(data, indent=2), encoding="utf-8")
