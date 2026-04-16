from tkinter import *
import random
import mysql.connector as m1
con=m1.connect(host='localhost',database='SBIBANK',user='root',password='aanya123')
def genRno():
            a=random.randint(1,9)
            b=random.randint(1,9)
            c=random.randint(1,9)
            d=random.randint(1,9)
            n="hdfc"+str(a)+str(b)+str(c)+str(d)
            return n

def addData():
            if con.is_connected():
                cursor=con.cursor()
                ac=genRno()
                n1=name.get()
                n2=type.get()
                n3=balance.get()              
                qry = "INSERT INTO account VALUES (%s, %s, %s, %s)"
                cursor.execute(qry, (ac, n1, n2, n3))

                con.commit()
            print("open account succesfully")
def searchData():
        if con.is_connected():
                cursor=con.cursor()
                ac=eno.get()
                qry="select * from account where acno = ('{}')".format(ac)
                cursor.execute(qry)
                x=cursor.fetchone()
                if cursor.rowcount==0:
                        print("No such data found")
                else:
                        nameS.set(x[1])
                        typeS.set(x[2])
                        balanceS.set(x[3])
def withdraw():
        if con.is_connected():
                cursor=con.cursor()
                ac = enoh.get()
                amnt = int(amount.get())  
                qry = "select * from account where acno = ('{}')".format(ac)
                cursor.execute(qry)
                x=cursor.fetchone()
                if cursor.rowcount==0:
                        print("No such data found")
                else:
                        current_balance = x[3]
                        new_balance = current_balance - amnt
                        if new_balance < 0:
                                 print("Insufficient funds")
                        else:
                                qry2 = "UPDATE account SET balance={} WHERE acno=('{}')".format(new_balance, ac)
                                cursor.execute(qry2)
                                con.commit()
                                print("Withdrawal successful, new balance =", new_balance)
                                balanceSh.set(new_balance)
                                nameSh.set(x[1])
                                typeSh.set(x[2])
def deposit():
        if con.is_connected():
                cursor=con.cursor()
                ac = enog.get()
                amnt = int(amount.get())  
                qry = "select * from account where acno = ('{}')".format(ac)
                cursor.execute(qry)
                x=cursor.fetchone()
                if cursor.rowcount==0:
                        print("No such data found")
                else:
                        current_balance = x[3]
                        new_balance = current_balance + amnt
                        if new_balance < 0:
                                 print("Insufficient funds")
                        else:
                                qry2 = "UPDATE account SET balance={} WHERE acno=('{}')".format(new_balance, ac)
                                cursor.execute(qry2)
                                con.commit()
                                print("deposit successful, new balance =", new_balance)
                                balanceg.set(new_balance)
                                nameg.set(x[1])
                                typeg.set(x[2])

                         




                        
                        
                
win=Tk()
name=StringVar()
type=StringVar()
balance=IntVar()
nameS=StringVar()
typeS=StringVar()
balanceS=IntVar()
eno=StringVar()
amount=IntVar()
amounts=IntVar()
nameSh=StringVar()
typeSh=StringVar()
balanceSh=IntVar()
enoh=StringVar()
enog=StringVar()
nameg=StringVar()
typeg=StringVar()
balanceg=IntVar()


win.title("sbi")
win.geometry("1980x1980")
f1=Frame(win,height=100,width=1000,bg="snow",border=6,relief="groove")
f1.pack()
btn=Label(f1,text="State Bank of India",font=("impact",30),fg="purple4",height=2,bg="snow",width=1000)
btn.pack()

f2=Frame(win,height=400,width=800,bg="snow",border=8,relief="groove")
f2.place(x=10, y=150, width=400, height=500)

btn1=Label(f2,text="open account",font=("impact",30),fg="purple4",height=1,bg="snow",width=1000)
btn1.pack()

f3=LabelFrame(f2,text="Fill Details",font=("arial",15),fg="purple4",height=400,width=300,bg="snow",border=8,relief="groove")
f3.place(x=10,y=50)
name_lbl = Label(f2, text="Name", font=("Arial",17,"bold"), bg="snow", fg="purple4")
name_lbl.place(x=17,y=100)

ent1=Entry(win,bg="snow",font=("book antiqua",12),border=2,textvariable=name)  # name
ent1.place(x=150,y=260)

d_lbl = Label(f2, text="Type", font=("Arial",17,"bold"), bg="snow", fg="purple4")
d_lbl.place(x=17,y=160)

ent12=Entry(win,bg="snow",font=("book antiqua",12),border=2,textvariable=type)
ent12.place(x=150,y=320)

c_lbl = Label(f2, text="balance", font=("Arial",17,"bold"), bg="snow", fg="purple4")
c_lbl.place(x=17,y=220)

ent11=Entry(win,bg="snow",font=("book antiqua",12),border=2,textvariable=balance)
ent11.place(x=150,y=380)



btn3=Button(f2,text="open",font=("Arial",25,"bold"), bg="purple1", fg="snow",command=addData)
btn3.place(x=100,y=310)

f4=Frame(win,height=500,width=300,bg="snow",border=8,relief="groove")
f4.place(x=460,y=150)
# ab1=Label(f4,text="Search",font=("impact",15),fg="purple4",height=1,bg="snow",width=30)
# ab1.pack()
# ent9=Entry(win,bg="snow",font=("book antiqua",20),border=2,textvariable=type)
# ent9.place(x=450,y=320)
h=Label(f4,text="Search",font=("impact",25),bg="snow",fg="purple4")
h.place(x=17,y=10)
x=Label(f4,text="Enter eno",font=("arial",15),bg="snow",fg="purple4")
x.place(x=17,y=60)
ent7=Entry(f4,bg="snow",font=("book antiqua",12),border=2,textvariable=eno)  
ent7.place(x=110,y=60)

