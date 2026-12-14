#!/usr/bin/env python3


class CashRegister:
    """Models a simple cash register: add items, apply a discount, void sales."""

    def __init__(self, discount=0):
        # Goes through the discount property setter below, so invalid values
        # are rejected on creation too (and discount falls back to 0).
        self._discount = 0
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

    @property
    def discount(self):
        """Percentage (0-100) taken off the total by apply_discount()."""
        return self._discount

    @discount.setter
    def discount(self, value):
        # bool is a subclass of int in Python, so exclude it explicitly.
        if isinstance(value, int) and not isinstance(value, bool) and 0 <= value <= 100:
            self._discount = value
        else:
            # Keep the existing (valid) discount and tell the user why.
            print("Not valid discount")

    def add_item(self, item, price, quantity=1):
        """Add `quantity` of `item` at `price` each to the sale."""
        self.total = round(self.total + price * quantity, 2)
        # One entry per unit, so items == ["eggs", "eggs", "tomato"], etc.
        self.items.extend([item] * quantity)
        # Remember the sale so void_last_transaction() can undo it.
        self.previous_transactions.append(
            {"item": item, "price": price, "quantity": quantity}
        )

    def apply_discount(self):
        """Reduce the total by `discount` percent and print the new total."""
        if self.discount == 0 or not self.previous_transactions:
            print("There is no discount to apply.")
            return

        self.total = round(self.total * (100 - self.discount) / 100, 2)
        # Show whole-dollar totals without a trailing ".0" (e.g. $800).
        shown = int(self.total) if self.total == int(self.total) else self.total
        print(f"After the discount, the total comes to ${shown}.")

    def void_last_transaction(self):
        """Undo the most recent add_item() call."""
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return

        last = self.previous_transactions.pop()
        # Take the voided amount back off the total...
        self.total = round(self.total - last["price"] * last["quantity"], 2)
        # ...and remove that sale's units from the end of the items list.
        del self.items[len(self.items) - last["quantity"]:]
