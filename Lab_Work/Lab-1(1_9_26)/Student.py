# task 2:- Sales Analysis

sales = [
    ("Rahul", "Laptop", {"quantity": 2, "price": 55000}),
    ("Priya", "Mobile", {"quantity": 3, "price": 25000}),
    ("Rahul", "Mouse", {"quantity": 5, "price": 800}),
    ("Amit", "Laptop", {"quantity": 1, "price": 55000})
]

# Total sales
lst1 = []
for name, product, q_price in sales:
    lst1.append(q_price["price"]*q_price["quantity"])
print(f"Total price: {sum(lst1)}")

# Sales by employee
for name, product, q_price in sales:
    total_price = 0
    total_price = q_price["price"] * q_price["quantity"]
    print(f"Employe:{name}: Sale: {total_price}")


#Sale by product
for name, product, q_price in sales:
    total_price = 0
    total_price = q_price["price"] * q_price["quantity"]
    print(f"Product:{product}: Sale: {total_price}")

# Best salesperson (assuming that whow sales the most product)
lsit1 = []
for name, product, q_price in sales:
    lsit1.append(q_price["quantity"])


for name, product, q_price in sales:
    if q_price["quantity"] == max(lsit1):
        print(f"Best sayles person: {name}")

#best selling product
lsit1 = []
for name, product, q_price in sales:
    lsit1.append(q_price["quantity"])



for name, product, q_price in sales:
    if q_price["quantity"] == max(lsit1):
        print(f"Best selling product: {product}")


#Total quantity sold
lst2 = []
for name, product, q_price in sales:
    lst2.append(q_price["quantity"])
print(f"Total quantity sold: {sum(lst2)}")

#Unique products
set3 = set()
for name, product, q_price in sales:
    set3.add(product)
print(f"Unique products: {set3}")

# Total sales
# Sales by employee
# Sales by product
# Best salesperson
# Best-selling product
# Total quantity sold
# Unique products