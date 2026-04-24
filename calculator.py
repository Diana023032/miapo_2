from tkinter import *

def add_digit(digit):
    global expression
    input_field['state'] = "normal"
    expression += digit
    input_field.insert(END, digit)
    input_field['state'] = "readonly"

def calculate():
    global expression
    try:
        input_field['state'] = "normal"
        result = str(eval(expression))
        input_field.delete(0, END)
        input_field.insert(0, result)
        expression = result
        input_field['state'] = "readonly"
    except ZeroDivisionError:
        input_field['state'] = "normal"
        input_field.delete(0, END)
        input_field.insert(0, 'Ошибка (деление на 0)')
        expression = ""
        input_field['state'] = "readonly"
    except Exception:
        input_field['state'] = "normal"
        input_field.delete(0, END)
        input_field.insert(0, 'Ошибка')
        expression = ""
        input_field['state'] = "readonly"

def clear():
    global expression
    expression = ""
    input_field['state'] = "normal"
    input_field.delete(0, END)
    input_field['state'] = "readonly"

def btn_click(item):
    if item == '=':
        calculate()
    elif item == 'C':
        clear()
    else:
        add_digit(item)

root = Tk()
root.geometry("268x288")
root.resizable(0, 0)
root.title("КалькультоР")

frame_input = Frame(root)
frame_input.grid(row=0, column=0, columnspan=4, sticky="nsew")
input_field = Entry(frame_input, font="Arial 15 bold", width=24, state="readonly")
input_field.pack(fill=BOTH)

expression = ''

buttons = (('7', '8', '9', '/'),
           ('4', '5', '6', '*'),
           ('1', '2', '3', '-'),
           ('0', '.', '=', '+'))

Button(root, text='C', font="Arial 10 bold", command=lambda: btn_click('C')).grid(
    row=1, column=3, sticky="nsew")

for row in range(4):
    for col in range(4):
        Button(root, text=buttons[row][col], font="Arial 10 bold",
               command=lambda row=row, col=col: btn_click(buttons[row][col])).grid(
            row=row + 2, column=col, sticky="nsew", padx=1, pady=1)

for i in range(4):
    root.grid_columnconfigure(i, weight=1)
for i in range(6):
    root.grid_rowconfigure(i, weight=1)

root.mainloop()
