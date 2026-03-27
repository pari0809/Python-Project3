# Import tkinter to create GUI apps
import tkinter as tk
from tkinter import filedialog , messagebox

# Main window code
root= tk.Tk() 
root.title("Simple Text Editor")
root.geometry("800x500")

# Create text area
text= tk.Text(
    root,
    wrap=tk.WORD,
    font=("Helvetica",12)
)

text.pack(expand= True , fill= tk.BOTH)

# Main logic starts now

# Function 1 - to create new file
def new_file():
    text.delete(1.0,tk.END)

# Function 2 - to open new file
def open_file():
    # open file dialogue
    file_path= filedialog.askopenfilename(
        defaultextension=".txt",
        filetypes=[("Text File","*.txt")]
    )
    if file_path:
        # open file
        with open(file_path,"r") as file:
            text.delete(1.0,tk.END)
            text.insert(tk.END,file.read())

# Function 3 - save the file
def save_file():
    # open save file dialogue
    file_path=filedialog.asksaveasfilename(
        defaultextension= ".txt",
        filetypes=[("Text Files","*.txt")]
    )
    if file_path:
        with open(file_path,"w")as file:
            file.write(text.get(1.0,tk.END))

    messagebox.showinfo("Info", " File Saved Successfully")

# Menu
menu= tk.Menu(root)
root.config(menu=menu)
file_menu= tk.Menu(menu)

# add file menu to menu box
menu.add_cascade(label="File", menu=file_menu)

# add New, Open , Save , Exit file 
file_menu.add_command(label="New",command=new_file)
file_menu.add_command(label="Open",command=open_file)
file_menu.add_command(label="Save",command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit",command=root.quit)

# Starts and keeps the window open
root.mainloop()