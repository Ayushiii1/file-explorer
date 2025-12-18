import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox
# Create the main window
root = tk.Tk()
root.title("Simple File Explorer")  # Set title
root.geometry("700x500")  # Set size
root.resizable(False, False)  # Prevent resizing

# Run the application
root.mainloop()
def browse_directory():
    folder = filedialog.askdirectory()
    if folder:
        path_var.set(folder)  # Store selected path
        list_files(folder)    # Show files in UI

def list_files(folder):
    file_list.delete(0, tk.END)  # Clear previous list
    for file in os.listdir(folder):
        file_list.insert(tk.END, file)  # Add files to the listbox

path_var = tk.StringVar()

# Browse Button
browse_button = tk.Button(root, text="Browse Folder", command=browse_directory)
browse_button.pack()

# Listbox to display files
file_list = tk.Listbox(root, width=80, height=20)
file_list.pack()
def copy_file():
    selected_file = file_list.get(tk.ACTIVE)
    source = os.path.join(path_var.get(), selected_file)
    destination = filedialog.askdirectory()
    if destination:
        shutil.copy(source, destination)
        messagebox.showinfo("Success", "File copied successfully!")
def move_file():
    selected_file = file_list.get(tk.ACTIVE)
    source = os.path.join(path_var.get(), selected_file)
    destination = filedialog.askdirectory()
    if destination:
        shutil.move(source, destination)
        list_files(path_var.get())  # Refresh list
        messagebox.showinfo("Success", "File moved successfully!")
def delete_file():
    selected_file = file_list.get(tk.ACTIVE)
    file_path = os.path.join(path_var.get(), selected_file)
    os.remove(file_path)
    list_files(path_var.get())  # Refresh list
    messagebox.showinfo("Success", "File deleted successfully!")
copy_button = tk.Button(root, text="Copy", command=copy_file)
copy_button.pack()

move_button = tk.Button(root, text="Move", command=move_file)
move_button.pack()

delete_button = tk.Button(root, text="Delete", command=delete_file)
delete_button.pack()
