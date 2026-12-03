"""
Week 10 · Lesson 7: Error handling with try/except
Uptrail Data Career Programme · Module 3: Python & Version Control
STARTER FILE
Run in VS Code with your virtual environment active.
"""

# Step 1: One bad value stops everything
# This step raises an error on purpose. Uncomment the lines to see it, then comment them out again.
# quantities = ["2", "1", "two", "3"]
# total = 0
# for q in quantities:
# total += int(q)
# print(total)

# Step 2: try/except: handle the error you expect
quantities = ["2", "1", "two", "3"]
total = 0
bad = []
for q in quantities:
    try:
        total += int(q)
    except ValueError:
        bad.append(q)
print(total, "bad values:", bad)


# Step 3: else and finally
def safe_price(text):
    try:
        value = float(text)
    except ValueError:
        print(f"Not a price: {text!r}")
        return None
    else:
        return round(value, 2)
    finally:
        pass # runs either way: close files, log, etc.

print(safe_price("3.40"), safe_price(" "))


# Step 4: Raise your own error with a clear message
# This step raises an error on purpose. Uncomment the lines to see it, then comment them out again.
# def margin_pct(price, cost):
#     if price <= 0:
#         raise ValueError(f"price must be positive, got {price}")
#     return round((price - cost) / price * 100, 1)
 
# print(margin_pct(3.40, 0.85))
# margin_pct(0, 0.85)

# Step 5: Real data: count good and bad rows in a file
import csv
bad = []
revenue = 0
with open("harbour_orders_sample.csv") as f:
    for row in csv.DictReader(f):
        try:
            revenue += int(row["quantity"]) * float(row["unit_price"])
        except ValueError:
            bad.append(row["order_id"])
print(round(revenue, 2), "skipped:", bad)