g=Label(f4,text="             Details",font=("impact",25),bg="snow",fg="purple4")
g.place(x=17,y=100)

name_lbl = Label(f4, text="Name", font=("Arial",17,"bold"), bg="snow", fg="purple4")
name_lbl.place(x=17,y=150)

ent122=Entry(f4,bg="snow",font=("book antiqua",12),border=2,textvariable=nameS)  # name
ent122.place(x=110,y=150)

d_lbl = Label(f4, text="Type", font=("Arial",17,"bold"), bg="snow", fg="purple4")
d_lbl.place(x=17,y=220)

ent133=Entry(f4,bg="snow",font=("book antiqua",12),border=2,textvariable=typeS)
ent133.place(x=110,y=220)

c_lbl = Label(f4, text="balance", font=("Arial",17,"bold"), bg="snow", fg="purple4")
c_lbl.place(x=17,y=290)

ent1233=Entry(f4,bg="snow",font=("book antiqua",12),border=2,textvariable=balanceS)
ent1233.place(x=110,y=290)

i=Button(f4,text="       Show Details",font=("impact",20),bg="purple1",fg="snow",command=searchData)
i.place(x=33,y=380)


# withdraw money
f5=Frame(win,height=500,width=300,bg="snow",border=8,relief="groove")
f5.place(x=800,y=150)

h=Label(f5,text="    withdraw money ",font=("impact",25),bg="snow",fg="purple4")
h.place(x=17,y=10)
x=Label(f5,text="Enter eno",font=("arial",15),bg="snow",fg="purple4")
x.place(x=17,y=60)
ent78=Entry(f5,bg="snow",font=("book antiqua",12),border=2,textvariable=enoh)  # name
ent78.place(x=110,y=60)
x1=Label(f5,text="amount",font=("arial",15),bg="snow",fg="purple4",)
x1.place(x=17,y=90)

ent7=Entry(f5,bg="snow",font=("book antiqua",12),border=2,textvariable=amount)  # name
ent7.place(x=110,y=90)

g=Label(f5,text="             Details",font=("impact",25),bg="snow",fg="purple4")
g.place(x=17,y=120)

name_lb = Label(f5, text="Name", font=("Arial",17,"bold"), bg="snow", fg="purple4")
name_lb.place(x=17,y=170)

ent99=Entry(f5,bg="snow",font=("book antiqua",12),border=2,textvariable=nameSh)  # name
ent99.place(x=110,y=170)

d_lb = Label(f5, text="Type", font=("Arial",17,"bold"), bg="snow", fg="purple4")
d_lb.place(x=17,y=240)

ent87=Entry(f5,bg="snow",font=("book antiqua",12),border=2,textvariable=typeSh)
ent87.place(x=110,y=240)

c_lblg = Label(f5, text="balance", font=("Arial",17,"bold"), bg="snow", fg="purple4")
c_lblg.place(x=17,y=310)

ent09=Entry(f5,bg="snow",font=("book antiqua",12),border=2,textvariable=balanceSh)
ent09.place(x=110,y=310)

ih=Button(f5,text="       Show Details",font=("impact",20),bg="purple1",fg="snow",command=withdraw)
ih.place(x=50,y=390)
 #deposit money
f6=Frame(win,height=500,width=300,bg="snow",border=8,relief="groove")
f6.place(x=1150,y=150)

hg=Label(f6,text="    Deposit money ",font=("impact",25),bg="snow",fg="purple4")
hg.place(x=17,y=10)
xg=Label(f6,text="Enter eno",font=("arial",15),bg="snow",fg="purple4")
xg.place(x=17,y=60)
ent7u=Entry(f6,bg="snow",font=("book antiqua",12),border=2,textvariable=enog)  # name
ent7u.place(x=110,y=60)
x12=Label(f6,text="amount",font=("arial",15),bg="snow",fg="purple4")
x12.place(x=17,y=90)

ent7y=Entry(f6,bg="snow",font=("book antiqua",12),border=2,textvariable=amounts)  # name
ent7y.place(x=110,y=90)

gh=Label(f6,text="             Details",font=("impact",25),bg="snow",fg="purple4")
gh.place(x=17,y=120)

name_j = Label(f6, text="Name", font=("Arial",17,"bold"), bg="snow", fg="purple4")
name_j.place(x=17,y=170)

ent16=Entry(f6,bg="snow",font=("book antiqua",12),border=2,textvariable=nameg)  # name
ent16.place(x=110,y=170)

d_lblhg = Label(f6, text="Type", font=("Arial",17,"bold"), bg="snow", fg="purple4")
d_lblhg.place(x=17,y=240)

ent1s=Entry(f6,bg="snow",font=("book antiqua",12),border=2,textvariable=typeg)
ent1s.place(x=110,y=240)

c_lblf = Label(f6, text="balance", font=("Arial",17,"bold"), bg="snow", fg="purple4")
c_lblf.place(x=17,y=310)

ent1g=Entry(f6,bg="snow",font=("book antiqua",12),border=2,textvariable=balanceg)
ent1g.place(x=110,y=310)


ia=Button(f6,text="       Show Details",font=("impact",20),bg="purple1",fg="snow",command=deposit)
ia.place(x=33,y=380)

win.mainloop()