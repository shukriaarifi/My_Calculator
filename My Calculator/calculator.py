from tkinter import *
import math


win = Tk()
win.geometry("600x420")
win.title("Calculator")


res = Label(win, text="Result: ", font=("Tahoma", 14))
res.place(x=10, y=55)


t_result = Label(win, text="0", font=("Tahoma", 14))
t_result.place(x=75, y=55)

en_value = Entry(win, font=("Tahoma", 17), width=24, background="#D8D8D8")
en_value.place(x=10, y=10)

def calculate() :
    if en_value.get() == "" :
        return
    try :
        result = eval(en_value.get())
        t_result.config(text=result)

    except ZeroDivisionError :
        t_result.config(text="Zero Division Error", foreground="red")
    
    except NameError :
        t_result.config(text="Enter number!", foreground="red")
    
    else :
        t_result.config(foreground="#000000")
        data = (en_value.get(), "=", result)
        history.insert(END, data)     

bt = Button(win, text="Calculate", font=("Tahoma", 12), foreground="white", background="#000000", width=27, command=calculate)
bt.place(x=335, y=10)


def clear() :
    en_value.delete(0,END)

bt = Button(win, text="Clear", font=("Tahoma", 12), foreground="white", background="#000000", width=27, command=clear)
bt.place(x=335, y=50)

#Numbers---------------------------------------------------------------------------

def add_7() :
    en_value.insert(END, 7)

b7 = Button(win, text="7", command=add_7, height=2, width=5, font=("Tahoma", 15),background="#000000", foreground="white")
b7.place(x=10, y=100)


def add_8() :
    en_value.insert(END, 8)

b8 = Button(win, text="8", command=add_8, height=2, width=5, font=("Tahoma", 15),background="#000000", foreground="white")
b8.place(x=90, y=100)


def add_9() :
    en_value.insert(END, 9)

b9 = Button(win, text="9", command=add_9, height=2, width=5, font=("Tahoma", 15),background="#000000", foreground="white")
b9.place(x=170, y=100)


def add_div() :
    en_value.insert(END, "/")

bdiv = Button(win, text="/", command=add_div, height=2, width=5, font=("Tahoma", 15),background="#000000", foreground="white")
bdiv.place(x=250, y=100)


def add_4() :
    en_value.insert(END, 4)

b4 = Button(win, text="4", command=add_4, height=2, width=5, font=("Tahoma", 15),background="#000000", foreground="white")
b4.place(x=10, y=180)


def add_5() :
    en_value.insert(END, 5)

b5 = Button(win, text="5", command=add_5, height=2, width=5, font=("Tahoma", 15),background="#000000", foreground="white")
b5.place(x=90, y=180)


def add_6() :
    en_value.insert(END, 6)

b6 = Button(win, text="6", command=add_6, height=2, width=5, font=("Tahoma", 15),background="#000000", foreground="white")
b6.place(x=170, y=180)


def add_mul() :
    en_value.insert(END, "*")

bmul = Button(win, text="*", command=add_mul, height=2, width=5, font=("Tahoma", 15),background="#000000", foreground="white")
bmul.place(x=250, y=180)


def add_1() :
    en_value.insert(END, 1)

b1 = Button(win, text="1", command=add_1, height=2, width=5, font=("Tahoma", 15),background="#000000", foreground="white")
b1.place(x=10, y=260)


def add_2() :
    en_value.insert(END, 2)

b2 = Button(win, text="2", command=add_2, height=2, width=5, font=("Tahoma", 15),background="#000000", foreground="white")
b2.place(x=90, y=260)


def add_3() :
    en_value.insert(END, 3)

b3 = Button(win, text="3", command=add_3, height=2, width=5, font=("Tahoma", 15),background="#000000", foreground="white")
b3.place(x=170, y=260)


def add_min() :
    en_value.insert(END, "-")

bmin = Button(win, text="-", command=add_min, height=2, width=5, font=("Tahoma", 15),background="#000000", foreground="white")
bmin.place(x=250, y=260)


def add_0() :
    en_value.insert(END, 0)

b0 = Button(win, text="0", command=add_0, height=2, width=5, font=("Tahoma", 15),background="#000000", foreground="white")
b0.place(x=90, y=340)


def add_plus() :
    en_value.insert(END, "+")

bplus = Button(win, text="+", command=add_plus, height=2, width=5, font=("Tahoma", 15),background="#000000", foreground="white")
bplus.place(x=250, y=340)


def add_root() :
    result = math.sqrt(float(en_value.get()))
    t_result.config(text=result)

broot = Button(win, text="sqr", command=add_root, height=2, width=5, font=("Tahoma", 15),background="#000000", foreground="white")
broot.place(x=10, y=340)


def add_ex() :
    en_value.insert(END, "**")

bplmin = Button(win, text="**", command=add_ex, height=2, width=5, font=("Tahoma", 15),background="#000000", foreground="white")
bplmin.place(x=170, y=340)

#---------------------------------------------------------

history = Listbox(win, height=12, width=27, font=("Tahoma", 12), background="#D8D8D8")
history.place(x=335, y=100)


def clear_his() :
    history.delete(0, END)

bcl_hi = Button(win, text="Clear history", command=clear_his, font=("Tahoma", 11), height=2, background="#000000", foreground="white")
bcl_hi.place(x=490, y=355)


def clear_selected() :
    history.delete(history.curselection())

bcl_se = Button(win, text="Clear selected history", command=clear_selected, font=("Tahoma", 11), height=2, background="#000000", foreground="white")
bcl_se.place(x=335, y=355)


mainloop()