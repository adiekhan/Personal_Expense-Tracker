# Smart Personal Expense Tracker

A beginner-friendly command-line app to track everyday expenses, built with Python.

## Features
- Add, view and delete expenses (saved in a JSON file)
- Reports: summary, by category, by month
- Live currency conversion using a free public API
- Input validation with Pydantic

## Python concepts used
| Concept | Where |
|---|---|
| OOP: Encapsulation | `tracker.py` (private `_expenses`, read-only property) |
| OOP: Abstraction | `storage.py` (`BaseStorage`), `reports.py` (`Report`) |
| OOP: Inheritance | `JSONStorage(BaseStorage)`, reports inherit `Report` |
| OOP: Polymorphism | `reports.py` (each report overrides `generate`) |
| Asynchronous programming | `api.py` (`async`/`await`, `asyncio.gather`) |
| JSON handling | `storage.py` |
| API handling | `api.py` (httpx) |
| Decorators | `decorators.py` (`@log_action`, `@timer`) |
| Generators | `tracker.py` (`iter_expenses` uses `yield`) |
| Pydantic validation | `models.py` |
| Virtual environment | `venv` (see below) |

## Setup
```bash
git clone https://github.com/YOUR-USERNAME/smart-expense-tracker.git
cd smart-expense-tracker

python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

pip install -r requirements.txt
```

## Run
```bash
python main.py
```

## Run tests
```bash
pytest
```

## Project structure
```
smart-expense-tracker/
├── main.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
├── data/            (expenses.json is created here)
├── expense_tracker/
│   ├── models.py
│   ├── storage.py
│   ├── tracker.py
│   ├── reports.py
│   ├── decorators.py
│   └── api.py
└── tests/
    └── test_tracker.py
```

## License
MIT
