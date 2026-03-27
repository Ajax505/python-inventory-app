import tkinter as tk
from tkinter import messagebox
import datetime
import sys
import json
import subprocess

# -------- GET CURRENT USER --------
try:
    current_user = sys.argv[1]
except:
    current_user = "Guest"

# -------- LOAD TASKS --------
try:
    with open(f"{current_user}_tasks.json", "r") as f:
        tasks = json.load(f)
except:
    tasks = []

# -------- SAVE TASKS --------
def save_tasks():
    with open(f"{current_user}_tasks.json", "w") as f:
        json.dump(tasks, f, indent=4)

# -------- GO BACK TO LOGIN --------
def go_back():
    root.destroy()
    subprocess.Popen(["python", "login.py"])  # change if your login file has another name

# -------- ADD TASK --------
def add_task():
    subject = subject_entry.get()
    assignment = assignment_entry.get()
    deadline = deadline_entry.get()

    try:
        datetime.datetime.strptime(deadline, "%Y-%m-%d")
    except:
        messagebox.showerror("Error", "Enter date in YYYY-MM-DD format")
        return

    tasks.append({
        "subject": subject,
        "assignment": assignment,
        "deadline": deadline
    })

    save_tasks()
    update_task_list()

    subject_entry.delete(0, tk.END)
    assignment_entry.delete(0, tk.END)
    deadline_entry.delete(0, tk.END)

# -------- UPDATE TASK LIST --------
def update_task_list():
    task_list.delete(0, tk.END)

    sorted_tasks = sorted(tasks, key=lambda x: x['deadline'])

    for task in sorted_tasks:
        deadline_date = datetime.datetime.strptime(task['deadline'], "%Y-%m-%d")
        days_left = (deadline_date - datetime.datetime.now()).days

        if days_left < 0:
            reminder = "❌ Overdue"
        elif days_left <= 2:
            reminder = "⚠️ Due soon!"
        else:
            reminder = ""

        task_list.insert(
            tk.END,
            f"{task['subject']} - {task['assignment']} | {task['deadline']} {reminder}"
        )

# -------- GENERATE SCHEDULE --------
def generate_schedule():
    schedule_box.delete("1.0", tk.END)

    for task in tasks:
        deadline_date = datetime.datetime.strptime(task['deadline'], "%Y-%m-%d")
        days_left = (deadline_date - datetime.datetime.now()).days

        if days_left > 0:
            hours = max(1, 5 - days_left)
            schedule_box.insert(
                tk.END,
                f"Study {task['subject']} {hours} hrs daily until {task['deadline']}\n"
            )
        else:
            schedule_box.insert(
                tk.END,
                f"{task['subject']} is overdue. Catch up immediately!\n"
            )

# -------- GUI --------
root = tk.Tk()
root.title(f"Welcome {current_user}")
root.geometry("500x600")

# -------- HEADER (WITH BACK BUTTON) --------
header = tk.Frame(root, bg="#1e1e2f", height=40)
header.pack(fill="x")

back_btn = tk.Button(
    header,
    text="← Back",
    font=("Arial", 12, "bold"),
    bg="#1e1e2f",
    fg="white",
    bd=0,
    command=go_back
)
back_btn.pack(side="left", padx=10, pady=5)

tk.Label(root, text="Study Organizer", font=("Arial", 18)).pack(pady=10)

subject_entry = tk.Entry(root)
subject_entry.pack(pady=5)
subject_entry.insert(0, "Subject")

assignment_entry = tk.Entry(root)
assignment_entry.pack(pady=5)
assignment_entry.insert(0, "Assignment")

deadline_entry = tk.Entry(root)
deadline_entry.pack(pady=5)
deadline_entry.insert(0, "YYYY-MM-DD")

tk.Button(root, text="Add Task", command=add_task).pack(pady=5)

task_list = tk.Listbox(root, width=60)
task_list.pack(pady=10)

tk.Button(root, text="Generate Study Schedule", command=generate_schedule).pack(pady=5)

schedule_box = tk.Text(root, height=10)
schedule_box.pack(pady=10)

# Load existing tasks
update_task_list()

root.mainloop()