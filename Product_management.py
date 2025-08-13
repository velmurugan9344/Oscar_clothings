import sqlite3
from tkinter import *
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox as msg

# Database setup
db_name = "customer.db"

def initialize_database():
    try:
        conn = sqlite3.connect(db_name)
        cursor = conn.cursor()
        cursor.execute('''CREATE TABLE IF NOT EXISTS products (
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            Name TEXT NOT NULL,
            Price REAL NOT NULL,
            Category TEXT NOT NULL,
            Stock INTEGER NOT NULL
        )''')
        conn.commit()
        conn.close()
    except Exception as e:
        msg.showerror("Database Error", f"Error initializing the database: {e}")

initialize_database()

# Tkinter GUI
window = Tk()
window.geometry("950x750")
window.title("Product Management Page")

icon = PhotoImage(file="images/icon.png")
window.iconphoto(False, icon)

img = PhotoImage(file="images/product.png")
bg_label = Label(window, image=img)
bg_label.place(x=0, y=60)

topframe = Frame(window, width=950, height=60, bg='black')
topframe.pack(side=TOP)
title = Label(topframe, text="Product Management Page", font=("arial", 25, "bold"), fg="white", bg="black")
title.place(x=300, y=5)

bigframe = Frame(window, width=790, height=624, bg='grey')
bigframe.place(x=0, y=63)

smallframe = tk.LabelFrame(bigframe, width=750, height=300, text="Add/Edit Form", font=("Arial", 15), bd=4, bg='grey', fg="white", relief=tk.SUNKEN)
smallframe.place(x=20, y=310)

current_product_id = None

def execute_query(query, params=()):
    try:
        conn = sqlite3.connect(db_name)
        cursor = conn.cursor()
        cursor.execute(query, params)
        conn.commit()
        conn.close()
    except Exception as e:
        msg.showerror("Database Error", f"Error executing query: {e}")

def fetch_all(query, params=()):
    try:
        conn = sqlite3.connect(db_name)
        cursor = conn.cursor()
        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()
        return rows
    except Exception as e:
        msg.showerror("Database Error", f"Error fetching data: {e}")
        return []

def show_details_form(product=None):
    global name_textbox, price_textbox, category_textbox, stock_textbox, current_product_id
    frame = Frame(smallframe, width=400, height=250, bd=4, bg="grey", relief=tk.SUNKEN)
    frame.place(x=320, y=6)

    Label(frame, text="Name:", font=("arial", 13, "bold"), fg="black").place(x=73, y=20)
    name_textbox = Entry(frame, width=23, bd=3, font=("arial", 13, "bold"))
    name_textbox.place(x=140, y=20)

    Label(frame, text="Price:", font=("arial", 13, "bold"), fg="black").place(x=77, y=60)
    price_textbox = Entry(frame, width=23, bd=3, font=("arial", 13, "bold"))
    price_textbox.place(x=140, y=60)

    Label(frame, text="Category:", font=("arial", 13, "bold"), fg="black").place(x=45, y=100)
    category_textbox = Entry(frame, width=23, bd=3, font=("arial", 13, "bold"))
    category_textbox.place(x=140, y=100)

    Label(frame, text="Stock:", font=("arial", 13, "bold"), fg="black").place(x=74, y=140)
    stock_textbox = Entry(frame, width=23, bd=3, font=("arial", 13, "bold"))
    stock_textbox.place(x=140, y=140)

    Button(frame, text="Save", width=10, font=("arial", 13, "bold"), bg="skyblue", command=save).place(x=200, y=190)

    if product:
        name_textbox.insert(0, product[1])
        price_textbox.insert(0, product[2])
        category_textbox.insert(0, product[3])
        stock_textbox.insert(0, product[4])
        global current_product_id
        current_product_id = product[0]
    else:
        clear_details_form()
        current_product_id = None

def add():
    show_details_form()

def save():
    name = name_textbox.get()
    price = price_textbox.get()
    category = category_textbox.get()
    stock = stock_textbox.get()

    if not name or not price or not category or not stock:
        msg.showwarning("Input Error", "All fields are required.")
        return

    try:
        price = float(price)
        stock = int(stock)
    except ValueError:
        msg.showwarning("Input Error", "Price must be a number and stock must be an integer.")
        return

    if current_product_id:
        query = "UPDATE products SET Name=?, Price=?, Category=?, Stock=? WHERE ID=?"
        params = (name, price, category, stock, current_product_id)
    else:
        query = "INSERT INTO products (Name, Price, Category, Stock) VALUES (?, ?, ?, ?)"
        params = (name, price, category, stock)

    execute_query(query, params)
    update_treeview()
    clear_details_form()

def edit():
    selected_item = tv.selection()
    if not selected_item:
        msg.showwarning("Edit Product", "Please select a product to edit.")
        return

    product_id = tv.item(selected_item)["values"][0]
    query = "SELECT * FROM products WHERE ID=?"
    product = fetch_all(query, (product_id,))
    if product:
        show_details_form(product[0])

def delete():
    selected_item = tv.selection()
    if not selected_item:
        msg.showwarning("Delete Product", "Please select a product to delete.")
        return

    product_id = tv.item(selected_item)["values"][0]
    query = "DELETE FROM products WHERE ID=?"
    execute_query(query, (product_id,))
    update_treeview()

def clear_details_form():
    name_textbox.delete(0, tk.END)
    price_textbox.delete(0, tk.END)
    category_textbox.delete(0, tk.END)
    stock_textbox.delete(0, tk.END)

def update_treeview():
    for item in tv.get_children():
        tv.delete(item)

    products = fetch_all("SELECT * FROM products")
    for product in products:
        tv.insert("", tk.END, values=product)

# Buttons
Button(smallframe, width=15, text="ADD Product", font=("arial", 15, "bold"), fg="Black", bg="#0fb822", bd=5, command=add).place(x=40, y=30)
Button(smallframe, width=15, text="Edit Product", font=("arial", 15, "bold"), fg="Black", bg="#818a82", bd=5, command=edit).place(x=40, y=105)
Button(smallframe, width=15, text="Delete Product", font=("arial", 15, "bold"), fg="Black", bg="#304bc7", bd=5, command=delete).place(x=40, y=180)

downframe = Frame(window, width=950, height=60, bg='black')
downframe.pack(side=BOTTOM)

def nxt():
    window.destroy()
    import Inventory_management

def back():
    window.destroy()
    import main

Button(downframe, text='<< Back', font=("arial", 13, "bold"), bd=4, fg="white", bg="black", command=back).place(x=700, y=10)
Button(downframe, text="Next >>", font=("arial", 13, "bold"), bd=4, fg="white", bg="black", command=nxt).place(x=830, y=10)

details_frame = tk.LabelFrame(bigframe, width=750, height=300, text="Product Details", font=("Arial", 15), bg="grey", fg="white", bd=4, relief=tk.SUNKEN)
details_frame.place(x=20, y=3)

# Tree view
tv = ttk.Treeview(details_frame, columns=("ID", "Name", "Price", "Category", "Stock"), show='headings', height=11)
tv.heading("ID", text="ID")
tv.heading("Name", text="Name")
tv.heading("Price", text="Price")
tv.heading("Category", text="Category")
tv.heading("Stock", text="Stock")
tv.column('#0', width=0, stretch=NO)
tv.column('#1', width=50)
tv.column('#2', width=200)
tv.column('#3', width=150)
tv.column('#4', width=170)
tv.column('#5', width=150)
tv.place(x=10, y=10)

update_treeview()
window.mainloop()
