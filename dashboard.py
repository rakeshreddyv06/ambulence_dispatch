
# Ambulance Dispatch Dashboard

import tkinter as tk
from tkinter import ttk, messagebox

import main


root = tk.Tk()
root.title("Ambulance Dispatch System")
root.geometry("950x600")
root.configure(bg="#edf2f7")


# Heading
tk.Label(
    root,
    text="AMBULANCE DISPATCH SYSTEM",
    font=("Arial", 22, "bold"),
    bg="#17324d",
    fg="white",
    pady=18
).pack(fill="x")


# Dashboard statistics
stats = tk.Frame(root, bg="#edf2f7")
stats.pack(pady=15)

total_label = tk.Label(stats, bg="white", width=20, pady=12)
total_label.pack(side="left", padx=10)

available_label = tk.Label(stats, bg="white", width=20, pady=12)
available_label.pack(side="left", padx=10)

pending_label = tk.Label(stats, bg="white", width=20, pady=12)
pending_label.pack(side="left", padx=10)


# Patient registration form
form = tk.LabelFrame(
    root, text="Patient Registration",
    bg="white", padx=10, pady=10
)
form.pack(fill="x", padx=20, pady=10)


tk.Label(form, text="Patient Name", bg="white").grid(row=0, column=0)
name_entry = tk.Entry(form)
name_entry.grid(row=1, column=0, padx=8)

tk.Label(form, text="Location", bg="white").grid(row=0, column=1)
location_entry = tk.Entry(form)
location_entry.grid(row=1, column=1, padx=8)

tk.Label(form, text="X Coordinate", bg="white").grid(row=0, column=2)
x_entry = tk.Entry(form, width=10)
x_entry.grid(row=1, column=2, padx=8)

tk.Label(form, text="Y Coordinate", bg="white").grid(row=0, column=3)
y_entry = tk.Entry(form, width=10)
y_entry.grid(row=1, column=3, padx=8)

tk.Label(form, text="Priority", bg="white").grid(row=0, column=4)

priority_box = ttk.Combobox(
    form,
    values=["Critical", "Moderate", "Low"],
    state="readonly",
    width=12
)
priority_box.grid(row=1, column=4, padx=8)
priority_box.set("Critical")


# Tables
tables = tk.Frame(root, bg="#edf2f7")
tables.pack(fill="both", expand=True, padx=20, pady=10)

left = tk.LabelFrame(tables, text="Ambulance Status", bg="white")
left.pack(side="left", fill="both", expand=True, padx=8)

ambulance_table = ttk.Treeview(
    left,
    columns=("ID", "Location", "Status"),
    show="headings"
)

for col in ("ID", "Location", "Status"):
    ambulance_table.heading(col, text=col)
    ambulance_table.column(col, anchor="center")

ambulance_table.pack(fill="both", expand=True, padx=8, pady=8)


right = tk.LabelFrame(tables, text="Emergency Requests", bg="white")
right.pack(side="right", fill="both", expand=True, padx=8)

request_table = ttk.Treeview(
    right,
    columns=("ID", "Name", "Priority", "Location"),
    show="headings"
)

for col in ("ID", "Name", "Priority", "Location"):
    request_table.heading(col, text=col)
    request_table.column(col, anchor="center")

request_table.pack(fill="both", expand=True, padx=8, pady=8)


# Refresh dashboard
def refresh():

    all_ambulances = main.get_ambulances()
    all_requests = main.get_requests()

    total_label.config(
        text=f"Total Ambulances: {len(all_ambulances)}"
    )

    available_label.config(
        text="Available: " + str(
            sum(1 for a in all_ambulances
                if a["status"] == "Available")
        )
    )

    pending_label.config(
        text=f"Pending Requests: {len(all_requests)}"
    )

    for item in ambulance_table.get_children():
        ambulance_table.delete(item)

    for a in all_ambulances:
        ambulance_table.insert(
            "", "end",
            values=(
                a["id"],
                f'({a["x"]}, {a["y"]})',
                a["status"]
            )
        )

    for item in request_table.get_children():
        request_table.delete(item)

    for p in all_requests:
        request_table.insert(
            "", "end",
            values=(
                p["id"], p["name"],
                p["priority"], p["location"]
            )
        )


# Register patient
def register():

    name = name_entry.get().strip()
    location = location_entry.get().strip()
    priority = priority_box.get()

    if not name or not location or not x_entry.get().strip() or not y_entry.get().strip():
        messagebox.showerror("Error", "Fill all details!")
        return

    try:
        x = int(x_entry.get())
        y = int(y_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Enter valid coordinates!")
        return

    result = main.register_patient(
        name, location, x, y, priority
    )

    name_entry.delete(0, tk.END)
    location_entry.delete(0, tk.END)
    x_entry.delete(0, tk.END)
    y_entry.delete(0, tk.END)

    refresh()
    messagebox.showinfo("Registration", result)


# Dispatch ambulance
def dispatch():

    result = main.dispatch_ambulance()

    refresh()
    messagebox.showinfo("Dispatch Result", result)


# Complete trip
def complete():

    selected = ambulance_table.selection()

    if not selected:
        messagebox.showwarning(
            "Notice", "Select an ambulance!"
        )
        return

    ambulance_id = int(
        ambulance_table.item(selected[0])["values"][0]
    )

    result = main.complete_trip(ambulance_id)

    refresh()
    messagebox.showinfo("Trip Status", result)


# Buttons
buttons = tk.Frame(root, bg="#edf2f7")
buttons.pack(pady=12)

tk.Button(
    buttons, text="Register Emergency",
    command=register, bg="#2563eb",
    fg="white", padx=12, pady=8
).pack(side="left", padx=8)

tk.Button(
    buttons, text="Dispatch Ambulance",
    command=dispatch, bg="#dc2626",
    fg="white", padx=12, pady=8
).pack(side="left", padx=8)

tk.Button(
    buttons, text="Complete Trip",
    command=complete, bg="#15803d",
    fg="white", padx=12, pady=8
).pack(side="left", padx=8)


refresh()
root.mainloop()
