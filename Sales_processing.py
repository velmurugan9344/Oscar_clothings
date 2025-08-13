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
    cursor.execute('''CREATE TABLE IF NOT EXISTS sales_details (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        product_name TEXT NOT NULL,
                        quantity INTEGER NOT NULL,
                        price_per_unit REAL NOT NULL,
                        total_price REAL NOT NULL,
                        sale_date TEXT NOT NULL)''')
    conn.commit()
    conn.close()

setup_database()

# GUI Setup
window = Tk()
window.geometry("1100x620")
window.title("Sales Processing Page")

icon = PhotoImage(file="images/icon.png")
window.iconphoto(False, icon)

img = PhotoImage(file="images/product.png")
bg_label = Label(window, image=img)
bg_label.place(x=0, y=60)

topframe = Frame(window, width=1100, height=60, bg='black')
topframe.pack(side=TOP)

downframe = Frame(window, width=1100, height=60, bg='black')
downframe.pack(side=BOTTOM)

title = Label(topframe, text="Sales Processing Page", font=("arial", 25, "bold"), fg="white", bg="black")
title.place(x=400, y=5)

left_frame = tk.LabelFrame(window, width=250, height=477, bd=10, bg='skyblue', relief=tk.SUNKEN)
left_frame.place(x=0, y=63)

right_frame = tk.LabelFrame(window, text='Details', font=("Arial", 20, 'bold'), width=740, height=440, bd=10, bg='black', fg='white', relief=tk.SUNKEN)
right_frame.place(x=300, y=100)

product_name = StringVar()
quantity = IntVar()
price_per_unit = DoubleVar()
sale_date = StringVar()

def clear_right_frame():
    for widget in right_frame.winfo_children():
        widget.destroy()

# View Sales

def show_view_sales():
    clear_right_frame()
    tv = ttk.Treeview(right_frame, column=('Id', 'Product Name', 'Quantity', 'Price/Unit', 'Total Price', 'Sale Date'), height=14)
    tv.heading('#1', text='Id')
    tv.heading('#2', text='Product Name')
    tv.heading('#3', text='Quantity')
    tv.heading('#4', text='Price/Unit')
    tv.heading('#5', text='Total Price')
    tv.heading('#6', text='Sale Date')

    tv.column('#0', width=0, stretch=NO)
    tv.column('#1', width=30)
    tv.column('#2', width=120)
    tv.column('#3', width=120)
    tv.column('#4', width=120)
    tv.column('#5', width=120)
    tv.column('#6', width=120)
    tv.place(x=40, y=20)

    # Fetch data from database
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM sales_details")
    rows = cursor.fetchall()
    conn.close()

    for row in rows:
        tv.insert('', 'end', values=row)

button1 = Button(left_frame, text='View Sales', width=15, bg='blue', fg='white', font=('arial', 15, 'bold'), bd=3, command=show_view_sales)
button1.place(x=25, y=120)

# Add Sale

def add_sale():
    name = product_name.get()
    qty = quantity.get()
    price = price_per_unit.get()
    date = sale_date.get()

    if not name or qty <= 0 or price <= 0 or not date:
        msg.showerror("Input Error", "Please fill all fields with valid data.")
        return

    total_price = qty * price

    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO sales_details (product_name, quantity, price_per_unit, total_price, sale_date) VALUES (?, ?, ?, ?, ?)", (name, qty, price, total_price, date))
    conn.commit()
    conn.close()

    msg.showinfo("Success", "Sale recorded successfully!")
    product_name.set("")
    quantity.set(0)
    price_per_unit.set(0.0)
    sale_date.set("")

def show_add_sale():
    clear_right_frame()
    label = tk.Label(right_frame, text="Add Sale", font=("Arial", 25, 'bold'), bg='black', fg='skyblue')
    label.place(x=200, y=40)

    Label(right_frame, text="Product Name:", font=("Arial", 17, 'bold'), fg='white', bg='black').place(x=100, y=130)
    Entry(right_frame, font=("Arial", 17), textvariable=product_name).place(x=300, y=130)

    Label(right_frame, text="Quantity:", font=("Arial", 17, 'bold'), fg='white', bg='black').place(x=100, y=180)
    Entry(right_frame, font=("Arial", 17), textvariable=quantity).place(x=300, y=180)

    Label(right_frame, text="Price/Unit:", font=("Arial", 17, 'bold'), fg='white', bg='black').place(x=100, y=230)
    Entry(right_frame, font=("Arial", 17), textvariable=price_per_unit).place(x=300, y=230)

    Label(right_frame, text="Sale Date:", font=("Arial", 17, 'bold'), fg='white', bg='black').place(x=100, y=280)
    Entry(right_frame, font=("Arial", 17), textvariable=sale_date).place(x=300, y=280)

    add_button = tk.Button(right_frame, width=13, text="Add Sale", bd=3, font=("Arial", 12, 'bold'), fg='black', bg='green', command=add_sale)
    add_button.place(x=320, y=340)

button2 = Button(left_frame, text='Add Sale', width=15, bg='blue', fg='white', font=('arial', 15, 'bold'), bd=3, command=show_add_sale)
button2.place(x=25, y=230)

# Next and Back buttons
def nxt():
    window.destroy()
    import Reporting

def back():
    window.destroy()
    import Inventory_management

Button(downframe, text='Next>>', bg='black', fg='white', font=('arial', 13, 'bold'), bd=4, command=nxt).place(x=855, y=14)
Button(downframe, text='<<Back', bg='black', fg='white', font=('arial', 13, 'bold'), bd=4, command=back).place(x=740, y=14)

window.mainloop()
