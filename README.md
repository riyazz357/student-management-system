# 🎓 Student Management System (Day 15)

The final project of the "15 Days, 15 Projects" Challenge. A robust CRUD application that allows administrators to store, view, and delete student records using a SQL database and a Graphical User Interface.

## 🚀 Features

* **Database Powered:** Uses `SQLite` to store thousands of records permanently.
* **Visual Dashboard:** Displays data in a clean Excel-style table (`Treeview`).
* **Admin Actions:**
    * **Add:** Insert new student details (Name, Roll No, Stream).
    * **Delete:** Remove records with a single click.
    * **Clear:** Reset input fields instantly.
* **Validation:** Prevents saving empty or invalid data.

## 🛠️ Tech Stack

* **Language:** Python 3.x
* **GUI:** `tkinter` (Frontend).
* **Database:** `sqlite3` (Backend - Built-in, no installation required).

## ⚙️ Installation

No external libraries required! Just Python.

## 🖥️ Usage

1.  **Run the App:**
    ```bash
    python main.py
    ```
2.  **Add Student:**
    * Fill in Name, Roll No, and Stream.
    * Click "Add Student".
3.  **Delete Student:**
    * Click a row in the table to select it.
    * Click "Delete Selected".

## 📂 Architecture

* **Frontend:** The Tkinter window handles user clicks.
* **Backend:** Python functions execute SQL queries (`INSERT`, `SELECT`, `DELETE`).
* **Storage:** Data is saved to `students.db` file automatically.