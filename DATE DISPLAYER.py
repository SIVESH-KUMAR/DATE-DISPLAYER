import tkinter
gui = tkinter.Tk()
gui.config(bg = "lightgreen")
gui.title(" DATE DISPLAYER ")
gui.geometry("320x240")

def dodate():
    day = e1.get()
    day = str(day)
    
    month = e2.get()
    month = str(month)
    
    year = e3.get()
    year = str(year)
    
    d1 = day + " - " + month + " - " + year
    d1 = str(d1)
    e4.delete(0, tkinter.END)
    e4.insert(0,d1)
    
    m = int(month)
    
    if(m == 1):
        m1 = "JAN"
        m1 = str(m1)
    elif(m == 2):
        m1 = "FEB"
        m1 = str(m1)
    elif(m == 3):
        m1 = "MAR"
        m1 = str(m1)
    elif(m == 4):
        m1 = "APR"
        m1 = str(m1)
    elif(m == 5):
        m1 = "MAY"
        m1 = str(m1)
    elif(m == 6):
        m1 = "JUN"
        m1 = str(m1)
    elif(m == 7):
        m1 = "JUL"
        m1 = str(m1)
    elif(m == 8):
        m1 = "AUG"
        m1 = str(m1)
    elif(m == 9):
        m1 = "SEP"
        m1 = str(m1)
    elif(m == 10):
        m1 = "OCT"
        m1 = str(m1)
    elif(m == 11):
        m1 = "NOV"
        m1 = str(m1)
    elif(m == 12):
        m1 = "DEC"
        m1 = str(m1)
    else:
        m1 = "YOU HAVE  ENTERED WRONG MONTH"
        m1 = str(m1)
    
    y = str(year) 
    y00 = int(year)
    if(y00 <= 2000):
        y0 = ("20" + y)
        y1 = (y0)
    else:
        y0 = ("19" + y)
        y1 = (y0)
        
    
    d2 =  day + " - " + m1 + " - " + y1
    d2 = str(d2)
    e5.delete(0, tkinter.END)
    e5.insert(0,d2)
    
    

l = tkinter.Label(gui, text = " DATE DISPLAYER ", bg = "lightgreen", fg = "red", font=("Algerian",14))
l.place(x = 70, y = 10)

l1 = tkinter.Label(gui, text = " Enter The Date : ", bg = "lightgreen", fg = "black", font=("Algerian",10))
l1.place(x = 25, y = 45)
e1 = tkinter.Entry(gui, text = "", bg = "white", fg = "blue", font = ("Algerian",10), width = 12)
e1.place(x = 170, y = 45)

l2 = tkinter.Label(gui, text = " Enter The Month : ", bg = "lightgreen", fg = "black", font=("Algerian",10))
l2.place(x = 25, y = 70)
e2 = tkinter.Entry(gui, text = "", bg = "white", fg = "blue", font = ("Algerian",10), width = 12)
e2.place(x = 170, y = 70)

l3 = tkinter.Label(gui, text = " Enter The Year : ", bg = "lightgreen", fg = "black", font=("Algerian",10))
l3.place(x = 25, y = 95)
e3 = tkinter.Entry(gui, text = "", bg = "white", fg = "blue", font = ("Algerian",10), width = 12)
e3.place(x = 170, y = 95)

b = tkinter.Button(gui, text = " DATE ", bg = "black", fg = "red", font = ("Algerian",10), command=dodate)
b.place(x = 140, y = 120)

l4 = tkinter.Label(gui, text = " The Date is : ", bg = "lightgreen", fg = "black", font=("Algerian",10))
l4.place(x = 25, y = 150)
e4 = tkinter.Entry(gui, text = "", bg = "lightyellow", fg = "blue", font = ("Algerian",10), width = 12)
e4.place(x = 170, y = 150)

l5 = tkinter.Label(gui, text = " The Date in TEXT : ", bg = "lightgreen", fg = "black", font=("Algerian",10))
l5.place(x = 25, y = 175)
e5 = tkinter.Entry(gui,text = "", bg = "lightyellow", fg = "blue", font = ("Algerian",10), width = 12)
e5.place(x = 170, y = 175)

name = tkinter.Label(gui, text = " S.SIVESH KUMAR ", bg = "lightgreen", fg = "blue", font = ("Algerian",12))
name.place(x = 90, y = 200)




gui.mainloop()