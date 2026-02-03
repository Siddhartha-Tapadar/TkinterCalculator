from tkinter import *

expr = ""

def press(key):
    global expr
    expr += str(key)
    display.set(expr)

def equal():
    global expr
    try:
        display.set(str(eval(expr)))
        expr = ""
    except:
        display.set("Error")
        expr = ""

def clear():
    global expr
    expr = ""
    display.set("")

root = Tk()
root.title("Calculator")
root.geometry("400x400")
root.resizable(False, False)

display = StringVar()
Entry(root, textvariable=display, font=("Arial", 18), bd=8, relief=RIDGE, justify="right").grid(row=0, column=0, columnspan=4)

buttons = [
    ['7','8','9','/'],
    ['4','5','6','*'],
    ['1','2','3','-'],
    ['0','.','=','+']
]

for r, row in enumerate(buttons, start=1):
    for c, char in enumerate(row):
        if char == '=':
            Button(root, text=char, width=5, height=2, command=equal).grid(row=r, column=c)
        else:
            Button(root, text=char, width=5, height=2,
                   command=lambda ch=char: press(ch)).grid(row=r, column=c)

Button(root, text='C', width=22, height=2, command=clear, bg="lightgray").grid(row=5, column=0, columnspan=4)

root.mainloop()
