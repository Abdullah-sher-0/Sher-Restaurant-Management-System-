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

# Save order to file
def save_order_to_file(order):
    with open(ORDERS_FILE, "a") as f:
        f.write(f"Table: {order['table']}\n")
        f.write("Items:\n")
        for item in order["items"]:
            f.write(f"  {item[0]} x {item[1]} = Rs {item[2]}\n")
        f.write(f"Subtotal: {order['total']}\n")
        f.write(f"Tax: {order['tax']}\n")
        f.write(f"Total: {order['total'] + order['tax']}\n")
        f.write("-" * 40 + "\n")

# Load previous orders (if file exists)
def load_previous_orders():
    if not os.path.exists(ORDERS_FILE):
        return

    with open(ORDERS_FILE, "r") as f:
        data = f.read().strip()

    if data:
        show_messagebox_center("Orders Loaded",
                               "Previous saved orders restored successfully.")

# ---------------- MESSAGEBOX CENTER FUNCTION ----------------
def show_messagebox_center(title, message, type="info"):
    root.update_idletasks()

    x = root.winfo_x()
    y = root.winfo_y()
    w = root.winfo_width()
    h = root.winfo_height()

    box_x = x + w // 2
    box_y = y + h // 2

    temp = tk.Toplevel(root)
    temp.geometry(f"+{box_x}+{box_y}")
    temp.overrideredirect(1)
    temp.withdraw()

    if type == "info":
        messagebox.showinfo(title, message, parent=temp)
    elif type == "warning":
        messagebox.showwarning(title, message, parent=temp)
    elif type == "error":
        messagebox.showerror(title, message, parent=temp)

    temp.destroy()

# -------------------------------------------------
# FUNCTIONS IS now Began 
# -------------------------------------------------

def addNewDish_GUI():
    name = entry_name.get()
    category = entry_category.get()
    price = entry_price.get()
    ingredients = entry_ing.get().split(",")

    if not name or not category or not price:
        show_messagebox_center("Error", "All fields required.", "error")
        return

    try:
        price = float(price)
    except:
        show_messagebox_center("Error", "Price must be a number.", "error")
        return

    newDish = {
        "name": name,
        "category": category,
        "price": price,
        "ingredients": [x.strip() for x in ingredients]
    }

    menu.append(newDish)
    show_messagebox_center("Added", f"{name} added successfully.")

def updateDish_GUI():
    name = entry_name.get().strip()

    for dish in menu:
        if dish["name"].lower() == name.lower():

            new_price = entry_price.get().strip()
            new_ing = entry_ing.get().strip()

            if new_price:
                try:
                    dish["price"] = float(new_price)
                except:
                    show_messagebox_center("Error", "Invalid price!", "error")
                    return

            if new_ing:
                dish["ingredients"] = [x.strip() for x in new_ing.split(",")]

            show_messagebox_center("Updated",
                                   f"{name} updated successfully.\n Abdullah_Sher Team update the Dish.")
            return

    show_messagebox_center("Not Found", f"{name} not found!", "error")

def searchDish_GUI():
    keyword = entry_name.get().strip().lower()
    result = ""

    for d in menu:
        if keyword in d["name"].lower() or keyword in d["category"].lower():
            result += f"{d['name']} | {d['category']} | Rs {d['price']}\n"

    if not result:
        show_messagebox_center("Search", "No dish found.")
    else:
        show_messagebox_center("Search Result", result)

def removeDish_GUI():
    name = entry_name.get().strip()

    for d in menu:
        if d["name"].lower() == name.lower():
            menu.remove(d)
            show_messagebox_center("Removed",
                                   f"{name} removed.\nAbdullah_Sher Team Removed the Dish fOR Customer Request.")
            return

    show_messagebox_center("Not Found", f"{name} not found.", "error")

def checkLowStock_GUI():
    warnings = ""

    for dish in menu:
        for ing in dish["ingredients"]:
            if ing in stock and stock[ing] < 5:
                warnings += f"⚠ {dish['name']} is low on {ing} ({stock[ing]} left)\n"

    if warnings:
        show_messagebox_center("Low Stock Alerts", warnings, "warning")
    else:
        show_messagebox_center("Stock OK", "All items are in good quantity.")

def applySeasonalDiscount_GUI():
    for d in menu:
        if d["category"].lower() == "dessert":
            d["price"] *= 0.90  # 10% Off

    show_messagebox_center("Discount Applied",
                           "10% OFF on all Desserts.\nfor December Month enjoyed seasonal discount!")

def buyOneGetOne(order):
    for item in order["items"]:
        dish_name, qty, price = item

        for d in menu:
            if d["name"].lower() == dish_name.lower():

                if d["category"].lower() == "appetizer" and qty >= 1:
                    item[1] += 1  # 1 Free item

                break

