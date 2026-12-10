"""
Week 10 · Lesson 12: Reviewing and verifying AI-written code before you trust it
Uptrail Data Career Programme · Module 3: Python & Version Control
STARTER FILE
Run in VS Code with your virtual environment active.
"""

# Step 1: Quick checks with assert
def avg_order_value(lines):
    orders = {o for o, _ in lines}
    return sum(v for _, v in lines) / len(orders)

assert round(avg_order_value([(1, 3.4), (1, 2.8), (2, 5.5)]), 2) == 5.85
assert avg_order_value([(7, 10.0)]) == 10.0
print("All checks passed")

