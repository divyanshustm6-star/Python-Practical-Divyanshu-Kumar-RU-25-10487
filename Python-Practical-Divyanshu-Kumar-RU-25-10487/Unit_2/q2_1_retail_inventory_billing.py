"""
Name: Divyanshu Kumar
Roll Number: RU-25-10487
Unit: 2
Question Number: 2.1 - Modular Retail Inventory & Billing System
"""

import datetime
import billing_utils


def main() -> None:
    inventory = {
        "P101": {"name": "Laptop Stand", "price": 1200.0, "stock": 10, "category": "Accessories"},
        "P102": {"name": "Wireless Mouse", "price": 650.0, "stock": 20, "category": "Accessories"},
        "P103": {"name": "Python Textbook", "price": 850.0, "stock": 15, "category": "Books"},
        "P104": {"name": "USB-C Hub", "price": 1800.0, "stock": 8, "category": "Electronics"},
    }
    promo_categories = {"Electronics", "Books", "Stationery"}

    cart = []
    purchased_categories = set()

    print("=== AVAILABLE INVENTORY ===")
    for code, info in inventory.items():
        print(f"{code}: {info['name']} | Rs.{info['price']:.2f} | Stock: {info['stock']} | {info['category']}")

    while True:
        code = input("\nEnter product code to add (or 'done' to checkout): ").strip().upper()
        if code == "DONE":
            break
        if code not in inventory:
            print("Invalid product code.")
            continue
        qty = int(input("Enter quantity: "))
        if qty <= 0 or qty > inventory[code]["stock"]:
            print("Invalid or insufficient stock.")
            continue
        inventory[code]["stock"] -= qty
        item = inventory[code]
        cart.append((code, item["name"], qty, item["price"], qty * item["price"]))
        purchased_categories.add(item["category"])

    if not cart:
        print("Cart is empty. Exiting.")
        return

    subtotal = sum(entry[4] for entry in cart)
    summary = billing_utils.compute_bill(subtotal)
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print("\n" + "=" * 56)
    print("                    TAX INVOICE")
    print(f"Date/Time: {timestamp}")
    print("=" * 56)
    print(f"{'Code':<8}{'Item':<20}{'Qty':>5}{'Price':>10}{'Total':>12}")
    for code, name, qty, price, total in cart:
        print(f"{code:<8}{name:<20}{qty:>5}{price:>10.2f}{total:>12.2f}")
    print("-" * 56)
    print(f"{'Subtotal':<43}Rs.{summary['subtotal']:>9.2f}")
    print(f"{'Discount':<43}Rs.{summary['discount']:>9.2f}")
    print(f"{'GST (18%)':<43}Rs.{summary['gst']:>9.2f}")
    print(f"{'Grand Total':<43}Rs.{summary['grand_total']:>9.2f}")
    print("=" * 56)
    print(f"Purchased Categories        : {purchased_categories}")
    print(f"Promo Categories Matched    : {purchased_categories & promo_categories}")
    print(f"Unexplored Promo Categories : {promo_categories - purchased_categories}")


if __name__ == "__main__":
    main()
