# Name: Kunal Kumar | Roll No: RU-25-10725 | Unit: 2 | Question: 2.1 (helper module)
"""Reusable functions for the retail billing application."""

def calculate_bill(cart, inventory, promo_categories):
    subtotal = sum(inventory[code]["price"] * qty for code, qty in cart.items())
    categories = {inventory[code]["category"] for code in cart}
    promo_count = len(categories & promo_categories)
    discount_rate = 0.10 if subtotal >= 5000 else 0.05 if subtotal >= 2000 else 0
    discount = subtotal * discount_rate
    gst = (subtotal - discount) * 0.05
    return subtotal, discount, gst, subtotal - discount + gst, categories, promo_count
