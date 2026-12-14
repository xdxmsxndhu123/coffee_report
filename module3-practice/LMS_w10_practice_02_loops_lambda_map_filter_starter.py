"""
Week 10 · Practice 2: Rewrite three loops with lambda, map and filter, then decide which is clearer
Uptrail Data Career Programme · Module 3: Python & Version Control
STARTER FILE
Run in VS Code with your virtual environment active.
"""
# For each loop: rewrite it with map/filter/lambda AND as a list comprehension.
# Then write one comment line: which version would you want to review, and why?

# Step 1: Loop 1 (given): add VAT to every price. Rewrite with map + lambda,
# and as a comprehension.

# Map + Lambda version:
add_vat = lambda price: price * 1.2
prices_with_vat = list(map(add_vat, [10, 20, 30]))
print(prices_with_vat)

# Comprehension version:
prices_with_vat_comp = [price * 1.2 for price in [10, 20, 30]]
print(prices_with_vat_comp)

# Review: Comprehension version is clearer because it's simple and easy to read and executes in one line.

# Step 2: Loop 2: keep orders of £10 or more. Rewrite with filter + lambda,
# and as a comprehension.

orders = [5, 15, 25, 35]
filtered_orders = list(filter(lambda order: order >= 10, orders))
print(filtered_orders)

# Comprehension version:
filtered_orders_comp = [order for order in [5, 15, 25, 35] if order >= 10]
print(filtered_orders_comp)

# Review: Comprehension version is clearer because it's simple and easy to read and executes in one line.

# Step 3: Loop 3: sort stores by revenue, highest first. Use sorted with a
# lambda key.

sales = [ ("Leeds", 1000), ("Hull", 1500), ("York", 500)]
print(sorted(sales, key=lambda x: x[1], reverse=True))
print(max(sales, key=lambda x: x[1]))

# Review: The sorted version is clearer because it shows the entire sorted list, while max only shows the highest revenue store.