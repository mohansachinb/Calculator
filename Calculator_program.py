from tkinter import *

# ---------------- Functions ---------------- #
equation = ""

def button_press(value):
    global equation
    if value == "%":
        equation += "/100"
    elif value == "×":
        equation += "*"
    elif value == "÷":
        equation += "/"
    else:
        equation += str(value)

    display.config(text=equation)


def clear():
    global equation
    equation = ""
    display.config(text="0")


def Equals():
    global equation
    try:
        result = str(eval(equation))
        display.config(text=result)
        equation = result
    except:
        display.config(text="Error")
        equation = ""


# ---------------- Window ---------------- #
window = Tk()
window.title("Calculator")
window.geometry("500x900")
window.configure(bg="#1b1b1b")
window.resizable(False, False)

display = Label(
    window,
    text="0",
    bg="#1b1b1b",
    fg="white",
    anchor="e",
    padx=20,
    font=("Segoe UI", 35)
)
display.pack(fill=X, pady=20)

frame = Frame(window, bg="#1b1b1b")
frame.pack()

# ---------------- Style ---------------- #
btn_bg = "#242424"
num_fg = "#d0d0d0"
op_fg = "#3ab4ff"
eq_fg = "#ff9d32"

font_num = ("Segoe UI", 24)
font_op = ("Segoe UI", 24)

def create(text, row, col, cmd, fg=num_fg,
           rowspan=1, columnspan=1,
           width=5, height=2):

    Button(
        frame,
        text=text,
        command=cmd,
        bg=btn_bg,
        fg=fg,
        activebackground="#333333",
        activeforeground=fg,
        relief=FLAT,
        bd=0,
        font=font_num,
        width=width,
        height=height
    ).grid(
        row=row,
        column=col,
        rowspan=rowspan,
        columnspan=columnspan,
        padx=8,
        pady=8,
        sticky="nsew"
    )


# ---------------- First Row ---------------- #

create("C",0,0,clear,eq_fg)
create("%",0,1,lambda:button_press("%"),op_fg)
create("×",0,2,lambda:button_press("×"),op_fg)
create("÷",0,3,lambda:button_press("÷"),op_fg)

# ---------------- Second Row ---------------- #

create("7",1,0,lambda:button_press(7))
create("8",1,1,lambda:button_press(8))
create("9",1,2,lambda:button_press(9))
create("+",1,3,lambda:button_press("+"),op_fg)

# ---------------- Third Row ---------------- #
create("4",2,0,lambda:button_press(4))
create("5",2,1,lambda:button_press(5))
create("6",2,2,lambda:button_press(6))
create("-",2,3,lambda:button_press("-"),op_fg)

# ---------------- Fourth Row ---------------- #
create("1",3,0,lambda:button_press(1))
create("2",3,1,lambda:button_press(2))
create("3",3,2,lambda:button_press(3))

Button(
    frame,
    text="=",
    command=Equals,
    bg=btn_bg,
    fg=eq_fg,
    relief=FLAT,
    bd=0,
    font=("Segoe UI",26,"bold"),
    width=5,
    height=6
).grid(row=3,column=3,rowspan=2,padx=8,pady=8,sticky="ns")

# ---------------- Last Row ---------------- #
Button(
    frame,
    text="0",
    command=lambda:button_press(0),
    bg=btn_bg,
    fg=num_fg,
    relief=FLAT,
    bd=0,
    font=font_num,
    width=13,
    height=2
).grid(row=4,column=0,columnspan=2,padx=8,pady=8,sticky="ew")

create(".",4,2,lambda:button_press("."))

for i in range(4):
    frame.grid_columnconfigure(i, weight=1)

window.mainloop()
