import tkinter as tk
from tkinter import ttk


def show_dark_warning(parent, title, message):
    dialog = tk.Toplevel(parent)
    dialog.title(title)
    dialog.geometry("400x150")
    dialog.transient(parent)
    dialog.grab_set()
    dialog.configure(bg="#2b2b2b")

    tk.Label(
        dialog,
        text=message,
        bg="#2b2b2b",
        fg="#e0e0e0",
        wraplength=350,
        font=("Arial", 11),
    ).pack(pady=20)

    tk.Button(
        dialog,
        text="OK",
        command=dialog.destroy,
        bg="#FF9800",
        fg="white",
        font=("Arial", 10),
        width=10,
    ).pack(pady=10)

    dialog.update_idletasks()
    parent_x = parent.winfo_x()
    parent_y = parent.winfo_y()
    parent_width = parent.winfo_width()
    parent_height = parent.winfo_height()
    x = parent_x + (parent_width - 400) // 2
    y = parent_y + (parent_height - 150) // 2
    dialog.geometry(f"400x150+{x}+{y}")

    dialog.wait_window()


class DateEditDialog:
    def __init__(self, parent, title, current_date=""):
        self.result = None

        self.dialog = tk.Toplevel(parent)
        self.dialog.title(title)
        self.dialog.geometry("350x150")
        self.dialog.transient(parent)
        self.dialog.grab_set()

        self.dialog.update_idletasks()
        parent_x = parent.winfo_x()
        parent_y = parent.winfo_y()
        parent_width = parent.winfo_width()
        parent_height = parent.winfo_height()
        x = parent_x + (parent_width - 350) // 2
        y = parent_y + (parent_height - 150) // 2
        self.dialog.geometry(f"350x150+{x}+{y}")

        bg_color = "#2b2b2b"
        fg_color = "#e0e0e0"
        entry_bg = "#3c3c3c"

        self.dialog.configure(bg=bg_color)

        tk.Label(
            self.dialog,
            text="Date (YYYY-MM-DD):",
            bg=bg_color,
            fg=fg_color,
            font=("Arial", 11),
        ).pack(pady=10)
        self.date_entry = tk.Entry(
            self.dialog,
            width=30,
            bg=entry_bg,
            fg=fg_color,
            insertbackground=fg_color,
            font=("Arial", 11),
        )
        self.date_entry.pack(pady=5)
        self.date_entry.insert(0, current_date)
        self.date_entry.focus()

        btn_frame = tk.Frame(self.dialog, bg=bg_color)
        btn_frame.pack(pady=15)

        tk.Button(
            btn_frame,
            text="Save",
            command=self.ok,
            width=10,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 10),
        ).pack(side="left", padx=5)
        tk.Button(
            btn_frame,
            text="Cancel",
            command=self.cancel,
            width=10,
            bg="#F44336",
            fg="white",
            font=("Arial", 10),
        ).pack(side="left", padx=5)

        self.dialog.bind("<Return>", lambda e: self.ok())
        self.dialog.wait_window()

    def ok(self):
        date = self.date_entry.get().strip()
        if not date:
            return
        self.result = date
        self.dialog.destroy()

    def cancel(self):
        self.dialog.destroy()


