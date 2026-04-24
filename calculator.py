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

def btn_click(item):
    if item == '=':
        calculate()
    elif item == 'C':
        clear()
    else:
        add_digit(item)

def main():
    global input_field
    root = Tk()
    root.geometry("268x288")
    root.resizable(0, 0)
    root.title("КалькультоР")
    
    frame_input = Frame(root)
    frame_input.grid(row=0, column=0, columnspan=4, sticky="nsew")
    input_field = Entry(frame_input, font="Arial 15 bold", width=24, state="readonly")
    input_field.pack(fill=BOTH)
    
    root.mainloop()

if __name__ == "__main__":
    main()
