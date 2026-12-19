"""Reports. Shows POLYMORPHISM: every report has generate(), each works differently."""
from abc import ABC, abstractmethod
from collections import defaultdict

from .models import Expense


class Report(ABC):
    title = "Report"

    @abstractmethod
    def generate(self, expenses: list[Expense]) -> str:
        ...

    def show(self, expenses: list[Expense]) -> None:
        print(f"\n===== {self.title} =====")
        print(self.generate(expenses))


class SummaryReport(Report):
    title = "Summary"

    def generate(self, expenses):
        if not expenses:
            return "No expenses yet."
        total = sum(e.amount for e in expenses)
        biggest = max(expenses, key=lambda e: e.amount)
        return (f"Count   : {len(expenses)}\n"
                f"Total   : {total:.2f}\n"
                f"Average : {total / len(expenses):.2f}\n"
                f"Biggest : {biggest.title} ({biggest.amount:.2f})")


class CategoryReport(Report):
    title = "By Category"

    def generate(self, expenses):
        if not expenses:
            return "No expenses yet."
        totals = defaultdict(float)
        for e in expenses:
            totals[e.category.value] += e.amount
        grand = sum(totals.values())
        lines = []
        for name, amount in sorted(totals.items(), key=lambda x: -x[1]):
            bar = "#" * int(amount / grand * 20)
            lines.append(f"{name:<14}{amount:>10.2f}  {bar}")
        return "\n".join(lines)


class MonthlyReport(Report):
    title = "By Month"

    def generate(self, expenses):
        if not expenses:
            return "No expenses yet."
        totals = defaultdict(float)
        for e in expenses:
            totals[e.date.strftime("%Y-%m")] += e.amount
        return "\n".join(f"{m}   {a:>10.2f}" for m, a in sorted(totals.items()))