class PriorityEditDialog:
    def __init__(self, parent, title, current_priority="Medium"):
        self.result = None

        self.dialog = tk.Toplevel(parent)
        self.dialog.title(title)
        self.dialog.geometry("300x150")
        self.dialog.transient(parent)
        self.dialog.grab_set()

        self.dialog.update_idletasks()
        parent_x = parent.winfo_x()
        parent_y = parent.winfo_y()
        parent_width = parent.winfo_width()
        parent_height = parent.winfo_height()
        x = parent_x + (parent_width - 300) // 2
        y = parent_y + (parent_height - 150) // 2
        self.dialog.geometry(f"300x150+{x}+{y}")

        bg_color = "#2b2b2b"
        fg_color = "#e0e0e0"

        self.dialog.configure(bg=bg_color)

        tk.Label(
            self.dialog, text="Select Priority:", bg=bg_color, fg=fg_color, font=("Arial", 11)
        ).pack(pady=10)

        self.priority_var = tk.StringVar(value=current_priority)
        priority_combo = ttk.Combobox(
            self.dialog,
            textvariable=self.priority_var,
            values=["High", "Medium", "Low"],
            width=20,
            font=("Arial", 11),
            state="readonly",
        )
        priority_combo.pack(pady=5)
        priority_combo.focus()

        btn_frame = tk.Frame(self.dialog, bg=bg_color)
        btn_frame.pack(pady=15)

        tk.Button(
            btn_frame,
            text="Save",
            command=self.ok,
            width=10,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 10),
        ).pack(side="left", padx=5)
        tk.Button(
            btn_frame,
            text="Cancel",
            command=self.cancel,
            width=10,
            bg="#F44336",
            fg="white",
            font=("Arial", 10),
        ).pack(side="left", padx=5)

        self.dialog.bind("<Return>", lambda e: self.ok())
        self.dialog.wait_window()

    def ok(self):
        self.result = self.priority_var.get()
        self.dialog.destroy()

    def cancel(self):
        self.dialog.destroy()


class StatusEditDialog:
    def __init__(self, parent, title, current_status="Not started"):
        self.result = None

        self.dialog = tk.Toplevel(parent)
        self.dialog.title(title)
        self.dialog.geometry("300x150")
        self.dialog.transient(parent)
        self.dialog.grab_set()

        self.dialog.update_idletasks()
        parent_x = parent.winfo_x()
        parent_y = parent.winfo_y()
        parent_width = parent.winfo_width()
        parent_height = parent.winfo_height()
        x = parent_x + (parent_width - 300) // 2
        y = parent_y + (parent_height - 150) // 2
        self.dialog.geometry(f"300x150+{x}+{y}")

        bg_color = "#2b2b2b"
        fg_color = "#e0e0e0"

        self.dialog.configure(bg=bg_color)

        tk.Label(
            self.dialog, text="Select Status:", bg=bg_color, fg=fg_color, font=("Arial", 11)
        ).pack(pady=10)

        self.status_var = tk.StringVar(value=current_status)
        status_combo = ttk.Combobox(
            self.dialog,
            textvariable=self.status_var,
            values=["Not started", "In progress", "Completed"],
            width=20,
            font=("Arial", 11),
            state="readonly",
        )
        status_combo.pack(pady=5)
        status_combo.focus()

        btn_frame = tk.Frame(self.dialog, bg=bg_color)
        btn_frame.pack(pady=15)

        tk.Button(
            btn_frame,
            text="Save",
            command=self.ok,
            width=10,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 10),
        ).pack(side="left", padx=5)
        tk.Button(
            btn_frame,
            text="Cancel",
            command=self.cancel,
            width=10,
            bg="#F44336",
            fg="white",
            font=("Arial", 10),
        ).pack(side="left", padx=5)

        self.dialog.bind("<Return>", lambda e: self.ok())
        self.dialog.wait_window()

    def ok(self):
        self.result = self.status_var.get()
        self.dialog.destroy()

    def cancel(self):
        self.dialog.destroy()


