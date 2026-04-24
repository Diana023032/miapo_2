# calculator.py - базовая версия
from tkinter import *

def main():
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
