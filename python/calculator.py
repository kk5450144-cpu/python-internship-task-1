from numbers import Number
from tkinter import *
root= Tk()
root.title("my calculator")
#entry box
entry=Entry(root,width=20)
entry.grid(row=0, column=0, columnspan=4)
#function to handle button clicks
def button_click(number):
    current = entry.get()
    entry.delete(0, END)
    entry.insert(0, str(current) + str(number))
#function to create buttons
def create_button(number, row, column):

 Button(root,text=str(number),width=5,height=2,command=lambda:
        button_click(number)).grid(row=row,column=column)
 #number buttons
create_button(1, 4, 1)
create_button(2, 4, 2)
create_button(3, 4, 3)
create_button(4, 3, 1)
create_button(5, 3, 2)
create_button(6, 3, 3)
create_button(7, 2, 1)
create_button(8, 2, 2)
create_button(9, 2, 3)
create_button(00, 5, 2)
create_button(0, 5, 1)
create_button(".", 5, 3)
Button(root,text="/",width=5, height=2,command=lambda: button_click("/")).grid(row=1,column=4)
Button(root,text="*",width=5, height=2,command=lambda: button_click("*")).grid(row=2,column=4)
Button(root,text="-",width=5, height=2,command=lambda: button_click("-")).grid(row=3,column=4)
Button(root,text="+",width=5, height=2,command=lambda: button_click("+")).grid(row=4,column=4)
Button(root,text="%",width=5, height=2,command=lambda: button_click("%")).grid(row=1,column=2)  
def button_equal():
    expression=entry.get()

    result= eval(expression)
    entry.delete(0, END)
    entry.insert(0, str(result))
Button(
    root,text="=",width=5,height=2,command=button_equal).grid(row=5,column=4)

#clear button
def button_clear():
    entry.delete(0, END)

Button(root,text="C",width=5,height=2,command=button_clear).grid(row=1,column=1)

#backspace button
def button_backspace():
    current=entry.get()
    entry.delete(0, END)
    entry.insert(0, current[:-1])

Button(root,text="←",width=5,height=2,command=button_backspace).grid(row=1,column=3)
root.mainloop()
