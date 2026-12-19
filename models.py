"""Pydantic models: data validation happens here."""
from datetime import date as date_type
from enum import Enum
from uuid import uuid4

from pydantic import BaseModel, Field, field_validator


class Category(str, Enum):
    FOOD = "Food"
    TRANSPORT = "Transport"
    BILLS = "Bills"
    SHOPPING = "Shopping"
    HEALTH = "Health"
    ENTERTAINMENT = "Entertainment"
    OTHER = "Other"


class Expense(BaseModel):
    """One expense. Pydantic rejects invalid data automatically."""

    id: str = Field(default_factory=lambda: uuid4().hex[:8])
    title: str = Field(min_length=1, max_length=100)
    amount: float = Field(gt=0, description="Must be greater than 0")
    category: Category = Category.OTHER
    date: date_type = Field(default_factory=date_type.today)
    currency: str = Field(default="PKR", min_length=3, max_length=3)

    @field_validator("title")
    @classmethod
    def clean_title(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Title cannot be empty")
        return value.title()

    @field_validator("currency")
    @classmethod
    def upper_currency(cls, value: str) -> str:
        return value.upper()
