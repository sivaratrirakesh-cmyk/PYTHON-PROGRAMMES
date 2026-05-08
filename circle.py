import tkinter as tk
root = tk.Tk()
root.title("simple GUT")

root.geometry("300x200")

label = tk.label(root,text="hello GUI")
label.pack()

root.mainloop()