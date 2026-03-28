import tkinter as tk
from tkinter import messagebox

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("My Python To-Do List")
        self.root.geometry("400x450")

        # Define the list to store tasks
        self.tasks = []

        # UI Elements
        self.label = tk.Label(self.root, text="Enter Task Below:", font=("Arial", 12))
        self.label.pack(pady=10)

        self.task_entry = tk.Entry(self.root, width=30, font=("Arial", 12))
        self.task_entry.pack(pady=5)

        # Buttons
        self.add_button = tk.Button(self.root, text="Add Task", width=20, command=self.add_task, bg="#4caf50", fg="white")
        self.add_button.pack(pady=5)

        self.remove_button = tk.Button(self.root, text="Delete Selected", width=20, command=self.delete_task, bg="#f44336", fg="white")
        self.remove_button.pack(pady=5)

        # Listbox to show tasks
        self.tasks_listbox = tk.Listbox(self.root, width=40, height=10, font=("Arial", 11))
        self.tasks_listbox.pack(pady=10, padx=20)

        # Load existing tasks from file
        self.load_tasks()

    def add_task(self):
        task = self.task_entry.get()
        if task != "":
            self.tasks_listbox.insert(tk.END, task)
            self.task_entry.delete(0, tk.END)
            self.save_tasks()
        else:
            messagebox.showwarning("Warning", "You must enter a task!")

    def delete_task(self):
        try:
            selected_task_index = self.tasks_listbox.curselection()[0]
            self.tasks_listbox.delete(selected_task_index)
            self.save_tasks()
        except IndexError:
            messagebox.showwarning("Warning", "Please select a task to delete.")

    def save_tasks(self):
        # Saves current listbox items to a local text file
        tasks = self.tasks_listbox.get(0, tk.END)
        with open("tasks.txt", "w") as f:
            for item in tasks:
                f.write(item + "\n")

    def load_tasks(self):
        # Reads from the local file when the app starts
        try:
            with open("tasks.txt", "r") as f:
                for line in f:
                    self.tasks_listbox.insert(tk.END, line.strip())
        except FileNotFoundError:
            # If file doesn't exist yet, just pass
            pass

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()