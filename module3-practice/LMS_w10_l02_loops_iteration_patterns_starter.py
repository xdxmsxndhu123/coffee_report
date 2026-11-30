"""
Week 10 · Lesson 2: Loops and iteration patterns
Uptrail Data Career Programme · Module 3: Python & Version Control
STARTER FILE
Run in VS Code with your virtual environment active.
"""

# Step 1: for: do something with every item
stores = ["Leeds", "York", "Hull"]
for store in stores:
    print(f"Report for {store}")


# Step 2: Pattern 1: accumulate a total
order_total = [6.80, 3.40, 12.20, 4.80, 9.10]
total = 0
for order in order_total:
    total += order
print(round(total, 2))  # round to 2 decimal places



# Step 3: Pattern 2: count and filter
order_totals = [6.80, 3.40, 12.20, 4.80, 9.10, 15.60]
large = []
for amount in order_totals:
    if amount >= 10:
        large.append(amount)
print(len(large), large)  # count of large orders


# Step 4: Pattern 3: group totals in a dictionary
orders = [("Leeds", 6.80), ("York", 3.40), ("Leeds", 12.20), ("Hull", 4.80), ("York",9.10)]
by_store = {}
for store, amount in orders:
    by_store[store] = by_store.get(store, 0) + amount
print(by_store)


# Step 5: range, enumerate and zip
for week in range(1, 4):
    print("Week", week)
for i, store in enumerate(["Leeds", "York"], start=1):
    print(i, store)
for store, rev in zip(["Leeds", "York"], [10914, 7786]):
    print(store, rev)


# Step 6: while, break and continue
stock = 5
while stock > 0:
    stock -= 2
    print("Sold 2, left:", stock)

for amount in [6.8, -1.0, 3.4, 99999]:
    if amount < 0:
        continue # skip bad value
    if amount > 1000:
        break # stop: something is very wrong
    print("OK", amount)


# Step 7: Count orders per payment method
payment_methods = ["card", "cash", "card", "card", "cash"]
count = {}
for method in payment_methods:
    count[method] = count.get(method, 0) + 1
print(count)
