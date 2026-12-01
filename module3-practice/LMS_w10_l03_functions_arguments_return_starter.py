"""
Week 10 · Lesson 3: Functions, arguments and return values
Uptrail Data Career Programme · Module 3: Python & Version Control
STARTER FILE
Run in VS Code with your virtual environment active.
"""

# Step 1: def: define a function
def line_revenue(quantity, unit_price):
    return quantity * unit_price

print(line_revenue(2, 3.40))
print(line_revenue(3, 2.20))


# Step 2: Default and keyword arguments
def line_revenue(quantity, unit_price, discount=0):
    return round(quantity * unit_price * (1 - discount), 2)

print(line_revenue(2, 3.40))
print(line_revenue(2, 3.40, discount=0.10))


# Step 3: A docstring says what it does
def margin_pct(price, cost):
    """Gross margin as a percentage of price, to 1 dp."""
    return round((price - cost) / price * 100, 1)

print(margin_pct(3.40, 0.85))
help(margin_pct)


# Step 4: Functions that use other functions
def line_revenue(qty, price, discount=0):
    return qty * price * (1 - discount)

def order_total(lines):
    """lines: list of (qty, price, discount) tuples."""
    return round(sum(line_revenue(q, p, d) for q, p, d in lines), 2)

print(order_total([(2, 3.40, 0), (1, 2.80, 0.10)]))


# Step 5: Write a band_order function
def band_order(total):
    """Returns a band for the order total: High, Medium or Low."""
    if total >= 15:
        return "High"
    if total >= 7:
        return "Medium"
    return "Low"

print([band_order(t) for t in [21.6, 7.2, 3.4]])