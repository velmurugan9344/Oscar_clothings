from tkinter import*
from tkinter import ttk

window=Tk()
window.geometry("900x600")
window.title("Main page")


icon=PhotoImage(file="images/icon.png")
window.iconphoto(False,icon)

img=PhotoImage(file="images/main.png")
bg_label=Label(window,image=img)
bg_label.place(x=0,y=60)

topframe=Frame(window,width=900,height=60,bg='black')
topframe.pack(side=TOP)

title=Label(topframe,text="Oscar Clothings",font=("arial",25,"bold"),fg="white",bg="black")
title.place(x=320,y=5)


frame=Frame(window,width=350,height=320,bg='black')
frame.place(x=260,y=180)


def product():
    window.destroy()
    import Product_management

def inventory():
    pass
    window.destroy()
    import Inventory_management

def sales():
    pass
    window.destroy()
    import Sales_processing

def report():
    pass
    window.destroy()
    import Reporting
    
prod_button=Button(frame,width=18,text="Product Management",font=("arial",17,"bold"),fg="Black",bg="#0fb822",bd=5,command=product)
prod_button.place(x=39,y=25)

inven_button=Button(frame,text="Inventory Management",font=("arial",17,"bold"),fg="Black",bg="#818a82",bd=5,command=inventory)
inven_button.place(x=35,y=100)

sales_button=Button(frame,width=18,text="Sales Processing",font=("arial",17,"bold"),fg="Black",bg="#304bc7",bd=5,command=sales)
sales_button.place(x=39,y=173)

report_button=Button(frame,width=18,text="Reporting",font=("arial",17,"bold"),fg="Black",bg="#ed1509",bd=5,command=report)
report_button.place(x=39,y=246)

















    


