"""
Week 10 · Lesson 9: AI-assisted coding: GitHub Copilot and AI assistants
Uptrail Data Career Programme · Module 3: Python & Version Control
STARTER FILE
Run in VS Code with your virtual environment active.
"""

# Step 1: A comment that becomes code: the prompt is the comment
# Return the top n products by revenue from a dict {product: revenue},
# as a list of (product, revenue) tuples, highest first.
def top_products(revenue_by_product, n=3):
    return sorted(revenue_by_product.items(), key=lambda x: x[1], reverse=True)[:n]

print(top_products({"Latte": 812.0, "Tea": 210.5, "Sandwich": 640.2, "Muffin": 155.0}))


# Step 2: Ask chat to explain code you didn't write
totals = {}
for s, v in [("Leeds", 3.4), ("York", 2.2), ("Leeds", 5.5)]:
    totals[s] = totals.get(s, 0) + v
print(totals)

