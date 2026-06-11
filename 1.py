import json
import os

products = [
    {"id": 1, "name": "Birthday Card", "price": 2.99, "stock": 10},
    {"id": 2, "name": "Wedding Card",  "price": 4.99, "stock": 5},
    {"id": 3, "name": "Holiday Card",  "price": 1.99, "stock": 20},
]
next_id = 4
orders = []

def view():
    print("\n--- Products ---")
    for p in products:
        print(f"ID:{p['id']}  {p['name']}  Rs.{p['price']}  Stock:{p['stock']}")

def add():
    global next_id
    name  = input("Name: ")
    price = float(input("Price: "))
    stock = int(input("Stock: "))
    products.append({"id": next_id, "name": name, "price": price, "stock": stock})
    next_id += 1
    print("Added!")

def update():
    view()
    pid = int(input("Enter ID to update: "))
    for p in products:
        if p["id"] == pid:
            p["name"]  = input(f"New name ({p['name']}): ") or p["name"]
            p["price"] = float(input(f"New price ({p['price']}): ") or p["price"])
            p["stock"] = int(input(f"New stock ({p['stock']}): ") or p["stock"])
            print("Updated!")
            return
    print("Not found!")

def delete():
    view()
    pid = int(input("Enter ID to delete: "))
    for p in products:
        if p["id"] == pid:
            products.remove(p)
            print("Deleted!")
            return
    print("Not found!")

def buy():
    view()
    pid = int(input("Enter ID to buy: "))
    qty = int(input("Quantity: "))
    for p in products:
        if p["id"] == pid:
            if p["stock"] >= qty:
                p["stock"] -= qty
                total = p["price"] * qty
                orders.append({"name": p["name"], "qty": qty, "total": total})
                print(f"Bought! Total: Rs.{total:.2f}")
            else:
                print("Not enough stock!")
            return
    print("Not found!")

while True:
    print("\n=== eCard Store ===")
    print("1. View")
    print("2. Add")
    print("3. Update")
    print("4. Delete")
    print("5. Buy")
    print("0. Exit")
    choice = input("Choose: ")
    if   choice == "1": view()
    elif choice == "2": add()
    elif choice == "3": update()
    elif choice == "4": delete()
    elif choice == "5": buy()
    elif choice == "0": break