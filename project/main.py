from tkinter import *
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from matplotlib import pyplot as plt
from db import init_db, add_transaction, get_all_transactions
from datetime import datetime
import matplotlib
matplotlib.use("TkAgg")

# Initialize DB
init_db()

# ---------------- GUI Setup ----------------
root = Tk()
root.title("Smart Expense Tracker")
root.geometry("700x500")
root.config(bg="#f0f0f0")

# ------------- Header ----------------
title = Label(root, text="💰 Smart Expense Tracker", font=("Helvetica", 20, "bold"), bg="#f0f0f0", fg="#2c3e50")
title.pack(pady=10)

# ------------- Input Frame ------------
input_frame = Frame(root, bg="#f0f0f0")
input_frame.pack(pady=10)

Label(input_frame, text="Date:", font=("Arial", 12), bg="#f0f0f0").grid(row=0, column=0, padx=5)
date_entry = DateEntry(input_frame, width=12, background='darkblue', foreground='white', borderwidth=2)
date_entry.grid(row=0, column=1, padx=5)

Label(input_frame, text="Amount:", font=("Arial", 12), bg="#f0f0f0").grid(row=0, column=2, padx=5)
amount_entry = Entry(input_frame)
amount_entry.grid(row=0, column=3, padx=5)

Label(input_frame, text="Category:", font=("Arial", 12), bg="#f0f0f0").grid(row=0, column=4, padx=5)
category_entry = Entry(input_frame)
category_entry.grid(row=0, column=5, padx=5)

type_var = StringVar(value="Expense")
Radiobutton(input_frame, text="Income", variable=type_var, value="Income", bg="#f0f0f0").grid(row=1, column=1)
Radiobutton(input_frame, text="Expense", variable=type_var, value="Expense", bg="#f0f0f0").grid(row=1, column=2)

def submit_transaction():
    try:
        date = date_entry.get()
        amount = float(amount_entry.get())
        category = category_entry.get()
        ttype = type_var.get()
        add_transaction(date, amount, category, ttype)
        messagebox.showinfo("Success", "Transaction Added Successfully!")
        refresh_data()
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid amount.")

Button(input_frame, text="Add Transaction", command=submit_transaction, bg="#2ecc71", fg="white", padx=10).grid(row=1, column=3, columnspan=2)

# ------------- Treeview Table --------------
tree_frame = Frame(root)
tree_frame.pack()

cols = ("ID", "Date", "Amount", "Category", "Type")
tree = ttk.Treeview(tree_frame, columns=cols, show='headings', height=10)
for col in cols:
    tree.heading(col, text=col)
    tree.column(col, width=100)
tree.pack(pady=10)

def refresh_data():
    for i in tree.get_children():
        tree.delete(i)
    for row in get_all_transactions():
        tree.insert('', 'end', values=row)

# ------------- Summary & Chart ------------
def show_summary():
    transactions = get_all_transactions()
    summary = {}
    for _, _, amt, cat, ttype in transactions:
        if ttype == "Expense":
            summary[cat] = summary.get(cat, 0) + amt

    if not summary:
        messagebox.showinfo("No Data", "No expense data to show!")
        return

    plt.figure(figsize=(6, 6))
    plt.pie(summary.values(), labels=summary.keys(), autopct="%1.1f%%", startangle=90)
    plt.title("Expense Breakdown by Category")
    plt.axis('equal')
    plt.show()

Button(root, text="Show Expense Summary", command=show_summary, bg="#3498db", fg="white").pack(pady=5)

# Load initial data
refresh_data()
root.mainloop()