class AssignmentDialog:
    def __init__(self, parent, title, assignment=None):
        self.result = None

        self.dialog = tk.Toplevel(parent)
        self.dialog.title(title)
        self.dialog.geometry("400x300")
        self.dialog.transient(parent)
        self.dialog.grab_set()

        self.dialog.update_idletasks()
        parent_x = parent.winfo_x()
        parent_y = parent.winfo_y()
        parent_width = parent.winfo_width()
        parent_height = parent.winfo_height()
        x = parent_x + (parent_width - 400) // 2
        y = parent_y + (parent_height - 300) // 2
        self.dialog.geometry(f"400x300+{x}+{y}")

        bg_color = "#2b2b2b"
        fg_color = "#e0e0e0"
        entry_bg = "#3c3c3c"

        self.dialog.configure(bg=bg_color)

        tk.Label(self.dialog, text="Course:", bg=bg_color, fg=fg_color).grid(
            row=0, column=0, padx=10, pady=10, sticky="e"
        )
        self.course_entry = tk.Entry(
            self.dialog, width=30, bg=entry_bg, fg=fg_color, insertbackground=fg_color
        )
        self.course_entry.grid(row=0, column=1, padx=10, pady=10)

        tk.Label(self.dialog, text="Assignment Name:", bg=bg_color, fg=fg_color).grid(
            row=1, column=0, padx=10, pady=10, sticky="e"
        )
        self.name_entry = tk.Entry(
            self.dialog, width=30, bg=entry_bg, fg=fg_color, insertbackground=fg_color
        )
        self.name_entry.grid(row=1, column=1, padx=10, pady=10)

        tk.Label(self.dialog, text="Due Date (YYYY-MM-DD):", bg=bg_color, fg=fg_color).grid(
            row=2, column=0, padx=10, pady=10, sticky="e"
        )
        self.due_date_entry = tk.Entry(
            self.dialog, width=30, bg=entry_bg, fg=fg_color, insertbackground=fg_color
        )
        self.due_date_entry.grid(row=2, column=1, padx=10, pady=10)

        tk.Label(self.dialog, text="Priority:", bg=bg_color, fg=fg_color).grid(
            row=3, column=0, padx=10, pady=10, sticky="e"
        )
        self.priority_var = tk.StringVar(value="Medium")
        priority_combo = ttk.Combobox(
            self.dialog,
            textvariable=self.priority_var,
            values=["High", "Medium", "Low"],
            width=27,
            state="readonly",
        )
        priority_combo.grid(row=3, column=1, padx=10, pady=10)

        tk.Label(self.dialog, text="Status:", bg=bg_color, fg=fg_color).grid(
            row=4, column=0, padx=10, pady=10, sticky="e"
        )
        self.status_var = tk.StringVar(value="Not started")
        status_combo = ttk.Combobox(
            self.dialog,
            textvariable=self.status_var,
            values=["Not started", "In progress", "Completed"],
            width=27,
            state="readonly",
        )
        status_combo.grid(row=4, column=1, padx=10, pady=10)

        if assignment:
            self.course_entry.insert(0, assignment.course)
            self.name_entry.insert(0, assignment.name)
            self.due_date_entry.insert(0, assignment.due_date)
            self.priority_var.set(assignment.priority)
            self.status_var.set(assignment.status)
            self.due_date_entry.configure(state="disabled")

        btn_frame = tk.Frame(self.dialog, bg=bg_color)
        btn_frame.grid(row=5, column=0, columnspan=2, pady=20)

        tk.Button(
            btn_frame, text="OK", command=self.ok, width=10, bg="#4CAF50", fg="white"
        ).pack(side="left", padx=5)
        tk.Button(
            btn_frame, text="Cancel", command=self.cancel, width=10, bg="#F44336", fg="white"
        ).pack(side="left", padx=5)

        self.dialog.wait_window()

    def ok(self):
        course = self.course_entry.get().strip()
        name = self.name_entry.get().strip()
        due_date = self.due_date_entry.get().strip()

        if not course or not name or not due_date:
            show_dark_warning(self.dialog, "Missing Fields", "Please fill in all fields.")
            return

        self.result = {
            "course": course,
            "name": name,
            "due_date": due_date,
            "priority": self.priority_var.get(),
            "status": self.status_var.get(),
        }
        self.dialog.destroy()

    def cancel(self):
        self.dialog.destroy()


