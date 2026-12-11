#!/usr/bin/env python3

class CashRegister:
  def __init__(self, discount=0):
    self._discount = 0
    self._subtotal = 0
    self._total = 0
    self._discount_applied = False
    self.items = []
    self.previous_transactions = []
    self.discount = discount

  @property
  def discount(self):
    return self._discount

  @discount.setter
  def discount(self, value):
    if isinstance(value, int) and not isinstance(value, bool) and 0 <= value <= 100:
      self._discount = value
      if self._discount_applied:
        self._update_total()
    else:
      print("Not valid discount")

  @property
  def total(self):
    return self._total

  @total.setter
  def total(self, value):
    self._total = value
    self._subtotal = value
    self._discount_applied = False

  def _update_total(self):
    if self._discount_applied:
      self._total = self._subtotal * (100 - self.discount) / 100
    else:
      self._total = self._subtotal

  def add_item(self, item, price, quantity=1):
    self.previous_transactions.append({
      "item": item,
      "price": price,
      "quantity": quantity,
    })
    self.items.extend([item] * quantity)
    self._subtotal += price * quantity
    self._update_total()

  def apply_discount(self):
    if not self.previous_transactions:
      print("There is no discount to apply.")
      return

    self._discount_applied = True
    self._update_total()
    print(f"After the discount, the total comes to ${self.total:g}.")

  def void_last_transaction(self):
    if not self.previous_transactions:
      print("There is no transaction to void.")
      return

    transaction = self.previous_transactions.pop()
    self._subtotal -= transaction["price"] * transaction["quantity"]
    del self.items[-transaction["quantity"]:]
    self._update_total()
