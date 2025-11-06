# Project 2 — CLI Budget / Transaction Utilities

Small Python project showing incremental exercises for a budget/transaction utility.
Each exercise (ex_01 .. ex_05) is a step: from a function that prints transactions to a CLI wallet
with JSON persistence.

## Repository layout

- ex_01/Transaction.py — simple printer for transaction lists ([`ex_01.Transaction.show_transactions`](ex_01/Transaction.py))
- ex_02/Budget.py — minimal `Budget` class with in-memory transactions ([`ex_02.Budget.Budget`](ex_02/Budget.py))
- ex_03/History.py + ex_03/data.json — `Budget` that can load transactions from a JSON file ([`ex_03.History.Budget`](ex_03/History.py), [ex_03/data.json](ex_03/data.json))
- ex_04/Finance/Budget.py — packaged `Budget` variant that accepts a JSON path ([`ex_04.Finance.Budget.Budget`](ex_04/Finance/Budget.py))
- ex_05/Finance/* — final CLI app: persistent JSON-backed wallet with add/list/save CLI features
  - [`ex_05.Finance.Budget.Budget`](ex_05/Finance/Budget.py)
  - CLI entry functions: [`ex_05.Finance.Budget.app`](ex_05/Finance/Budget.py), [`ex_05.Finance.Budget.save`](ex_05/Finance/Budget.py), [`ex_05.Finance.Budget.menu`](ex_05/Finance/Budget.py), [`ex_05.Finance.Budget.module`](ex_05/Finance/Budget.py)
  - packaged export: [ex_05/Finance/__init__.py](ex_05/Finance/__init__.py)
  - sample data: [ex_05/Finance/data.json](ex_05/Finance/data.json)

## Features (ex_05 - final)
- Loads transactions from a JSON file on init (default ./data.json). See [ex_05/Finance/data.json](ex_05/Finance/data.json).
- Groups transactions by category (category names are capitalized).
- Add single or multiple transactions programmatically.
- Print per-category transaction history with human-readable formatting.
- Calculate and print a simple balance summary.
- CLI menu to consult balance, add transactions, view history, and quit (saves on exit).

## JSON format
Expected structure (see [ex_05/Finance/data.json](ex_05/Finance/data.json)):
```json
{
  "transactions": [
    { "value": 123.0, "category": "Food" },
    { "value": -42.5, "category": "Transport" }
  ]
}
```

## Quick usage

Run the CLI wallet (final exercise):
```sh
python3 ex_05/Finance/Budget.py
```
The script calls `app()` directly and provides the interactive menu. See [`ex_05.Finance.Budget.app`](ex_05/Finance/Budget.py).

Programmatic usage (example):
```py
from ex_05.Finance.Budget import Budget  # or import from package: from ex_05.Finance import Budget

wallet = Budget("./ex_05/Finance/data.json")
wallet.add_transaction({"category": "food", "value": 50})
print(wallet.get_balance())
```
Refer to the class and methods: [`ex_05.Finance.Budget.Budget`](ex_05/Finance/Budget.py).

## API summary (selected methods)
- Budget(path="./data.json") — constructor that loads JSON if file exists. ([ex_05/Finance/Budget.py](ex_05/Finance/Budget.py))
- get_transactions() — returns internal transactions dict
- get_data() — returns raw JSON data structure
- get_path() — returns JSON path
- get_category() — list of categories
- add_transaction(transaction: dict) — add one transaction
- add_transactions(list_of_transactions) — add multiple transactions
- get_balance() — returns a summary string
(See method implementations in [`ex_05.Finance.Budget.Budget`](ex_05/Finance/Budget.py).)

## Notes & development
- Error handling prints the exception and exits with code 84 on invalid inputs — consistent across exercises.
- Category names are normalized with `.capitalize()`; adjust if you need case-preserving behavior.
- The CLI writes the updated JSON with `json.dump(..., indent=4)` when quitting (see [`ex_05.Finance.Budget.save`](ex_05/Finance/Budget.py)).
- Earlier exercises (ex_01..ex_04) progressively introduce functionality and can be inspected for reference:
  - [`ex_01.Transaction.show_transactions`](ex_01/Transaction.py)
  - [`ex_02.Budget.Budget`](ex_02/Budget.py)
  - [`ex_03.History.Budget`](ex_03/History.py)
  - [`ex_04.Finance.Budget.Budget`](ex_04/Finance/Budget.py)

## Contributing
- Add tests or a requirements file.
- Improve input validation and error reporting.
- Consider using pathlib and proper logging instead of prints/exit.

## License
No explicit license provided. Add a LICENSE file if you intend to publish.