import tkinter as tk
import customtkinter as ctk
import calendar
from datetime import datetime, timedelta


BG_COLOR = "#0f1115"
SURFACE_COLOR = "#171a21"
CARD_COLOR = "#1e222b"
TEXT_PRIMARY = "#e6e8ee"
TEXT_MUTED = "#9aa3b2"
ACCENT_COLOR = "#3b82f6"
ACCENT_HOVER = "#2563eb"
SUCCESS_COLOR = "#22c55e"
DANGER_COLOR = "#ef4444"


def _center_dialog(parent, dialog, width, height):
    dialog.update_idletasks()
    parent_x = parent.winfo_x()
    parent_y = parent.winfo_y()
    parent_width = parent.winfo_width()
    parent_height = parent.winfo_height()
    x = parent_x + (parent_width - width) // 2
    y = parent_y + (parent_height - height) // 2
    dialog.geometry(f"{width}x{height}+{x}+{y}")


def show_dark_warning(parent, title, message):
    dialog = ctk.CTkToplevel(parent)
    dialog.title(title)
    dialog.geometry("400x150")
    dialog.transient(parent)
    dialog.grab_set()
    dialog.configure(fg_color=SURFACE_COLOR)

    ctk.CTkLabel(
        dialog,
        text=message,
        text_color=TEXT_PRIMARY,
        wraplength=350,
        font=ctk.CTkFont(family="Segoe UI", size=12),
    ).pack(pady=20)

    ctk.CTkButton(
        dialog,
        text="OK",
        command=dialog.destroy,
        fg_color=ACCENT_COLOR,
        hover_color=ACCENT_HOVER,
        text_color="white",
        font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
        width=120,
    ).pack(pady=10)

    _center_dialog(parent, dialog, 400, 150)
    dialog.wait_window()


