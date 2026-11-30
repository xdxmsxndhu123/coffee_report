"""
Week 10 · Lesson 1: Conditional statements: if, elif and else
Uptrail Data Career Programme · Module 3: Python & Version Control
STARTER FILE
Run in VS Code with your virtual environment active.
"""

# Step 1: Comparisons give True or False
order_total = 12.40
print(order_total > 10)  # True
print(order_total == 12.40)  # True
print("Leeds" != "York")  # True


# Step 2: if: run code only when a condition is true
order_total = 12.40
if order_total > 10:
    print("Large order")
print("Done")  # this line runs regardless of the if condition


# Step 3: if, elif, else: choose one of several paths
order_total = 12.40
if order_total >= 15:
    band = "High"
elif order_total >= 7:
    band = "Medium"
else:
    band = "Low"
print(band)


# Step 4: and, or, not
store = "Leeds"
payment = "App"
if store == "Leeds" and payment == "App":
    print("Leeds app order")
if payment == "Cash" or payment == "Card":
    print("Paid at the till")
else:
    print("Not paid at the till")
if not store == "York":
    print("Not York")


# Step 5: in: a neater 'or'
payment = "Contactless"
if payment in ("Card", "Contactless",
"App"):
    print("Card payment")


# Step 6: Classify a customer
orders = 16
last_order_days = 40
if orders >= 15 and last_order_days <= 30:
    status = "Loyal regular"
elif orders >= 15:
    status = "Lapsing regular"
elif last_order_days <= 30:
    status = "Active"
else:
    status = "Lapsed"
print(status)