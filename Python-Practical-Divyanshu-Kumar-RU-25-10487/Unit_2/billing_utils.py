"""
Name: Divyanshu Kumar
Roll Number: RU-25-10487
Unit: 2
Question Number: 2.1 - Custom Helper Module (billing_utils.py)
"""

import math


def calculate_discount(subtotal: float) -> float:
    """Apply tiered discounts based on subtotal."""
    if subtotal >= 5000:
        return subtotal * 0.15
    elif subtotal >= 2000:
        return subtotal * 0.10
    elif subtotal >= 1000:
        return subtotal * 0.05
    return 0.0


def calculate_gst(amount: float, rate: float = 0.18) -> float:
    """Calculate GST rounded up to 2 decimal places."""
    return math.ceil(amount * rate * 100) / 100


def compute_bill(subtotal: float, gst_rate: float = 0.18) -> dict:
    discount = calculate_discount(subtotal)
    taxable = subtotal - discount
    gst = calculate_gst(taxable, gst_rate)
    grand_total = round(taxable + gst, 2)
    return {
        "subtotal": round(subtotal, 2),
        "discount": round(discount, 2),
        "taxable": round(taxable, 2),
        "gst": round(gst, 2),
        "grand_total": grand_total,
    }
