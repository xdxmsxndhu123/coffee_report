"""
Week 9 · Practice 1: 15 Python syntax exercises (commit after each one)
Uptrail Data Career Programme · Module 3: Python & Version Control
STARTER FILE
Run in VS Code with your virtual environment active.
"""
# HOW TO WORK: write each answer under its step, run it, check it matches the solution,
# then commit: git add . && git commit -m "Exercise N: <what it does>"

# Step 1: Store 'Harbour Coffee' in a variable called company and print it.
company = 'Harbour Coffee'
print(company)


# Step 2: A latte costs 3.40 and 37 were sold. Calculate and print the
# revenue, rounded to 2 dp.
latte_price = 3.40
latte_sales = 37
revenue = latte_price * latte_sales
print(f"Revenue: £{revenue:.2f}")


# Step 3: Print the type of 37, 3.40, 'Leeds' and False.
print(type(37))
print(type(3.40))
print(type('Leeds'))
print(type(False))


# Step 4: 26 cups need packing into boxes of 6. Print the number of full boxes
# and the cups left over.
cups = 26
boxes = cups // 6
leftover_cups = cups % 6
print(f"Full boxes: {boxes}, Cups left over: {leftover_cups}")


# Step 5: Convert the text '12' to a number and add 8.
twelve_str = '12'
twelve_num = int(twelve_str)
result = twelve_num + 8
print(result)

# Step 6: Tidy '  hELLO   leeds ' into 'Hello Leeds'.
untidy = '  hELLO   leeds '
tidy = ' '.join(untidy.split()).title()
print(tidy)


# Step 7: From the code 'HC-YRK-0193', print the store code (YRK) and the
# number (0193).
code = 'HC-YRK-0193'
store_code = code.split('-')[1]
number = code.split('-')[2]
print(f"Store code: {store_code}, Number: {number}")


# Step 8: Print 'Revenue: £7,688.04' from revenue = 7688.042 using an
# f-string.
revenue = 7688.042
print(f"Revenue: £{revenue:,.2f}")


# Step 9: Split 'Latte,Tea,Muffin' into a list and print how many items it
# has.
hot_drinks = 'Latte,Tea,Muffin'
items_list = hot_drinks.split(',')
print(f"Number of items: {len(items_list)}")


# Step 10: Create a list of the five store cities, add 'Harrogate', and print
# the list sorted A–Z.
cities = ['Leeds', 'York', 'Hull', 'Bradford', 'Sheffield']
cities.append('Harrogate')
cities.sort()
print(cities)


# Step 11: For orders = [12.4, 3.4, 8.8, 5.5, 6.8], print the total, the
# average (2 dp) and the largest.
orders = [12.4, 3.4, 8.8, 5.5, 6.8]
total = sum(orders)
average = total / len(orders)
largest = max(orders)
print(f"Total: {total:.2f}, Average: {average:.2f}, Largest: {largest:.2f}")


# Step 12: Print the top 2 orders from the same list, largest first.
orders_sorted = sorted(orders, reverse=True)
top_2_orders = orders_sorted[:2]
print(f"Top 2 orders: {top_2_orders}")


# Step 13: How many unique cities are in
# ['Leeds','York','Leeds','Hull','York']?
cities_list = ['Leeds', 'York', 'Leeds', 'Hull', 'York']
unique_cities = set(cities_list)
print(f"Number of unique cities: {len(unique_cities)}")


# Step 14: Customers in March {'C1','C2','C3'} and April {'C2','C3','C4'}:
# print who came back, and who was new in April.
march_customers = {'C1', 'C2', 'C3'}
april_customers = {'C2', 'C3', 'C4'}
came_back = march_customers.intersection(april_customers)
new_in_april = april_customers.difference(march_customers)
print(f"Came back: {came_back}, New in April: {new_in_april}")


# Step 15: Make a price dictionary for Latte 3.40 and Tea 2.20. Add Mocha
# 3.70, then print Mocha's price and the price of 'Matcha' (or 'Not on menu').
dict_prices = {'Latte': 3.40, 'Tea': 2.20}
dict_prices['Mocha'] = 3.70
mocha_price = dict_prices.get('Mocha')
matcha_price = dict_prices.get('Matcha', 'Not on menu')
print(f"Mocha price: £{mocha_price:.2f}, Matcha price: {matcha_price}")

