from re import search
from time import strftime
from tkinter import *
from PIL import Image,ImageTk
from tkinter import messagebox
from tkinter import ttk
from tkcalendar import calendar_ ,DateEntry
import calendar
import datetime
top=Tk()
top.geometry('1500x900')
top.title("Welcome")




def Showpassword():
    if e5.cget('show')=="*":
        e5.config(show='')
    else:
        e5.config(show="*")


def login():
    import pymysql as sql
    db = sql.connect(host='localhost', user='root', password='lavkush@2004', db='project5')
    cur = db.cursor()
    cur.execute("select * from emp where First_name=%s and Last_name=%s and Password=%s", (e1.get(), e2.get(), e5.get()))
    row=cur.fetchone()

    if row == None:
        messagebox.showerror("Error", "Invalid Usr Name And Password \n First Register Yor Self Then Login")
    else:
        top.destroy()
        import tinkiterbill2


def Back():
    top.destroy()
    import tinkterbillreg

def Exit():
    top.destroy()


f=Frame(top,height=110,width=1500,bg='navy',bd=5, relief='groove')
f.place(x=0,y=0)

f2=Frame(top,height=50,width=1500,bg='navy',bd=5, relief='groove')
f2.place(x=0,y=111)

f3 = Frame(top, height=420, width=845, bg='wheat1', bd=5, relief='groove')
f3.place(x=252, y=163)


f4=Frame(top,height=420,width=250,bg='light pink',bd=5, relief='groove')
f4.place(x=0,y=163)

f5=Frame(top,height=420,width=259,bg='light pink',bd=5, relief='groove')
f5.place(x=1100,y=163)

f6=Frame(top,height=95,width=1500,bg='navy',bd=5, relief='groove')
f6.place(x=0,y=585)



def date():
    s = datetime.datetime.now()
    s=s.date()
    a.config(text=s)
    print(a)



def time():
    s=datetime.datetime.now()
    s=strftime('%I:%M:%S %p')
    n.config(text=s)
    n.after(1000, time)
    print(n)



lab=Label(f, text="BILLING SOFTWARE", bd=5, relief="ridge", fg='gold', bg='navy',font=('Arial 35 bold'))
lab.place(x=450, y=20)

a=Label(f2, bd=5, relief="ridge", fg='green' ,font=('Arial 15 bold'))
a.place(x=1100, y=4)
date()

n=Label(f2, bd=5, relief="ridge", fg='deep pink' ,font=('Arial 15 bold'))
n.place(x=150, y=4)
time()

l=Label(f2, text="Login", fg='hot pink', bg='navy' ,bd=2, relief="ridge",font=('Arial 25 bold'))
l.place(x=610, y=0)

l2=Label(f3,text="First Name :",bd=5, relief="ridge", fg='black', bg='wheat2', font=('Arial 17 bold'))
l2.place(x=175, y=115)

e1=Entry(f3,bd=5, relief="ridge",font=('Arial 15 bold'))
e1.place(x=375, y=115)

l3=Label(f3,text="Last Name :",bd=5, relief="ridge",fg='black', bg='wheat2', font=('Arial 17 bold'))
l3.place(x=175, y=165)

e2=Entry(f3,bd=5, relief="ridge",font=('Arial 15 bold'))
e2.place(x=375, y=165)

l6=Label(f3,text="Password :",bd=5, relief="ridge",fg='black', bg='wheat2', font=('Arial 17 bold'))
l6.place(x=175, y=215)

e5=Entry(f3,bd=5, relief="ridge",font=('Arial 15 bold'), show="*")
e5.place(x=375, y=215)

b1=Button(f3,text='Login',fg='white', bg='green',font=('Arial 15 bold'),command=login)
b1.place(x=380, y=265)

b2=Button(f3,text='Back',fg='white', bg='blue',font=('Arial 15 bold'),command=Back)
b2.place(x=470, y=265)

b3=Button(f3,text='Exit',fg='white', bg='red',font=('Arial 15 bold'),command=Exit)
b3.place(x=550, y=265)


cbk=Checkbutton(f3, command=Showpassword)
cbk.place(x=575, y=221)

top.mainloop()