import sqlite3
from tkinter import *
from tkinter import ttk
from tkinter import messagebox as msg
import csv

# Database setup
db_name = "customer.db"

# GUI Setup
window = Tk()
window.geometry("1030x570")
window.title("Reporting Page")

icon = PhotoImage(file="images/icon.png")
window.iconphoto(False, icon)

img = PhotoImage(file="images/product.png")
bg_label = Label(window, image=img)
bg_label.place(x=0, y=60)

topframe = Frame(window, width=1030, height=60, bg='black')
topframe.pack(side=TOP)

downframe = Frame(window, width=1030, height=60, bg='black')
downframe.pack(side=BOTTOM)

title = Label(topframe, text="Reporting Page", font=("arial", 25, "bold"), fg="white", bg="black")
title.place(x=400, y=5)

left_frame = LabelFrame(window, width=290, height=440, bd=10, bg='orange', relief=SUNKEN)
left_frame.place(x=0, y=63)

right_frame = LabelFrame(window, text='Reports', font=("Arial", 20, 'bold'), width=690, height=400, bd=10, bg='black', fg='white', relief=SUNKEN)
right_frame.place(x=320, y=85)

# Clear right frame
def clear_right_frame():
    for widget in right_frame.winfo_children():
        widget.destroy()

# Inventory Report
def inventory_report():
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
    cursor.execute("SELECT * FROM inventory_details WHERE current_stock <= reorder_level")
    rows = cursor.fetchall()
    conn.close()

    for row in rows:
        tv.insert('', 'end', values=row)

# Sales Report
def sales_report():
    clear_right_frame()
    
    tv = ttk.Treeview(right_frame, column=('Id', 'Product', 'Category', 'Quantity', 'Total Price', 'Date'), height=14)
    tv.heading('#1', text='Id')
    tv.heading('#2', text='Product')
    tv.heading('#3', text='Category')
    tv.heading('#4', text='Quantity')
    tv.heading('#5', text='Total Price')
    tv.heading('#6', text='Date')

    tv.column('#0', width=0, stretch=NO)
    tv.column('#1', width=30)
    tv.column('#2', width=120)
    tv.column('#3', width=120)
    tv.column('#4', width=120)
    tv.column('#5', width=120)
    tv.column('#6', width=120)
    tv.place(x=20, y=20)

    # Fetch data from database
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM sales_details")
    rows = cursor.fetchall()
    conn.close()

    for row in rows:
        tv.insert('', 'end', values=row)

# Export Report to CSV
def export_to_csv():
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM sales_details")
    rows = cursor.fetchall()
    conn.close()

    if not rows:
        msg.showinfo("Export Error", "No data to export.")
        return

    with open("sales_report.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Id", "Product", "Category", "Quantity", "Total Price", "Date"])
        writer.writerows(rows)

    msg.showinfo("Export Success", "Sales report exported successfully as sales_report.csv")

# Buttons in left frame
Button(left_frame, text='Inventory Report', width=18, bg='orange', fg='black', font=('arial', 15, 'bold'), bd=3, command=inventory_report).place(x=25, y=50)
Button(left_frame, text='Sales Report', width=18, bg='orange', fg='black', font=('arial', 15, 'bold'), bd=3, command=sales_report).place(x=25, y=120)
Button(left_frame, text='Export to CSV', width=18, bg='orange', fg='black', font=('arial', 15, 'bold'), bd=3, command=export_to_csv).place(x=25, y=190)

# Navigation Buttons
def logout():
    window.destroy()
    import register
    
logout_btn=Button(downframe,text='Logout=>',width=10,font=('arial',13,'bold'),fg='white',bg='red',command=logout)
logout_btn.place(x=855,y=14)

def back():
    window.destroy()
    import Sales_processing

Button(downframe, text='<<Back', bg='black', fg='white', font=('arial', 13, 'bold'), bd=4, command=back).place(x=740, y=14)

window.mainloop()
