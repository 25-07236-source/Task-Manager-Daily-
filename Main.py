import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import json
import os

tasks = []
FILE_NAME = "tasks.json"

def load_tasks():
    global tasks

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            data = json.load(file)

            for task in data:
                tasks.append({
                    "subject": task["subject"],
                    "title": task["title"],
                    "deadline": datetime.strptime(task["deadline"], "%Y-%m-%d")
                })

def save_tasks():
    data = []

    for task in tasks:
        data.append({
            "subject": task["subject"],
            "title": task["title"],
            "deadline": task["deadline"].strftime("%Y-%m-%d")
        })

    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

def refresh_tasks():
    task_listbox.delete(0, tk.END)

    today = datetime.now()

    sorted_tasks = sorted(tasks, key=lambda x: x["deadline"])

    for task in sorted_tasks:
        days_left = (task["deadline"] - today).days

        if days_left < 0:
            status = "OVERDUE"
        elif days_left == 0:
            status = "DUE TODAY"
        else:
            status = f"{days_left} days left"

        display_text = (
            f"{task['subject']} | "
            f"{task['title']} | "
            f"{task['deadline'].date()} | "
            f"{status}"
        )

        task_listbox.insert(tk.END, display_text)

def add_task():
    subject = subject_entry.get()
    title = title_entry.get()
    deadline = deadline_entry.get()

    if not subject or not title or not deadline:
        messagebox.showerror("Error", "Please fill all fields.")
        return

    try:
        deadline_date = datetime.strptime(deadline, "%Y-%m-%d")
    except ValueError:
        messagebox.showerror(
            "Error",
            "Invalid date format!\nUse YYYY-MM-DD"
        )
        return

    tasks.append({
        "subject": subject,
        "title": title,
        "deadline": deadline_date
    })

    save_tasks()
    refresh_tasks()

    subject_entry.delete(0, tk.END)
    title_entry.delete(0, tk.END)
    deadline_entry.delete(0, tk.END)

    messagebox.showinfo("Success", "Task added successfully!")

def delete_task():
    selected = task_listbox.curselection()

    if not selected:
        messagebox.showerror("Error", "Please select a task.")
        return

    sorted_tasks = sorted(tasks, key=lambda x: x["deadline"])

    selected_task = sorted_tasks[selected[0]]

    tasks.remove(selected_task)

    save_tasks()
    refresh_tasks()

    messagebox.showinfo("Success", "Task deleted successfully!")

root = tk.Tk()
root.title("Task Manager")
root.geometry("600x400")

tk.Label(root, text="Subject").pack(pady=5)
subject_entry = tk.Entry(root, width=40)
subject_entry.pack()

tk.Label(root, text="Task Title").pack(pady=5)
title_entry = tk.Entry(root, width=40)
title_entry.pack()

tk.Label(root, text="Deadline (YYYY-MM-DD)").pack(pady=5)
deadline_entry = tk.Entry(root, width=40)
deadline_entry.pack()

button_frame = tk.Frame(root)
button_frame.pack(pady=10)

add_button = tk.Button(
    button_frame,
    text="Add Task",
    width=15,
    command=add_task
)
add_button.grid(row=0, column=0, padx=5)

delete_button = tk.Button(
    button_frame,
    text="Delete Task",
    width=15,
    command=delete_task
)
delete_button.grid(row=0, column=1, padx=5)

exit_button = tk.Button(
    button_frame,
    text="Exit",
    width=15,
    command=root.quit
)
exit_button.grid(row=0, column=2, padx=5)

list_frame = tk.Frame(root)
list_frame.pack(pady=10)

scrollbar = tk.Scrollbar(list_frame)

task_listbox = tk.Listbox(
    list_frame,
    width=80,
    height=12,
    yscrollcommand=scrollbar.set
)

scrollbar.config(command=task_listbox.yview)

scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
task_listbox.pack(side=tk.LEFT)

load_tasks()
refresh_tasks()

root.mainloop()