class ExamDialog:
    def __init__(self, parent, title, exam=None):
        self.result = None

        self.dialog = tk.Toplevel(parent)
        self.dialog.title(title)
        self.dialog.geometry("400x300")
        self.dialog.transient(parent)
        self.dialog.grab_set()

        self.dialog.update_idletasks()
        parent_x = parent.winfo_x()
        parent_y = parent.winfo_y()
        parent_width = parent.winfo_width()
        parent_height = parent.winfo_height()
        x = parent_x + (parent_width - 400) // 2
        y = parent_y + (parent_height - 300) // 2
        self.dialog.geometry(f"400x300+{x}+{y}")

        bg_color = "#2b2b2b"
        fg_color = "#e0e0e0"
        entry_bg = "#3c3c3c"

        self.dialog.configure(bg=bg_color)

        tk.Label(self.dialog, text="Course:", bg=bg_color, fg=fg_color).grid(
            row=0, column=0, padx=10, pady=10, sticky="e"
        )
        self.course_entry = tk.Entry(
            self.dialog, width=30, bg=entry_bg, fg=fg_color, insertbackground=fg_color
        )
        self.course_entry.grid(row=0, column=1, padx=10, pady=10)

        tk.Label(self.dialog, text="Exam Date (YYYY-MM-DD):", bg=bg_color, fg=fg_color).grid(
            row=1, column=0, padx=10, pady=10, sticky="e"
        )
        self.date_entry = tk.Entry(
            self.dialog, width=30, bg=entry_bg, fg=fg_color, insertbackground=fg_color
        )
        self.date_entry.grid(row=1, column=1, padx=10, pady=10)

        tk.Label(self.dialog, text="Location:", bg=bg_color, fg=fg_color).grid(
            row=2, column=0, padx=10, pady=10, sticky="e"
        )
        self.location_entry = tk.Entry(
            self.dialog, width=30, bg=entry_bg, fg=fg_color, insertbackground=fg_color
        )
        self.location_entry.grid(row=2, column=1, padx=10, pady=10)

        tk.Label(self.dialog, text="Topics:", bg=bg_color, fg=fg_color).grid(
            row=3, column=0, padx=10, pady=10, sticky="e"
        )
        self.topics_entry = tk.Entry(
            self.dialog, width=30, bg=entry_bg, fg=fg_color, insertbackground=fg_color
        )
        self.topics_entry.grid(row=3, column=1, padx=10, pady=10)

        tk.Label(self.dialog, text="Exam Type:", bg=bg_color, fg=fg_color).grid(
            row=4, column=0, padx=10, pady=10, sticky="e"
        )
        self.exam_type_var = tk.StringVar(value="Exam")
        exam_type_combo = ttk.Combobox(
            self.dialog,
            textvariable=self.exam_type_var,
            values=["Quiz", "Midterm", "Exam"],
            width=27,
            state="readonly",
        )
        exam_type_combo.grid(row=4, column=1, padx=10, pady=10)

        if exam:
            self.course_entry.insert(0, exam.course)
            self.date_entry.insert(0, exam.date)
            self.location_entry.insert(0, getattr(exam, "location", ""))
            self.topics_entry.insert(0, exam.topics)
            self.exam_type_var.set(getattr(exam, "exam_type", "Exam"))
            self.date_entry.configure(state="disabled")

        btn_frame = tk.Frame(self.dialog, bg=bg_color)
        btn_frame.grid(row=5, column=0, columnspan=2, pady=20)

        tk.Button(
            btn_frame, text="OK", command=self.ok, width=10, bg="#4CAF50", fg="white"
        ).pack(side="left", padx=5)
        tk.Button(
            btn_frame, text="Cancel", command=self.cancel, width=10, bg="#F44336", fg="white"
        ).pack(side="left", padx=5)

        self.dialog.wait_window()

    def ok(self):
        course = self.course_entry.get().strip()
        date = self.date_entry.get().strip()
        location = self.location_entry.get().strip()
        topics = self.topics_entry.get().strip()

        if not course or not date or not location or not topics:
            show_dark_warning(self.dialog, "Missing Fields", "Please fill in all fields.")
            return

        self.result = {
            "course": course,
            "date": date,
            "topics": topics,
            "location": location,
            "exam_type": self.exam_type_var.get(),
        }
        self.dialog.destroy()

    def cancel(self):
        self.dialog.destroy()
