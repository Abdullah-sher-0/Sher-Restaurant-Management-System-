# PF Project - Restaurant System with GUI + Logo
#  All Libraries 
import os
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

# ------------------ CONSTANTS ------------------
TAXRATE = 0.10  # 10% Tax Rate

# ------------------ STOCK DATA ------------------
stock = {
    "rice": 10, "chicken": 10, "biryani masala": 10, "potatoes": 10,
    "tomatoes": 10, "beef": 10, "green chilies": 10, "garlic": 10,
    "ginger": 10, "beef mince": 10, "onions": 10, "spices": 10,
    "nihari masala": 10, "lemon": 10, "flour": 10, "wheat": 10,
    "lentils": 10, "fried onions": 10, "yogurt": 10, "tikka masala": 10,
    "carrots": 10, "milk": 10, "sugar": 10, "ghee": 10, "nuts": 10, "water": 10,
    "cornflour": 10, "suger": 10, "natural flavor": 10, "food color": 10, "preservative": 10,
    "eggs": 10, "baking powder": 10, "cream": 10, "bread": 10, "sauce": 10
}

# ------------------ MENU DATA ------------------
menu = [
    {"name": "Chicken Biryani", "category": "Main Course", "price": 320,
     "ingredients": ["rice", "chicken", "biryani masala", "potatoes", "tomatoes"]},

    {"name": "Beef Karahi", "category": "Main Course", "price": 450,
     "ingredients": ["beef", "tomatoes", "green chilies", "garlic", "ginger"]},

    {"name": "Chapli Kabab", "category": "Appetizer", "price": 180,
     "ingredients": ["beef mince", "onions", "tomatoes", "green chilies", "spices"]},

    {"name": "Nihari", "category": "Main Course", "price": 350,
     "ingredients": ["beef", "nihari masala", "ginger", "lemon", "flour"]},

    {"name": "Haleem", "category": "Main Course", "price": 200,
     "ingredients": ["wheat", "lentils", "beef", "fried onions", "spices"]},

    {"name": "Chicken Tikka", "category": "BBQ", "price": 260,
     "ingredients": ["chicken", "yogurt", "tikka masala", "lemon"]},

    {"name": "Gajar Ka Halwa", "category": "Dessert", "price": 160,
     "ingredients": ["carrots", "milk", "sugar", "ghee", "nuts"]},

    {"name": "Lassi", "category": "Beverage", "price": 80,
     "ingredients": ["yogurt", "sugar", "water"]},

    {"name": "Custard", "category": "Dessert", "price": 200,
     "ingredients": ["cornflour", "suger", "natural flavor"]},

    {"name": "Three Milk Cake", "category": "Dessert", "price": 2500,
     "ingredients": ["flour", "eggs", "suger", "baking powder"]},

    {"name": "Chicken Platter", "category": "Main Course", "price": 300,
     "ingredients": ["bread", "chicken", "sauce"]}
]

orders_today = []

# ---------------- FILE HANDLING ----------------
ORDERS_FILE = "orders.txt"

def save_order_to_file(order):
    with open(ORDERS_FILE, "a") as f:
        f.write(f"Table: {order['table']}\n")
        for item in order["items"]:
            f.write(f"{item[0]} x {item[1]} = Rs {item[2]}\n")
        f.write(f"Subtotal: Rs {order['total']}\n")
        f.write(f"Tax: Rs {order['tax']}\n")
        f.write(f"Total: Rs {order['total'] + order['tax']}\n")
        f.write("-" * 40 + "\n")

def load_previous_orders():
    if os.path.exists(ORDERS_FILE):
        messagebox.showinfo("Orders Loaded", "Previous orders restored successfully.")

# ---------------- MESSAGEBOX CENTER ----------------
def show_messagebox_center(title, message, type="info"):
    if type == "info":
        messagebox.showinfo(title, message)
    elif type == "warning":
        messagebox.showwarning(title, message)
    elif type == "error":
        messagebox.showerror(title, message)

