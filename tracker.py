"""Main class. Shows ENCAPSULATION and GENERATORS."""
from collections import defaultdict
from datetime import date
from typing import Iterator, Optional

from .decorators import log_action, timer
from .models import Category, Expense
from .storage import BaseStorage


class ExpenseTracker:
    def __init__(self, storage: BaseStorage):
        self._storage = storage                    # private (encapsulation)
        self._expenses: list[Expense] = storage.load()

    # ---------- basic operations ----------
    @log_action
    def add_expense(self, title: str, amount: float,
                    category: Category = Category.OTHER,
                    currency: str = "PKR",
                    on_date: Optional[date] = None) -> Expense:
        data = {"title": title, "amount": amount,
                "category": category, "currency": currency}
        if on_date:
            data["date"] = on_date
        expense = Expense(**data)                  # Pydantic validates here
        self._expenses.append(expense)
        self._storage.save(self._expenses)
        return expense

    @log_action
    def delete_expense(self, expense_id: str) -> bool:
        for expense in self._expenses:
            if expense.id == expense_id:
                self._expenses.remove(expense)
                self._storage.save(self._expenses)
                return True
        return False

    @property
    def expenses(self) -> list[Expense]:
        """Read-only copy so outside code cannot break our data."""
        return list(self._expenses)

    # ---------- generators ----------
    def iter_expenses(self, category: Optional[Category] = None,
                      month: Optional[int] = None,
                      year: Optional[int] = None) -> Iterator[Expense]:
        """Generator: yields one matching expense at a time (memory friendly)."""
        for e in self._expenses:
            if category and e.category != category:
                continue
            if month and e.date.month != month:
                continue
            if year and e.date.year != year:
                continue
            yield e

    # ---------- calculations ----------
    @timer
    def total(self, **filters) -> float:
        return round(sum(e.amount for e in self.iter_expenses(**filters)), 2)

    def totals_by_category(self) -> dict[str, float]:
        result: dict[str, float] = defaultdict(float)
        for e in self._expenses:
            result[e.category.value] += e.amount
        return {k: round(v, 2) for k, v in result.items()}

    def totals_by_currency(self) -> dict[str, float]:
        result: dict[str, float] = defaultdict(float)
        for e in self._expenses:
            result[e.currency] += e.amount
        return {k: round(v, 2) for k, v in result.items()}
