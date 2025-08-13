from tkinter import*
import sqlite3
import tkinter as tk
import tkinter.messagebox as msg


window=Tk()
window.geometry('900x650')
window.title('Register page')

icon=PhotoImage(file='images/icon.png')
window.iconphoto(False,icon)



#Background Frame

reg_image=PhotoImage(file='images/login.png')
bg_label=Label(window,image=reg_image,bd=0)
bg_label.place(x=0,y=58)



name=StringVar()
name.set('')
email=StringVar()
email.set('')
mobile=IntVar()
mobile.set('')
date_birth=StringVar()
date_birth.set('')
password=StringVar()
password.set('')
confirm=StringVar()
confirm.set('')

conn=sqlite3.connect('customer.db')
cursor=conn.cursor()
cursor.execute(''' create table if  not exists 'customer_details' (Name text,Email text,Mobile int,Date_of_birth text,Password text,Comfirm_password text)''')
conn.commit()

head_frame=Frame(window,width=900,height=56,bg='black')
head_frame.pack(side=TOP)

titlelabel=Label(head_frame,text="Oscar Clothings-Register Page !!!",font=('arial',25,'italic'),fg='white',bg='black')
titlelabel.place(x=140,y=7)
##################################################################################################
frame=tk.LabelFrame(window,width=430,height=485,fg='white',bg='black',bd=15,relief=tk.SUNKEN)
frame.place(x=240,y=112)

headinglabel=Label(frame,text='Sign UP',font=('arial',20,'bold'),fg='orange',bg='black')
headinglabel.place(x=155,y=13)

namelabel=Label(frame,text='Name :',font=('arial',13,'bold'),fg='white',bg='black')
namelabel.place(x=122,y=80)

name_textbox=Entry(frame,width=20,bd=4,font=('arial',13),textvariable=name)
name_textbox.place(x=195,y=80)

emaillabel=Label(frame,text='Email :',font=('arial',13,'bold'),fg='white',bg='black')
emaillabel.place(x=124,y=127)

email_textbox=Entry(frame,width=20,bd=4,font=('arial',13),textvariable=email)
email_textbox.place(x=195,y=127)

mobilelabel=Label(frame,text='Mobile :',font=('arial',13,'bold'),fg='white',bg='black')
mobilelabel.place(x=116,y=177)

mobile_textbox=Entry(frame,width=20,bd=4,font=('arial',13),textvariable=mobile)
mobile_textbox.place(x=195,y=177)

date_birthlabel=Label(frame,text='Date of birth :',font=('arial',13,'bold'),fg='white',bg='black')
date_birthlabel.place(x=68,y=227)

date_birth_textbox=Entry(frame,width=20,bd=4,font=('arial',13),textvariable=date_birth)
date_birth_textbox.place(x=195,y=227)

passwordlabel=Label(frame,text='Password :',font=('arial',13,'bold'),fg='white',bg='black')
passwordlabel.place(x=88,y=277)

password_textbox=Entry(frame,width=20,bd=4,font=('arial',13),textvariable=password)
password_textbox.place(x=195,y=275)

confirm_label=Label(frame,text='Confirm password :',font=('arial',13,'bold'),fg='white',bg='black')
confirm_label.place(x=18,y=327)

confirm_textbox=Entry(frame,width=20,bd=4,font=('arial',13),textvariable=confirm)
confirm_textbox.place(x=195,y=327)

already_account_label=Label(frame,text='Alredy have an account? ',font=('arial',13,'bold'),fg='orange',bg='black')
already_account_label.place(x=38,y=417)

def signin():
    window.destroy()
    import login


signin_btn=Button(frame,text='Sign In',font=('arial',13,'bold'),fg='skyblue',cursor="hand2",bg='black',border=0,command=signin)
signin_btn.place(x=237,y=415)


def signup():
    name=name_textbox.get()
    email=email_textbox.get()
    mobile=mobile_textbox.get()
    birth=date_birth_textbox.get()
    password=password_textbox.get()
    confirm=confirm_textbox.get()
    if (not name or not email or not mobile or not birth or not password or not confirm):
        msg.showinfo("Warning","All Fields are required so must to fill",icon="warning")
    elif (password!=confirm):
        msg.showinfo("Warning","Password and Confirm password are does not match,Please give both same",icon="warning")
    else:
        try:
            conn=sqlite3.connect('customer.db')
            cursor=conn.cursor()
            cursor.execute("""insert into 'customer_details' (Name,Email,Mobile,Date_of_birth,Password,Comfirm_password) values(?,?,?,?,?,?)"""
                           ,(name,email,mobile,birth,password,confirm))
            if cursor.rowcount > 0:
                msg.showinfo("Confirmation","Registered sucessfully",icon="info")
                window.destroy()
                import login
            else:
                msg.showerror("Error","Error for data inserted",icon="error")
            conn.commit()
        except sqlite3.Error as e:
            msg.showerror("Database Error", f"An error occurred: {e}", icon="error")
        finally:
            conn.close()
        

signup_btn=Button(frame,text='Sign Up',width=10,bd=3,font=('arial',11,'bold'),fg='black',cursor="hand2",bg='skyblue',command=signup)
signup_btn.place(x=240,y=370)








window.mainloop()














