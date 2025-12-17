import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# --- DATABASE BACKEND ---
def connect_db():
    """Connects to database and creates table if missing."""
    conn = sqlite3.connect("students.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS student (
            id INTEGER PRIMARY KEY,
            name TEXT,
            roll TEXT,
            stream TEXT
        )
    """)
    conn.commit()
    conn.close()

def add_student_to_db(name, roll, stream):
    conn = sqlite3.connect("students.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO student VALUES (NULL, ?, ?, ?)", (name, roll, stream))
    conn.commit()
    conn.close()

def get_all_students():
    conn = sqlite3.connect("students.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM student")
    rows = cur.fetchall()
    conn.close()
    return rows

def delete_student_from_db(id):
    conn = sqlite3.connect("students.db")
    cur = conn.cursor()
    cur.execute("DELETE FROM student WHERE id=?", (id,))
    conn.commit()
    conn.close()

# --- GUI FRONTEND ---
def add_command():
    if name_val.get() == "" or roll_val.get() == "" or stream_val.get() == "":
        messagebox.showerror("Error", "Please fill all fields!")
        return
        
    add_student_to_db(name_val.get(), roll_val.get(), stream_val.get())
    messagebox.showinfo("Success", "Student Added Successfully")
    view_command() # Refresh table
    
    # Clear inputs
    entry_name.delete(0, tk.END)
    entry_roll.delete(0, tk.END)
    entry_stream.delete(0, tk.END)

def view_command():
    # 1. Clear existing table
    for row in tree.get_children():
        tree.delete(row)
    
    # 2. Fetch new data
    rows = get_all_students()
    
    # 3. Insert into table
    for row in rows:
        tree.insert("", tk.END, values=row)

def delete_command():
    try:
        selected_item = tree.selection()[0] # Get selected row
        data = tree.item(selected_item)['values']
        student_id = data[0] # The ID is the first column
        
        delete_student_from_db(student_id)
        view_command() # Refresh table
        messagebox.showinfo("Deleted", "Record Deleted Successfully")
    except IndexError:
        messagebox.showerror("Error", "Please select a row to delete.")

# --- MAIN WINDOW SETUP ---
window = tk.Tk()
window.title("🎓 Student Management System")
window.geometry("800x450")

# Initialize Database
connect_db()

# --- LEFT FRAME (Inputs) ---
frame_left = tk.Frame(window, bd=2, relief=tk.RIDGE, padx=20, pady=20)
frame_left.place(x=20, y=20, width=300, height=400)

tk.Label(frame_left, text="Manage Students", font=("Arial", 20, "bold")).pack(pady=10)

tk.Label(frame_left, text="Full Name", font=("Arial", 10)).pack(anchor="w")
name_val = tk.StringVar()
entry_name = tk.Entry(frame_left, textvariable=name_val)
entry_name.pack(fill=tk.X, pady=5)

tk.Label(frame_left, text="Roll Number", font=("Arial", 10)).pack(anchor="w")
roll_val = tk.StringVar()
entry_roll = tk.Entry(frame_left, textvariable=roll_val)
entry_roll.pack(fill=tk.X, pady=5)

tk.Label(frame_left, text="Stream (e.g., CS, IT)", font=("Arial", 10)).pack(anchor="w")
stream_val = tk.StringVar()
entry_stream = tk.Entry(frame_left, textvariable=stream_val)
entry_stream.pack(fill=tk.X, pady=5)

# Buttons
btn_frame = tk.Frame(frame_left)
btn_frame.pack(pady=20, fill=tk.X)

tk.Button(btn_frame, text="Add Student", bg="#4CAF50", fg="white", command=add_command).pack(fill=tk.X, pady=5)
tk.Button(btn_frame, text="Delete Selected", bg="#f44336", fg="white", command=delete_command).pack(fill=tk.X, pady=5)

# --- RIGHT FRAME (Table) ---
frame_right = tk.Frame(window, bd=2, relief=tk.RIDGE)
frame_right.place(x=340, y=20, width=440, height=400)

# Scrollbar
scroll_y = tk.Scrollbar(frame_right, orient=tk.VERTICAL)
tree = ttk.Treeview(frame_right, columns=("ID", "Name", "Roll", "Stream"), show="headings", yscrollcommand=scroll_y.set)

scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
scroll_y.config(command=tree.yview)

tree.heading("ID", text="ID")
tree.heading("Name", text="Name")
tree.heading("Roll", text="Roll No")
tree.heading("Stream", text="Stream")

tree.column("ID", width=30)
tree.column("Name", width=150)
tree.column("Roll", width=100)
tree.column("Stream", width=100)

tree.pack(fill=tk.BOTH, expand=True)

# Load initial data
view_command()

window.mainloop()