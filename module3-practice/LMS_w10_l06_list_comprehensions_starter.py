"""
Week 10 · Lesson 6: List comprehensions and cleaner code
Uptrail Data Career Programme · Module 3: Python & Version Control
STARTER FILE
Run in VS Code with your virtual environment active.
"""

# Step 1: Add a condition to filter
orders = [6.80, 3.40, 12.20, 4.80, 15.60] # List of order amounts
large = [x for x in orders if x >= 10] # List of large orders
print(large) # [12.2, 15.6]


# Step 2: Transform and filter at once
products = [" latte", "TEA ", " muffin", ""] # List of products with whitespace and empty strings
clean = [p.strip().title() for p in products if p.strip()] # List of cleaned products
print(clean) #['Latte', 'Tea', 'Muffin']


# Step 3: Dictionary comprehensions
prices = {"Latte": 3.40, "Tea": 2.20, "Sandwich": 5.50} # Dictionary of product prices
with_vat = {name: round(p * 1.2, 2) for name, p in prices.items()} # Dictionary of prices with VAT added
premium = {n: p for n, p in prices.items() if p >= 5} # Dictionary of premium products
print(with_vat)
print(premium)


# Step 4: Clean and filter a list of cities
cities = [' leeds', 'YORK', '', 'hull ', ' '] # List of cities with whitespace and empty strings
clean_cities = [city.strip().title() for city in cities if city.strip()] # List of cleaned city names
print(clean_cities) # ['Leeds', 'York', 'Hull']
