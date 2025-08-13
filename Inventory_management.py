import sqlite3
from tkinter import *
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox as msg

# Database setup
db_name = "customer.db"

# Connect to database and create table
def setup_database():
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS inventory_details (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT NOT NULL,
                        category TEXT,
                        current_stock INTEGER NOT NULL,
                        reorder_level INTEGER NOT NULL)''')
    conn.commit()
    conn.close()

setup_database()

# GUI Setup
window = Tk()
window.geometry("950x620")
window.title("Inventory Management Page")

icon = PhotoImage(file="images/icon.png")
window.iconphoto(False, icon)

img = PhotoImage(file="images/product.png")
bg_label = Label(window, image=img)
bg_label.place(x=0, y=60)

topframe = Frame(window, width=950, height=60, bg='black')
topframe.pack(side=TOP)

downframe = Frame(window, width=950, height=60, bg='black')
downframe.pack(side=BOTTOM)

title = Label(topframe, text="Inventory Management Page", font=("arial", 25, "bold"), fg="white", bg="black")
title.place(x=300, y=5)

left_frame = tk.LabelFrame(window, width=250, height=477, bd=10, bg='orange', relief=tk.SUNKEN)
left_frame.place(x=0, y=63)

right_frame = tk.LabelFrame(window, text='Details', font=("Arial", 20, 'bold'), width=600, height=440, bd=10, bg='black', fg='white', relief=tk.SUNKEN)
right_frame.place(x=300, y=100)

product_name = StringVar()
category = StringVar()
current_stock = IntVar()
reorder_level = IntVar()

# Clear right frame
def clear_right_frame():
    for widget in right_frame.winfo_children():
        widget.destroy()

# View inventory
def show_view_inventory():
    clear_right_frame()
    tv = ttk.Treeview(right_frame, column=('Id', 'Name', 'Category', 'Current Stock', 'Reorder Level'), height=14)
    tv.heading('#1', text='Id')
    tv.heading('#2', text='Name')
    tv.heading('#3', text='Category')
    tv.heading('#4', text='Current Stock')
    tv.heading('#5', text='Reorder Level')

    tv.column('#0', width=0, stretch=NO)
    tv.column('#1', width=30)
    tv.column('#2', width=120)
    tv.column('#3', width=120)
    tv.column('#4', width=120)
    tv.column('#5', width=120)
    tv.place(x=40, y=20)

    # Fetch data from database
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM inventory_details")
    rows = cursor.fetchall()
    conn.close()

    for row in rows:
        tv.insert('', 'end', values=row)

button1 = Button(left_frame, text='View Inventory', width=15, bg='orange', fg='black', font=('arial', 15, 'bold'), bd=3, command=show_view_inventory)
button1.place(x=25, y=53)

# Add stock
def add_stock():
    name = product_name.get()
    cat = category.get()
    stock = current_stock.get()
    reorder = reorder_level.get()

    if not name or stock <= 0 or reorder <= 0:
        msg.showerror("Input Error", "Please fill all fields with valid data.")
        return

    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO inventory_details (name, category, current_stock, reorder_level) VALUES (?, ?, ?, ?)", (name, cat, stock, reorder))
    conn.commit()
    conn.close()

    msg.showinfo("Success", "Stock added successfully!")
    product_name.set("")
    category.set("")
    current_stock.set(0)
    reorder_level.set(0)

def show_add_stock():
    clear_right_frame()
    label = tk.Label(right_frame, text="Add Stock", font=("Arial", 25, 'bold'), bg='black', fg='orange')
    label.place(x=200, y=40)

    Label(right_frame, text="Name:", font=("Arial", 17, 'bold'), fg='white', bg='black').place(x=50, y=130)
    Entry(right_frame, font=("Arial", 17), textvariable=product_name).place(x=250, y=130)

    Label(right_frame, text="Category:", font=("Arial", 17, 'bold'), fg='white', bg='black').place(x=50, y=180)
    Entry(right_frame, font=("Arial", 17), textvariable=category).place(x=250, y=180)

    Label(right_frame, text="Current Stock:", font=("Arial", 17, 'bold'), fg='white', bg='black').place(x=50, y=230)
    Entry(right_frame, font=("Arial", 17), textvariable=current_stock).place(x=250, y=230)

    Label(right_frame, text="Reorder Level:", font=("Arial", 17, 'bold'), fg='white', bg='black').place(x=50, y=280)
    Entry(right_frame, font=("Arial", 17), textvariable=reorder_level).place(x=250, y=280)

    add_button = tk.Button(right_frame, width=13, text="Add Stock", bd=3, font=("Arial", 12, 'bold'), fg='black', bg='green', command=add_stock)
    add_button.place(x=320, y=340)

button2 = Button(left_frame, text='Add Stock', width=15, bg='orange', fg='black', font=('arial', 15, 'bold'), bd=3, command=show_add_stock)
button2.place(x=25, y=125)

# Next and Back buttons
def nxt():
    window.destroy()
    import Sales_processing

def back():
    window.destroy()
    import Product_management

Button(downframe, text='Next>>', bg='black', fg='white', font=('arial', 13, 'bold'), bd=4, command=nxt).place(x=855, y=14)
Button(downframe, text='<<Back', bg='black', fg='white', font=('arial', 13, 'bold'), bd=4, command=back).place(x=740, y=14)

window.mainloop()
