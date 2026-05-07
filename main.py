"""
Simple Task Manager Desktop Application
A beginner-friendly task manager using Tkinter and JSON storage.
"""

import tkinter as tk
from tkinter import messagebox
import json
from datetime import datetime, date
import os

# File to store tasks
TASKS_FILE = "tasks.json"

# Global list to store all tasks
tasks = []


def load_tasks():
    """Load tasks from JSON file when the app starts."""
    global tasks
    
    # Check if the file exists
    if os.path.exists(TASKS_FILE):
        try:
            with open(TASKS_FILE, "r") as file:
                tasks = json.load(file)
        except (json.JSONDecodeError, IOError):
            # If file is corrupted or unreadable, start fresh
            tasks = []
    else:
        tasks = []


def save_tasks():
    """Save all tasks to JSON file."""
    with open(TASKS_FILE, "w") as file:
        json.dump(tasks, file, indent=4)


def sort_tasks():
    """Sort tasks by deadline (nearest first)."""
    tasks.sort(key=lambda task: datetime.strptime(task["deadline"], "%Y-%m-%d"))


def get_deadline_status(deadline_str):
    """
    Calculate the status of a task based on its deadline.
    Returns a status string like 'OVERDUE', 'DUE TODAY', or '5 days left'.
    """
    deadline_date = datetime.strptime(deadline_str, "%Y-%m-%d").date()
    today = date.today()
    
    # Calculate difference in days
    days_diff = (deadline_date - today).days
    
    if days_diff < 0:
        return "OVERDUE"
    elif days_diff == 0:
        return "DUE TODAY"
    elif days_diff == 1:
        return "1 day left"
    else:
        return f"{days_diff} days left"


def validate_date(date_str):
    """
    Validate that the date string is in YYYY-MM-DD format.
    Returns True if valid, False otherwise.
    """
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def refresh_task_list():
    """Clear and repopulate the Listbox with current tasks."""
    # Clear the listbox
    task_listbox.delete(0, tk.END)
    
    # Sort tasks before displaying
    sort_tasks()
    
    # Add each task to the listbox
    for task in tasks:
        status = get_deadline_status(task["deadline"])
        
        # Format: Subject | Title | Deadline | Status
        display_text = f"{task['subject']} | {task['title']} | {task['deadline']} | {status}"
        
        task_listbox.insert(tk.END, display_text)
        
        # Color-code based on status
        index = task_listbox.size() - 1
        if status == "OVERDUE":
            task_listbox.itemconfig(index, fg="red")
        elif status == "DUE TODAY":
            task_listbox.itemconfig(index, fg="orange")


def clear_input_fields():
    """Clear all input entry boxes."""
    subject_entry.delete(0, tk.END)
    title_entry.delete(0, tk.END)
    deadline_entry.delete(0, tk.END)


def add_task():
    """Add a new task from the input fields."""
    # Get values from input fields
    subject = subject_entry.get().strip()
    title = title_entry.get().strip()
    deadline = deadline_entry.get().strip()
    
    # Validate that all fields are filled
    if not subject or not title or not deadline:
        messagebox.showerror("Error", "Please fill in all fields!")
        return
    
    # Validate date format
    if not validate_date(deadline):
        messagebox.showerror("Error", "Invalid date format!\nPlease use YYYY-MM-DD (e.g., 2026-12-31)")
        return
    
    # Create task dictionary
    new_task = {
        "subject": subject,
        "title": title,
        "deadline": deadline
    }
    
    # Add to tasks list
    tasks.append(new_task)
    
    # Save to JSON file
    save_tasks()
    
    # Refresh the display
    refresh_task_list()
    
    # Clear input fields
    clear_input_fields()
    
    # Show success message
    messagebox.showinfo("Success", "Task added successfully!")


