import os

def final_price(amount: int) -> int:
    """Return the order amount after applying the discount, if applicable."""
    if amount <= 0:
        raise ValueError("Сумма заказа должна быть положительной")

    discount = 0.05 if amount >= 5000 else 0
    return int(amount * (1 - discount))
