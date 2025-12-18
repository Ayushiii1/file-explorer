# Modified File Explorer with improved UI, search, and paste functionality
modified_code = """\
import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox

# Create main window
root = tk.Tk()
root.title("Advanced File Explorer")
root.geometry("800x600")
root.resizable(False, False)

# Function to browse directory
def browse_directory():
    folder = filedialog.askdirectory()
    if folder:
        path_var.set(folder)
        list_files(folder)

# Function to list files in selected directory
def list_files(folder, search_term=""):
    file_list.delete(0, tk.END)
    for file in os.listdir(folder):
        if search_term.lower() in file.lower():
            file_list.insert(tk.END, file)

# Function to copy a file (stores file path for pasting later)
def copy_file():
    global copied_file
    selected_file = file_list.get(tk.ACTIVE)
    copied_file = os.path.join(path_var.get(), selected_file)
    messagebox.showinfo("Success", "File copied to clipboard!")

# Function to paste a copied file
def paste_file():
    if copied_file:
        destination = path_var.get()
        shutil.copy(copied_file, destination)
        list_files(destination)
        messagebox.showinfo("Success", "File pasted successfully!")

# Function to move a file
def move_file():
    selected_file = file_list.get(tk.ACTIVE)
    source = os.path.join(path_var.get(), selected_file)
    destination = filedialog.askdirectory()
    if destination:
        shutil.move(source, destination)
        list_files(path_var.get())
        messagebox.showinfo("Success", "File moved successfully!")

# Function to delete a file
def delete_file():
    selected_file = file_list.get(tk.ACTIVE)
    file_path = os.path.join(path_var.get(), selected_file)
    os.remove(file_path)
    list_files(path_var.get())
    messagebox.showinfo("Success", "File deleted successfully!")

# Function to search files
def search_files():
    search_term = search_entry.get()
    list_files(path_var.get(), search_term)

# UI Components
path_var = tk.StringVar()
copied_file = ""

# Browse Button
browse_button = tk.Button(root, text="Browse Folder", command=browse_directory)
browse_button.pack(pady=5)

# Search Bar
search_entry = tk.Entry(root, width=50)
search_entry.pack(pady=5)
search_button = tk.Button(root, text="Search", command=search_files)
search_button.pack(pady=5)

# Listbox to display files
file_list = tk.Listbox(root, width=100, height=20)
file_list.pack(pady=5)

# Buttons for file operations
copy_button = tk.Button(root, text="Copy", command=copy_file)
copy_button.pack(side=tk.LEFT, padx=10, pady=5)

paste_button = tk.Button(root, text="Paste", command=paste_file)
paste_button.pack(side=tk.LEFT, padx=10, pady=5)

move_button = tk.Button(root, text="Move", command=move_file)
move_button.pack(side=tk.LEFT, padx=10, pady=5)

delete_button = tk.Button(root, text="Delete", command=delete_file)
delete_button.pack(side=tk.LEFT, padx=10, pady=5)

# Run the application
root.mainloop()
"""

# Save the modified script
modified_file_path = "/mnt/data/file_explorer_advanced.py"
with open(modified_file_path, "w") as f:
    f.write(modified_code)

# Create a new ZIP file with the modified script
modified_zip_path = "/mnt/data/file_explorer_advanced.zip"
with zipfile.ZipFile(modified_zip_path, "w") as zipf:
    zipf.write(modified_file_path, arcname="file_explorer_advanced.py")

# Return the path to the modified ZIP file
modified_zip_path