def delete_task():
    """Delete the selected task from the list."""
    # Get the selected item index
    selection = task_listbox.curselection()
    
    # Check if something is selected
    if not selection:
        messagebox.showerror("Error", "Please select a task to delete!")
        return
    
    # Get the index of selected item
    index = selection[0]
    
    # Confirm deletion
    confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this task?")
    
    if confirm:
        # Remove from tasks list
        tasks.pop(index)
        
        # Save to JSON file
        save_tasks()
        
        # Refresh the display
        refresh_task_list()
        
        messagebox.showinfo("Success", "Task deleted successfully!")


def exit_app():
    """Exit the application."""
    # Save tasks before exiting (just in case)
    save_tasks()
    root.destroy()


# ==================== MAIN APPLICATION ====================

# Create the main window
root = tk.Tk()
root.title("Task Manager")
root.geometry("600x500")
root.resizable(False, False)

# ==================== INPUT SECTION ====================

# Frame for input fields
input_frame = tk.Frame(root, padx=10, pady=10)
input_frame.pack(fill=tk.X)

# Subject field
subject_label = tk.Label(input_frame, text="Subject:", width=10, anchor="w")
subject_label.grid(row=0, column=0, pady=5)
subject_entry = tk.Entry(input_frame, width=40)
subject_entry.grid(row=0, column=1, pady=5, padx=5)

# Title field
title_label = tk.Label(input_frame, text="Task Title:", width=10, anchor="w")
title_label.grid(row=1, column=0, pady=5)
title_entry = tk.Entry(input_frame, width=40)
title_entry.grid(row=1, column=1, pady=5, padx=5)

# Deadline field
deadline_label = tk.Label(input_frame, text="Deadline:", width=10, anchor="w")
deadline_label.grid(row=2, column=0, pady=5)
deadline_entry = tk.Entry(input_frame, width=40)
deadline_entry.grid(row=2, column=1, pady=5, padx=5)

# Hint label for date format
hint_label = tk.Label(input_frame, text="(Format: YYYY-MM-DD)", fg="gray")
hint_label.grid(row=2, column=2, padx=5)

# ==================== BUTTON SECTION ====================

# Frame for buttons
button_frame = tk.Frame(root, padx=10, pady=10)
button_frame.pack(fill=tk.X)

# Add Task button
add_button = tk.Button(button_frame, text="Add Task", width=15, command=add_task, bg="#4CAF50", fg="white")
add_button.pack(side=tk.LEFT, padx=5)

# Delete Task button
delete_button = tk.Button(button_frame, text="Delete Task", width=15, command=delete_task, bg="#f44336", fg="white")
delete_button.pack(side=tk.LEFT, padx=5)

# Exit button
exit_button = tk.Button(button_frame, text="Exit", width=15, command=exit_app, bg="#607D8B", fg="white")
exit_button.pack(side=tk.RIGHT, padx=5)

# ==================== TASK LIST SECTION ====================

# Label for task list
list_label = tk.Label(root, text="Your Tasks:", font=("Arial", 10, "bold"))
list_label.pack(anchor="w", padx=10, pady=(10, 0))

# Frame for listbox and scrollbar
list_frame = tk.Frame(root, padx=10, pady=5)
list_frame.pack(fill=tk.BOTH, expand=True)

# Scrollbar
scrollbar = tk.Scrollbar(list_frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

# Listbox to display tasks
task_listbox = tk.Listbox(
    list_frame,
    height=15,
    width=70,
    yscrollcommand=scrollbar.set,
    font=("Courier", 10),
    selectbackground="#2196F3",
    selectforeground="white"
)
task_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

# Connect scrollbar to listbox
scrollbar.config(command=task_listbox.yview)

# ==================== STATUS BAR ====================

status_label = tk.Label(root, text="Ready", bd=1, relief=tk.SUNKEN, anchor="w")
status_label.pack(side=tk.BOTTOM, fill=tk.X)

# ==================== INITIALIZATION ====================

# Load existing tasks from JSON file
load_tasks()

# Display tasks in the listbox
refresh_task_list()

# Start the application
root.mainloop()