class CalendarDialog:
    def __init__(self, parent, current_date=""):
        self.result = None
        self.parent = parent
        
        # Parse current date or use today
        try:
            if current_date and current_date.strip():
                self.selected_date = datetime.strptime(current_date, "%Y-%m-%d")
            else:
                self.selected_date = datetime.now()
        except:
            self.selected_date = datetime.now()
        
        self.display_year = self.selected_date.year
        self.display_month = self.selected_date.month
        
        self.dialog = ctk.CTkToplevel(parent)
        self.dialog.title("Select Date")
        self.dialog.geometry("320x360")
        self.dialog.transient(parent)
        self.dialog.grab_set()
        self.dialog.configure(fg_color=SURFACE_COLOR)
        
        _center_dialog(parent, self.dialog, 320, 360)
        
        # Header with month/year and navigation
        header_frame = ctk.CTkFrame(self.dialog, fg_color=CARD_COLOR, corner_radius=8)
        header_frame.pack(fill="x", padx=10, pady=10)
        
        ctk.CTkButton(
            header_frame,
            text="◀",
            width=40,
            command=self.prev_month,
            fg_color=SURFACE_COLOR,
            hover_color=ACCENT_COLOR,
            text_color=TEXT_PRIMARY,
            font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
        ).pack(side="left", padx=5, pady=5)
        
        self.month_year_label = ctk.CTkLabel(
            header_frame,
            text="",
            font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
            text_color=TEXT_PRIMARY,
        )
        self.month_year_label.pack(side="left", expand=True, fill="x")
        
        ctk.CTkButton(
            header_frame,
            text="▶",
            width=40,
            command=self.next_month,
            fg_color=SURFACE_COLOR,
            hover_color=ACCENT_COLOR,
            text_color=TEXT_PRIMARY,
            font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
        ).pack(side="right", padx=5, pady=5)
        
        # Calendar grid
        self.calendar_frame = ctk.CTkFrame(self.dialog, fg_color=SURFACE_COLOR)
        self.calendar_frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        
        # Day labels (Mon, Tue, etc.)
        day_names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        for col, day_name in enumerate(day_names):
            label = ctk.CTkLabel(
                self.calendar_frame,
                text=day_name,
                font=ctk.CTkFont(family="Segoe UI", size=10, weight="bold"),
                text_color=TEXT_MUTED,
            )
            label.grid(row=0, column=col, padx=2, pady=5, sticky="nsew")
        
        # Configure grid weights
        for i in range(7):
            self.calendar_frame.grid_columnconfigure(i, weight=1)
        for i in range(7):
            self.calendar_frame.grid_rowconfigure(i, weight=1)
        
        # Buttons frame
        btn_frame = ctk.CTkFrame(self.dialog, fg_color=SURFACE_COLOR)
        btn_frame.pack(fill="x", padx=10, pady=(0, 10))
        
        ctk.CTkButton(
            btn_frame,
            text="Today",
            command=self.select_today,
            width=80,
            fg_color=ACCENT_COLOR,
            hover_color=ACCENT_HOVER,
            text_color="white",
            font=ctk.CTkFont(family="Segoe UI", size=11),
        ).pack(side="left", padx=5)
        
        ctk.CTkButton(
            btn_frame,
            text="Cancel",
            command=self.cancel,
            width=80,
            fg_color=DANGER_COLOR,
            hover_color="#dc2626",
            text_color="white",
            font=ctk.CTkFont(family="Segoe UI", size=11),
        ).pack(side="right", padx=5)
        
        self.render_calendar()
        self.dialog.wait_window()
    
    def render_calendar(self):
        # Clear existing day buttons
        for widget in self.calendar_frame.grid_slaves():
            if int(widget.grid_info()["row"]) > 0:
                widget.destroy()
        
        # Update header
        month_name = calendar.month_name[self.display_month]
        self.month_year_label.configure(text=f"{month_name} {self.display_year}")
        
        # Get calendar data
        cal = calendar.monthcalendar(self.display_year, self.display_month)
        
        # Render day buttons
        for week_idx, week in enumerate(cal):
            for day_idx, day in enumerate(week):
                if day == 0:
                    # Empty cell
                    continue
                
                # Check if this is the selected date
                is_selected = (
                    day == self.selected_date.day
                    and self.display_month == self.selected_date.month
                    and self.display_year == self.selected_date.year
                )
                
                # Check if this is today
                today = datetime.now()
                is_today = (
                    day == today.day
                    and self.display_month == today.month
                    and self.display_year == today.year
                )
                
                # Button styling
                if is_selected:
                    fg_color = SUCCESS_COLOR
                    hover_color = "#16a34a"
                    text_color = "white"
                elif is_today:
                    fg_color = ACCENT_COLOR
                    hover_color = ACCENT_HOVER
                    text_color = "white"
                else:
                    fg_color = CARD_COLOR
                    hover_color = ACCENT_COLOR
                    text_color = TEXT_PRIMARY
                
                btn = ctk.CTkButton(
                    self.calendar_frame,
                    text=str(day),
                    width=36,
                    height=36,
                    command=lambda d=day: self.select_date(d),
                    fg_color=fg_color,
                    hover_color=hover_color,
                    text_color=text_color,
                    font=ctk.CTkFont(family="Segoe UI", size=11),
                    corner_radius=6,
                )
                btn.grid(row=week_idx + 1, column=day_idx, padx=2, pady=2, sticky="nsew")
    
    def select_date(self, day):
        self.selected_date = datetime(self.display_year, self.display_month, day)
        self.result = self.selected_date.strftime("%Y-%m-%d")
        self.dialog.destroy()
    
    def select_today(self):
        today = datetime.now()
        self.display_year = today.year
        self.display_month = today.month
        self.selected_date = today
        self.result = today.strftime("%Y-%m-%d")
        self.dialog.destroy()
    
    def prev_month(self):
        if self.display_month == 1:
            self.display_month = 12
            self.display_year -= 1
        else:
            self.display_month -= 1
        self.render_calendar()
    
    def next_month(self):
        if self.display_month == 12:
            self.display_month = 1
            self.display_year += 1
        else:
            self.display_month += 1
        self.render_calendar()
    
    def cancel(self):
        self.dialog.destroy()


