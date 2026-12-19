# Name: Kunal Kumar | Roll No: RU-25-10725 | Unit: 2 | Question: 2.1
"""Retail inventory and billing. Keep billing_utils.py in the same folder."""

from datetime import datetime
import math
from billing_utils import calculate_bill

inventory = {
    "P101": {"name":"Notebook", "price":60.0, "stock":30, "category":"Stationery"},
    "P102": {"name":"Pen Pack", "price":40.0, "stock":50, "category":"Stationery"},
    "P103": {"name":"USB Drive", "price":450.0, "stock":12, "category":"Electronics"},
    "P104": {"name":"Mouse", "price":650.0, "stock":10, "category":"Electronics"},
    "P105": {"name":"Bottle", "price":180.0, "stock":20, "category":"Lifestyle"},
}
promo_categories = {"Electronics", "Lifestyle"}

def main():
    cart = {}
    while True:
        print("\n--- STORE ---")
        for code, item in inventory.items():
            print(code, item["name"], f"Rs.{item['price']:.2f}", "Stock:", item["stock"])
        code = input("Product code (or DONE): ").strip().upper()
        if code == "DONE": break
        if code not in inventory:
            print("Unknown product."); continue
        try:
            qty = int(input("Quantity: "))
            if qty <= 0 or qty > inventory[code]["stock"]:
                print("Invalid quantity / insufficient stock."); continue
            cart[code] = cart.get(code, 0) + qty
            inventory[code]["stock"] -= qty
        except ValueError:
            print("Enter a whole-number quantity.")
    if not cart:
        print("Cart is empty."); return
    subtotal, discount, gst, total, categories, promo_count = calculate_bill(cart, inventory, promo_categories)
    print("\n========== INVOICE ==========")
    print("Date:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    for code, qty in cart.items():
        item = inventory[code]
        print(f"{item['name']:<15} x{qty:<3} Rs.{item['price']*qty:.2f}")
    print("Categories:", sorted(categories), "| Promotional categories:", promo_count)
    print(f"Subtotal: Rs.{subtotal:.2f}\nDiscount: -Rs.{discount:.2f}\nGST (5%): Rs.{gst:.2f}")
    print(f"GRAND TOTAL: Rs.{total:.2f}")
    print("Rounded payable amount:", math.ceil(total))

if __name__ == "__main__":
    main()
