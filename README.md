# Cash Register (OOP Part 2)

A small Python model of an e-commerce cash register. It tracks the items in a
sale, applies a percentage discount, and can void the most recent transaction.

## Features

- Create a register with an optional discount percentage (defaults to `0`)
- Add items with a price and optional quantity
- Apply the discount to the running total
- Void the last transaction, restoring both the total and the items list

## Project structure

```
lib/
  cash_register.py                # CashRegister class
  testing/cash_register_test.py   # pytest suite
images/
  Tests.png                       # screenshot of passing tests
```

## Setup

```bash
pipenv install && pipenv shell   # or: pip install pytest
```

## Usage

```python
from cash_register import CashRegister

register = CashRegister(20)            # 20% discount
register.add_item("eggs", 2.50, 2)     # item, price, quantity (default 1)
register.add_item("macbook air", 1000)

register.apply_discount()
# After the discount, the total comes to $804.

register.void_last_transaction()       # removes the macbook from items/total
```

### Attributes

| Attribute | Description |
| --- | --- |
| `discount` | Integer 0-100 (percent off). Invalid values print `Not valid discount` and are ignored. |
| `total` | Running total, starts at `0`. |
| `items` | List of item names, one entry per unit, starts empty. |
| `previous_transactions` | List of `{"item", "price", "quantity"}` dicts, starts empty. |

### Methods

| Method | Behavior |
| --- | --- |
| `add_item(item, price, quantity=1)` | Adds to `total`, `items`, and `previous_transactions`. |
| `apply_discount()` | Takes `discount`% off `total` and prints the new total. Prints `There is no discount to apply.` if there is no discount. |
| `void_last_transaction()` | Undoes the last `add_item`. Prints `There is no transaction to void.` if there is nothing to void. |

## Running the tests

```bash
python -m pytest -v
```

All 14 tests should pass:

![Tests passing](images/Tests.png)

## Notes

- `apply_discount()` changes only `total`. Voiding a transaction after applying
  a discount subtracts the item's full price, so void before discounting.