class DateEditDialog:
    def __init__(self, parent, title, current_date=""):
        self.result = None

        self.dialog = ctk.CTkToplevel(parent)
        self.dialog.title(title)
        self.dialog.geometry("350x150")
        self.dialog.transient(parent)
        self.dialog.grab_set()

        _center_dialog(parent, self.dialog, 350, 150)

        bg_color = SURFACE_COLOR
        fg_color = TEXT_PRIMARY
        entry_bg = CARD_COLOR

        self.dialog.configure(fg_color=bg_color)

        ctk.CTkLabel(
            self.dialog,
            text="Date (YYYY-MM-DD):",
            text_color=fg_color,
            font=ctk.CTkFont(family="Segoe UI", size=11),
        ).pack(pady=10)
        
        entry_frame = ctk.CTkFrame(self.dialog, fg_color=bg_color)
        entry_frame.pack(pady=5)
        
        self.date_entry = ctk.CTkEntry(
            entry_frame,
            width=180,
            fg_color=entry_bg,
            text_color=fg_color,
            font=ctk.CTkFont(family="Segoe UI", size=11),
        )
        self.date_entry.pack(side="left", padx=(0, 5))
        self.date_entry.insert(0, current_date)
        self.date_entry.focus()
        
        ctk.CTkButton(
            entry_frame,
            text="📅",
            width=40,
            command=self.open_calendar,
            fg_color=ACCENT_COLOR,
            hover_color=ACCENT_HOVER,
            text_color="white",
            font=ctk.CTkFont(family="Segoe UI", size=14),
        ).pack(side="left")

        btn_frame = ctk.CTkFrame(self.dialog, fg_color=bg_color)
        btn_frame.pack(pady=15)

        ctk.CTkButton(
            btn_frame,
            text="Save",
            command=self.ok,
            width=100,
            fg_color=SUCCESS_COLOR,
            text_color="white",
            font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
        ).pack(side="left", padx=5)
        ctk.CTkButton(
            btn_frame,
            text="Cancel",
            command=self.cancel,
            width=100,
            fg_color=DANGER_COLOR,
            text_color="white",
            font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
        ).pack(side="left", padx=5)

        self.dialog.bind("<Return>", lambda e: self.ok())
        self.dialog.wait_window()
    
    def open_calendar(self):
        current = self.date_entry.get().strip()
        cal = CalendarDialog(self.dialog, current)
        if cal.result:
            self.date_entry.delete(0, 'end')
            self.date_entry.insert(0, cal.result)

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

        self.dialog = ctk.CTkToplevel(parent)
        self.dialog.title(title)
        self.dialog.geometry("300x150")
        self.dialog.transient(parent)
        self.dialog.grab_set()

        _center_dialog(parent, self.dialog, 300, 150)

        bg_color = SURFACE_COLOR
        fg_color = TEXT_PRIMARY

        self.dialog.configure(fg_color=bg_color)

        ctk.CTkLabel(
            self.dialog, text="Select Priority:", text_color=fg_color, font=ctk.CTkFont(family="Segoe UI", size=11)
        ).pack(pady=10)

        self.priority_var = tk.StringVar(value=current_priority)
        priority_combo = ctk.CTkOptionMenu(
            self.dialog,
            variable=self.priority_var,
            values=["High", "Medium", "Low"],
            width=200,
            font=ctk.CTkFont(family="Segoe UI", size=11),
        )
        priority_combo.pack(pady=5)
        priority_combo.focus()

        btn_frame = ctk.CTkFrame(self.dialog, fg_color=bg_color)
        btn_frame.pack(pady=15)

        ctk.CTkButton(
            btn_frame,
            text="Save",
            command=self.ok,
            width=100,
            fg_color=SUCCESS_COLOR,
            text_color="white",
            font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
        ).pack(side="left", padx=5)
        ctk.CTkButton(
            btn_frame,
            text="Cancel",
            command=self.cancel,
            width=100,
            fg_color=DANGER_COLOR,
            text_color="white",
            font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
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

        self.dialog = ctk.CTkToplevel(parent)
        self.dialog.title(title)
        self.dialog.geometry("300x150")
        self.dialog.transient(parent)
        self.dialog.grab_set()

        _center_dialog(parent, self.dialog, 300, 150)

        bg_color = SURFACE_COLOR
        fg_color = TEXT_PRIMARY

        self.dialog.configure(fg_color=bg_color)

        ctk.CTkLabel(
            self.dialog, text="Select Status:", text_color=fg_color, font=ctk.CTkFont(family="Segoe UI", size=11)
        ).pack(pady=10)

        self.status_var = tk.StringVar(value=current_status)
        status_combo = ctk.CTkOptionMenu(
            self.dialog,
            variable=self.status_var,
            values=["Not started", "In progress", "Completed"],
            width=200,
            font=ctk.CTkFont(family="Segoe UI", size=11),
        )
        status_combo.pack(pady=5)
        status_combo.focus()

        btn_frame = ctk.CTkFrame(self.dialog, fg_color=bg_color)
        btn_frame.pack(pady=15)

        ctk.CTkButton(
            btn_frame,
            text="Save",
            command=self.ok,
            width=100,
            fg_color=SUCCESS_COLOR,
            text_color="white",
            font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
        ).pack(side="left", padx=5)
        ctk.CTkButton(
            btn_frame,
            text="Cancel",
            command=self.cancel,
            width=100,
            fg_color=DANGER_COLOR,
            text_color="white",
            font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
        ).pack(side="left", padx=5)

        self.dialog.bind("<Return>", lambda e: self.ok())
        self.dialog.wait_window()

    def ok(self):
        self.result = self.status_var.get()
        self.dialog.destroy()

    def cancel(self):
        self.dialog.destroy()


class AssignmentDialog:
    def __init__(self, parent, title, assignment=None, courses=None):
        self.result = None

        course_values = list(courses or [])

        self.dialog = ctk.CTkToplevel(parent)
        self.dialog.title(title)
        self.dialog.geometry("400x340")
        self.dialog.transient(parent)
        self.dialog.grab_set()

        _center_dialog(parent, self.dialog, 400, 340)

        bg_color = SURFACE_COLOR
        fg_color = TEXT_PRIMARY
        entry_bg = CARD_COLOR

        self.dialog.configure(fg_color=bg_color)
        self.dialog.grid_columnconfigure(1, weight=1)

        header = ctk.CTkFrame(self.dialog, fg_color=bg_color)
        header.grid(row=0, column=0, columnspan=2, sticky="ew", padx=12, pady=(12, 6))
        ctk.CTkLabel(
            header,
            text=title,
            text_color=TEXT_PRIMARY,
            font=ctk.CTkFont(family="Segoe UI", size=16, weight="bold"),
        ).pack(anchor="w")

        ctk.CTkLabel(self.dialog, text="Course:", text_color=TEXT_MUTED).grid(
            row=1, column=0, padx=12, pady=8, sticky="e"
        )
        if assignment and assignment.course not in course_values:
            course_values.append(assignment.course)
        self.course_var = tk.StringVar(value=assignment.course if assignment else (course_values[0] if course_values else ""))
        self.course_entry = ctk.CTkComboBox(
            self.dialog,
            values=course_values,
            variable=self.course_var,
            width=220,
            fg_color=entry_bg,
            text_color=fg_color,
            button_color="#4b5563",
            button_hover_color="#6b7280",
        )
        self.course_entry.grid(row=1, column=1, padx=12, pady=8, sticky="ew")

        ctk.CTkLabel(self.dialog, text="Assignment Name:", text_color=TEXT_MUTED).grid(
            row=2, column=0, padx=12, pady=8, sticky="e"
        )
        self.name_entry = ctk.CTkEntry(
            self.dialog, width=220, fg_color=entry_bg, text_color=fg_color
        )
        self.name_entry.grid(row=2, column=1, padx=12, pady=8, sticky="ew")

        ctk.CTkLabel(self.dialog, text="Due Date (YYYY-MM-DD):", text_color=TEXT_MUTED).grid(
            row=3, column=0, padx=12, pady=8, sticky="e"
        )
        
        date_frame = ctk.CTkFrame(self.dialog, fg_color=bg_color)
        date_frame.grid(row=3, column=1, padx=12, pady=8, sticky="ew")
        date_frame.grid_columnconfigure(0, weight=1)
        
        self.due_date_entry = ctk.CTkEntry(
            date_frame, fg_color=entry_bg, text_color=fg_color
        )
        self.due_date_entry.grid(row=0, column=0, sticky="ew", padx=(0, 5))
        
        ctk.CTkButton(
            date_frame,
            text="📅",
            width=40,
            command=self.open_calendar,
            fg_color=ACCENT_COLOR,
            hover_color=ACCENT_HOVER,
            text_color="white",
            font=ctk.CTkFont(family="Segoe UI", size=14),
        ).grid(row=0, column=1)

        ctk.CTkLabel(self.dialog, text="Priority:", text_color=TEXT_MUTED).grid(
            row=4, column=0, padx=12, pady=8, sticky="e"
        )
        self.priority_var = tk.StringVar(value="Medium")
        priority_combo = ctk.CTkOptionMenu(
            self.dialog,
            variable=self.priority_var,
            values=["High", "Medium", "Low"],
            width=220,
            fg_color=entry_bg,
            button_color="#4b5563",
            button_hover_color="#6b7280",
            text_color=fg_color,
        )
        priority_combo.grid(row=4, column=1, padx=12, pady=8, sticky="ew")

        ctk.CTkLabel(self.dialog, text="Status:", text_color=TEXT_MUTED).grid(
            row=5, column=0, padx=12, pady=8, sticky="e"
        )
        self.status_var = tk.StringVar(value="Not started")
        status_combo = ctk.CTkOptionMenu(
            self.dialog,
            variable=self.status_var,
            values=["Not started", "In progress", "Completed"],
            width=220,
            fg_color=entry_bg,
            button_color="#4b5563",
            button_hover_color="#6b7280",
            text_color=fg_color,
        )
        status_combo.grid(row=5, column=1, padx=12, pady=8, sticky="ew")

        if assignment:
            self.name_entry.insert(0, assignment.name)
            self.due_date_entry.insert(0, assignment.due_date)
            self.priority_var.set(assignment.priority)
            self.status_var.set(assignment.status)
            self.due_date_entry.configure(state="disabled")

        btn_frame = ctk.CTkFrame(self.dialog, fg_color=bg_color)
        btn_frame.grid(row=6, column=0, columnspan=2, pady=(12, 16))

        ctk.CTkButton(
            btn_frame,
            text="Save",
            command=self.ok,
            width=110,
            fg_color=ACCENT_COLOR,
            hover_color=ACCENT_HOVER,
            text_color="white",
            font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
        ).pack(side="left", padx=5)
        ctk.CTkButton(
            btn_frame,
            text="Cancel",
            command=self.cancel,
            width=110,
            fg_color=SURFACE_COLOR,
            hover_color=CARD_COLOR,
            text_color=TEXT_PRIMARY,
            font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
        ).pack(side="left", padx=5)

        self.dialog.wait_window()
    
    def open_calendar(self):
        current = self.due_date_entry.get().strip()
        cal = CalendarDialog(self.dialog, current)
        if cal.result:
            self.due_date_entry.delete(0, 'end')
            self.due_date_entry.insert(0, cal.result)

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
    def __init__(self, parent, title, exam=None, courses=None):
        self.result = None

        course_values = list(courses or [])

        self.dialog = ctk.CTkToplevel(parent)
        self.dialog.title(title)
        self.dialog.geometry("400x360")
        self.dialog.transient(parent)
        self.dialog.grab_set()

        _center_dialog(parent, self.dialog, 400, 360)

        bg_color = SURFACE_COLOR
        fg_color = TEXT_PRIMARY
        entry_bg = CARD_COLOR

        self.dialog.configure(fg_color=bg_color)
        self.dialog.grid_columnconfigure(1, weight=1)

        header = ctk.CTkFrame(self.dialog, fg_color=bg_color)
        header.grid(row=0, column=0, columnspan=2, sticky="ew", padx=12, pady=(12, 6))
        ctk.CTkLabel(
            header,
            text=title,
            text_color=TEXT_PRIMARY,
            font=ctk.CTkFont(family="Segoe UI", size=16, weight="bold"),
        ).pack(anchor="w")

        ctk.CTkLabel(self.dialog, text="Course:", text_color=TEXT_MUTED).grid(
            row=1, column=0, padx=12, pady=8, sticky="e"
        )
        if exam and exam.course not in course_values:
            course_values.append(exam.course)
        self.course_var = tk.StringVar(value=exam.course if exam else (course_values[0] if course_values else ""))
        self.course_entry = ctk.CTkComboBox(
            self.dialog,
            values=course_values,
            variable=self.course_var,
            width=220,
            fg_color=entry_bg,
            text_color=fg_color,
            button_color="#4b5563",
            button_hover_color="#6b7280",
        )
        self.course_entry.grid(row=1, column=1, padx=12, pady=8, sticky="ew")

        ctk.CTkLabel(self.dialog, text="Exam Date (YYYY-MM-DD):", text_color=TEXT_MUTED).grid(
            row=2, column=0, padx=12, pady=8, sticky="e"
        )
        
        date_frame = ctk.CTkFrame(self.dialog, fg_color=bg_color)
        date_frame.grid(row=2, column=1, padx=12, pady=8, sticky="ew")
        date_frame.grid_columnconfigure(0, weight=1)
        
        self.date_entry = ctk.CTkEntry(
            date_frame, fg_color=entry_bg, text_color=fg_color
        )
        self.date_entry.grid(row=0, column=0, sticky="ew", padx=(0, 5))
        
        ctk.CTkButton(
            date_frame,
            text="📅",
            width=40,
            command=self.open_calendar,
            fg_color=ACCENT_COLOR,
            hover_color=ACCENT_HOVER,
            text_color="white",
            font=ctk.CTkFont(family="Segoe UI", size=14),
        ).grid(row=0, column=1)

        ctk.CTkLabel(self.dialog, text="Location:", text_color=TEXT_MUTED).grid(
            row=3, column=0, padx=12, pady=8, sticky="e"
        )
        self.location_entry = ctk.CTkEntry(
            self.dialog, width=220, fg_color=entry_bg, text_color=fg_color
        )
        self.location_entry.grid(row=3, column=1, padx=12, pady=8, sticky="ew")

        ctk.CTkLabel(self.dialog, text="Topics:", text_color=TEXT_MUTED).grid(
            row=4, column=0, padx=12, pady=8, sticky="e"
        )
        self.topics_entry = ctk.CTkEntry(
            self.dialog, width=220, fg_color=entry_bg, text_color=fg_color
        )
        self.topics_entry.grid(row=4, column=1, padx=12, pady=8, sticky="ew")

        ctk.CTkLabel(self.dialog, text="Exam Type:", text_color=TEXT_MUTED).grid(
            row=5, column=0, padx=12, pady=8, sticky="e"
        )
        self.exam_type_var = tk.StringVar(value="Exam")
        exam_type_combo = ctk.CTkOptionMenu(
            self.dialog,
            variable=self.exam_type_var,
            values=["Quiz", "Midterm", "Exam"],
            width=220,
            fg_color=entry_bg,
            button_color="#4b5563",
            button_hover_color="#6b7280",
            text_color=fg_color,
        )
        exam_type_combo.grid(row=5, column=1, padx=12, pady=8, sticky="ew")

        if exam:
            self.date_entry.insert(0, exam.date)
            self.location_entry.insert(0, getattr(exam, "location", ""))
            self.topics_entry.insert(0, exam.topics)
            self.exam_type_var.set(getattr(exam, "exam_type", "Exam"))

        btn_frame = ctk.CTkFrame(self.dialog, fg_color=bg_color)
        btn_frame.grid(row=6, column=0, columnspan=2, pady=(12, 16))

        ctk.CTkButton(
            btn_frame,
            text="Save",
            command=self.ok,
            width=110,
            fg_color=ACCENT_COLOR,
            hover_color=ACCENT_HOVER,
            text_color="white",
            font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
        ).pack(side="left", padx=5)
        ctk.CTkButton(
            btn_frame,
            text="Cancel",
            command=self.cancel,
            width=110,
            fg_color=SURFACE_COLOR,
            hover_color=CARD_COLOR,
            text_color=TEXT_PRIMARY,
            font=ctk.CTkFont(family="Segoe UI", size=11, weight="bold"),
        ).pack(side="left", padx=5)

        self.dialog.wait_window()
    
    def open_calendar(self):
        current = self.date_entry.get().strip()
        cal = CalendarDialog(self.dialog, current)
        if cal.result:
            self.date_entry.delete(0, 'end')
            self.date_entry.insert(0, cal.result)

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