def takeOrder_GUI():
    table = entry_table.get()
    order_text = entry_order.get()

    if not table or not order_text:
        show_messagebox_center("Error", "Enter table number & order.", "error")
        return

    order = {"table": table, "items": [], "tax": 0, "total": 0}
    subtotal = 0

    try:
        items = order_text.split(",")
        for item in items:
            dish, qty = item.split(":")
            qty = int(qty.strip())
            dish = dish.strip()

            found = False
            for d in menu:
                if d["name"].lower() == dish.lower():
                    price = d["price"]
                    subtotal += price * qty
                    order["items"].append([dish, qty, price])

                    buyOneGetOne(order)

                    for ing in d["ingredients"]:
                        if ing in stock:
                            stock[ing] -= 1

                    found = True
                    break

            if not found:
                show_messagebox_center("Error", f"Dish '{dish}' not found.", "error")
                return

    except:
        show_messagebox_center("Error", "Order format must be Dish:Qty", "error")
        return

    tax = subtotal * TAXRATE
    order["tax"] = round(tax, 2)
    order["total"] = round(subtotal, 2)
    orders_today.append(order)

    # 🔥 FILE HANDLING — SAVE ORDER
    save_order_to_file(order)

    bill_text = "------ BILL ------\n"
    bill_text += f"Table: {table}\n\n"

    for item in order["items"]:
        bill_text += f"{item[0]} x {item[1]} = Rs {item[2]}\n"

    bill_text += f"\nSubtotal: Rs {order['total']}\n"
    bill_text += f"Tax (10%): Rs {order['tax']}\n"
    bill_text += f"Total: Rs {order['total'] + order['tax']}"

    show_messagebox_center("Bill", bill_text)

def salesReport_GUI():
    if not orders_today:
        show_messagebox_center("Report", "No sales recorded today.")
        return

    total_rev = 0
    count = {}

    for order in orders_today:
        total_rev += order["total"] + order["tax"]
        for item in order["items"]:
            dish = item[0]
            qty = item[1]
            count[dish] = count.get(dish, 0) + qty

    best = max(count, key=count.get)
    worst = min(count, key=count.get)

    report = (
        f"Total Revenue: Rs {total_rev}\n"
        f"Best-selling Dish: {best}\n"
        f"Least Popular Dish: {worst}"
    )

    show_messagebox_center("Sales Report", report)

def inventoryReport_GUI():
    report = ""

    for ing, qty in stock.items():
        status = "LOW!" if qty < 5 else "OK"
        report += f"{ing}: {qty} ({status})\n"

    show_messagebox_center("Inventory Report", report)

# -------------------------------------------------
# GUI WINDOW
# -------------------------------------------------

root = tk.Tk()
root.title("Restaurant System")
root.geometry("550x750")
root.config(bg="white")

# Load saved orders at startup
load_previous_orders()

# ------------------ LOGO OF Sher ------------------
try:
    logo_img = Image.open("sher_logo.png")
    logo_img = logo_img.resize((180, 180))
    logo = ImageTk.PhotoImage(logo_img)
    tk.Label(root, image=logo, bg="white").pack(pady=5)
except:
    tk.Label(root, text="[Logo Missing]", font=("Arial", 16), bg="white").pack()

tk.Label(root, text="SHER Restaurant",
         font=("Times New Roman", 32, "bold"),
         bg="white").pack()

# ------------------ Frame of GUI interface------------------
frame = tk.Frame(root, bg="white")
frame.pack(pady=10)


tk.Label(frame, text="Dish Name", font=("Arial", 12), bg="white").grid(row=0, column=0, sticky="w")
entry_name = tk.Entry(frame, width=30)
entry_name.grid(row=0, column=1)

tk.Label(frame, text="Category", font=("Arial", 12), bg="white").grid(row=1, column=0, sticky="w")
entry_category = tk.Entry(frame, width=30)
entry_category.grid(row=1, column=1)

tk.Label(frame, text="Price", font=("Arial", 12), bg="white").grid(row=2, column=0, sticky="w")
entry_price = tk.Entry(frame, width=30)
entry_price.grid(row=2, column=1)

tk.Label(frame, text="Ingredients (comma-separated)", font=("Arial", 12), bg="white").grid(row=3, column=0, sticky="w")
entry_ing = tk.Entry(frame, width=30)
entry_ing.grid(row=3, column=1)

# Buttons
# ---------------- Buttons of GUI  ----------------
button_frame = tk.Frame(root, bg="white")
button_frame.pack(pady=10)

tk.Button(button_frame, text="Add Dish", width=15, command=addNewDish_GUI).grid(row=0, column=0, padx=5)
tk.Button(button_frame, text="Update Dish", width=15, command=updateDish_GUI).grid(row=0, column=1, padx=5)
tk.Button(button_frame, text="Search Dish", width=15, command=searchDish_GUI).grid(row=0, column=2, padx=5)
tk.Button(button_frame, text="Remove Dish", width=15, command=removeDish_GUI).grid(row=0, column=3, padx=5)
tk.Button(button_frame, text="Low Stock", width=15, command=checkLowStock_GUI).grid(row=0, column=4, padx=5)
tk.Button(button_frame, text="Discount", width=15, command=applySeasonalDiscount_GUI).grid(row=0, column=5, padx=5)


# ---------------- ORDER SECTION ----------------
tk.Label(root, text="Table No", font=("Arial", 12), bg="white").pack()
entry_table = tk.Entry(root, width=30)
entry_table.pack()

tk.Label(root, text="Order (Dish:Qty, Dish:Qty)", font=("Arial", 12), bg="white").pack()
entry_order = tk.Entry(root, width=40)
entry_order.pack(pady=5)

tk.Button(root, text="Take Order", width=20, command=takeOrder_GUI).pack(pady=5)
tk.Button(root, text="Sales Report", width=20, command=salesReport_GUI).pack(pady=5)
tk.Button(root, text="Inventory Report", width=20, command=inventoryReport_GUI).pack(pady=5)
tk.Button(root, text="View Menu", width=20,
          command=lambda: show_messagebox_center("Menu",
                                                 "\n".join([f"{d['name']} - Rs {d['price']}" for d in menu]))).pack(pady=5)

root.mainloop()