# ---------------- DISH FUNCTIONS ----------------
def addNewDish_GUI():
    try:
        menu.append({
            "name": entry_name.get(),
            "category": entry_category.get(),
            "price": float(entry_price.get()),
            "ingredients": entry_ing.get().split(",")
        })
        show_messagebox_center("Added", "Dish added successfully.")
    except:
        show_messagebox_center("Error", "Invalid input.", "error")

def updateDish_GUI():
    for d in menu:
        if d["name"].lower() == entry_name.get().lower():
            if entry_price.get():
                d["price"] = float(entry_price.get())
            if entry_ing.get():
                d["ingredients"] = entry_ing.get().split(",")
            show_messagebox_center("Updated", "Dish updated successfully.")
            return
    show_messagebox_center("Error", "Dish not found.", "error")

def searchDish_GUI():
    result = ""
    for d in menu:
        if entry_name.get().lower() in d["name"].lower():
            result += f"{d['name']} | Rs {d['price']}\n"
    show_messagebox_center("Result", result if result else "No dish found.")

def removeDish_GUI():
    for d in menu:
        if d["name"].lower() == entry_name.get().lower():
            menu.remove(d)
            show_messagebox_center("Removed", "Dish removed.")
            return
    show_messagebox_center("Error", "Dish not found.", "error")

def applySeasonalDiscount_GUI():
    for d in menu:
        if d["category"].lower() == "dessert":
            d["price"] *= 0.9
    show_messagebox_center("Discount", "10% OFF on Desserts Applied.")

def takeOrder_GUI():
    order = {"table": entry_table.get(), "items": [], "total": 0, "tax": 0}
    try:
        for i in entry_order.get().split(","):
            dish, qty = i.split(":")
            qty = int(qty)
            for d in menu:
                if d["name"].lower() == dish.strip().lower():
                    total = d["price"] * qty
                    order["items"].append([dish, qty, total])
                    order["total"] += total
                    for ing in d["ingredients"]:
                        if ing in stock:
                            stock[ing] -= qty
        order["tax"] = order["total"] * TAXRATE
        save_order_to_file(order)
        show_messagebox_center("Bill",
                               f"Total: Rs {order['total']}\nTax: Rs {order['tax']}\nGrand Total: Rs {order['total'] + order['tax']}")
    except:
        show_messagebox_center("Error", "Invalid Order Format", "error")

# ---------------- GUI ----------------
root = tk.Tk()
root.title("SHER Restaurant")
root.geometry("550x750")
load_previous_orders()

tk.Label(root, text="SHER Restaurant", font=("Times New Roman", 30, "bold")).pack()

frame = tk.Frame(root)
frame.pack()

entry_name = tk.Entry(frame)
entry_category = tk.Entry(frame)
entry_price = tk.Entry(frame)
entry_ing = tk.Entry(frame)

entry_name.grid(row=0, column=1)
entry_category.grid(row=1, column=1)
entry_price.grid(row=2, column=1)
entry_ing.grid(row=3, column=1)

tk.Label(frame, text="Dish Name").grid(row=0, column=0)
tk.Label(frame, text="Category").grid(row=1, column=0)
tk.Label(frame, text="Price").grid(row=2, column=0)
tk.Label(frame, text="Ingredients").grid(row=3, column=0)

tk.Button(root, text="Add Dish", command=addNewDish_GUI).pack()
tk.Button(root, text="Update Dish", command=updateDish_GUI).pack()
tk.Button(root, text="Search Dish", command=searchDish_GUI).pack()
tk.Button(root, text="Remove Dish", command=removeDish_GUI).pack()
tk.Button(root, text="Apply Discount", command=applySeasonalDiscount_GUI).pack()

entry_table = tk.Entry(root)
entry_table.pack()
entry_order = tk.Entry(root)
entry_order.pack()

tk.Button(root, text="Take Order", command=takeOrder_GUI).pack()

root.mainloop()
