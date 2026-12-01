"""
Week 10 · Lesson 4: Scope, and why your variable is not what you think
Uptrail Data Career Programme · Module 3: Python & Version Control
STARTER FILE
Run in VS Code with your virtual environment active.
"""

# Step 1: Variables inside a function are local
def calculate():
    total = 100
    return total

total = 5
calculate()
print(total)


# Step 2: Reading a global works; relying on it is risky
vat_rate = 0.20
def add_vat(net):
    return net * (1 + vat_rate)

print(add_vat(10))
vat_rate = 0.05
print(add_vat(10))


# Step 3: Better: pass it in
def add_vat(net, rate=0.20):
    return round(net * (1 + rate), 2)

print(add_vat(10))
print(add_vat(10, rate=0.05))



# Step 4: Functions can change a list you pass in
def add_tax_line(lines):
    lines.append("VAT")
    return lines

receipt = ["Latte", "Muffin"]
new = add_tax_line(receipt)
print(receipt)

