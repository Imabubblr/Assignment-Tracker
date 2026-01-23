# main.py
import tkinter as tk
from tkinter import ttk, messagebox
from storage import load_data, save_data
from models import Assignment, Exam


class AssignmentTrackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Assignment Tracker")
        self.root.geometry("800x600")
        
        # Dark theme colors
        self.bg_color = "#2b2b2b"
        self.fg_color = "#e0e0e0"
        
        self.root.configure(bg=self.bg_color)
        
        # Load data
        self.assignments, self.exams = load_data()
        
        # Create notebook (tabs)
        style = ttk.Style()
        style.theme_use('default')
        style.configure('TNotebook', background=self.bg_color, borderwidth=0)
        style.configure('TNotebook.Tab', background='#1f1f1f', foreground=self.fg_color, padding=[20, 10])
        style.map('TNotebook.Tab', background=[('selected', '#3c3c3c')])
        style.configure('TFrame', background=self.bg_color)
        
        # Configure combobox dark style
        style.configure('TCombobox', fieldbackground='#3c3c3c', background='#3c3c3c', 
                       foreground=self.fg_color, arrowcolor=self.fg_color)
        style.map('TCombobox', fieldbackground=[('readonly', '#3c3c3c')],
                 background=[('readonly', '#3c3c3c')])
        
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Create tabs
        self.assignments_tab = ttk.Frame(self.notebook)
        self.exams_tab = ttk.Frame(self.notebook)
        
        self.notebook.add(self.assignments_tab, text="Assignments")
        self.notebook.add(self.exams_tab, text="Exams")
        
        # Configure grid weights for responsive sizing
        self.assignments_tab.grid_rowconfigure(0, weight=1)
        self.assignments_tab.grid_columnconfigure(0, weight=1)
        self.exams_tab.grid_rowconfigure(0, weight=1)
        self.exams_tab.grid_columnconfigure(0, weight=1)
        
        # Setup tabs
        self.setup_assignments_tab()
        self.setup_exams_tab()
        
        # Handle window close
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def center_window(self, window, width, height):
        """Center a window on the parent window"""
        window.update_idletasks()
        parent_x = self.root.winfo_x()
        parent_y = self.root.winfo_y()
        parent_width = self.root.winfo_width()
        parent_height = self.root.winfo_height()
        
        x = parent_x + (parent_width - width) // 2
        y = parent_y + (parent_height - height) // 2
        window.geometry(f"{width}x{height}+{x}+{y}")
    
    def show_info(self, title, message):
        """Custom dark theme info dialog"""
        dialog = tk.Toplevel(self.root)
        dialog.title(title)
        dialog.geometry("400x150")
        dialog.transient(self.root)
        dialog.grab_set()
        dialog.configure(bg=self.bg_color)
        
        tk.Label(dialog, text=message, bg=self.bg_color, fg=self.fg_color, 
                wraplength=350, font=("Arial", 11)).pack(pady=20)
        
        tk.Button(dialog, text="OK", command=dialog.destroy, bg="#4CAF50", 
                 fg="white", font=("Arial", 10), width=10).pack(pady=10)
        
        self.center_window(dialog, 400, 150)
        dialog.wait_window()
    
    def show_warning(self, title, message):
        """Custom dark theme warning dialog"""
        dialog = tk.Toplevel(self.root)
        dialog.title(title)
        dialog.geometry("400x150")
        dialog.transient(self.root)
        dialog.grab_set()
        dialog.configure(bg=self.bg_color)
        
        tk.Label(dialog, text=message, bg=self.bg_color, fg=self.fg_color,
                wraplength=350, font=("Arial", 11)).pack(pady=20)
        
        tk.Button(dialog, text="OK", command=dialog.destroy, bg="#FF9800",
                 fg="white", font=("Arial", 10), width=10).pack(pady=10)
        
        self.center_window(dialog, 400, 150)
        dialog.wait_window()
    
    def show_yes_no(self, title, message):
        """Custom dark theme yes/no dialog"""
        dialog = tk.Toplevel(self.root)
        dialog.title(title)
        dialog.geometry("400x150")
        dialog.transient(self.root)
        dialog.grab_set()
        dialog.configure(bg=self.bg_color)
        
        tk.Label(dialog, text=message, bg=self.bg_color, fg=self.fg_color,
                wraplength=350, font=("Arial", 11)).pack(pady=20)
        
        result = [False]
        
        def on_yes():
            result[0] = True
            dialog.destroy()
        
        btn_frame = tk.Frame(dialog, bg=self.bg_color)
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="Yes", command=on_yes, bg="#4CAF50",
                 fg="white", font=("Arial", 10), width=8).pack(side='left', padx=5)
        tk.Button(btn_frame, text="No", command=dialog.destroy, bg="#F44336",
                 fg="white", font=("Arial", 10), width=8).pack(side='left', padx=5)
        
        self.center_window(dialog, 400, 150)
        dialog.wait_window()
        return result[0]
    
    def show_sort_menu(self):
        """Show sort options menu"""
        menu = tk.Menu(self.root, bg="#3c3c3c", fg=self.fg_color, tearoff=False,
                      activebackground="#2196F3", activeforeground="white")
        menu.add_command(label="Sort by Class", command=lambda: self.sort_assignments('course'))
        menu.add_command(label="Sort by Due Date", command=lambda: self.sort_assignments('due_date'))
        menu.add_command(label="Sort by Priority", command=lambda: self.sort_assignments('priority'))
        menu.add_command(label="Sort by Status", command=lambda: self.sort_assignments('status'))
        
        # Display menu at cursor position
        menu.post(self.root.winfo_pointerx(), self.root.winfo_pointery())
    
    def sort_assignments(self, sort_by):
        """Sort assignments by the specified field"""
        priority_order = {'High': 0, 'Medium': 1, 'Low': 2}
        status_order = {'Not started': 0, 'In progress': 1, 'Completed': 2}
        
        if sort_by == 'course':
            self.assignments.sort(key=lambda a: a.course.lower())
        elif sort_by == 'due_date':
            self.assignments.sort(key=lambda a: a.due_date if a.due_date else "")
        elif sort_by == 'priority':
            self.assignments.sort(key=lambda a: priority_order.get(a.priority, 3))
        elif sort_by == 'status':
            self.assignments.sort(key=lambda a: status_order.get(a.status, 3))
        
        self.refresh_assignments()
    
    def show_exam_sort_menu(self):
        """Show sort options menu for exams"""
        menu = tk.Menu(self.root, bg="#3c3c3c", fg=self.fg_color, tearoff=False,
                      activebackground="#2196F3", activeforeground="white")
        menu.add_command(label="Sort by Course", command=lambda: self.sort_exams('course'))
        menu.add_command(label="Sort by Date", command=lambda: self.sort_exams('date'))
        menu.add_command(label="Sort by Time", command=lambda: self.sort_exams('time'))
        
        # Display menu at cursor position
        menu.post(self.root.winfo_pointerx(), self.root.winfo_pointery())
    
    def sort_exams(self, sort_by):
        """Sort exams by the specified field"""
        if sort_by == 'course':
            self.exams.sort(key=lambda e: e.course.lower())
        elif sort_by == 'date':
            self.exams.sort(key=lambda e: e.date if e.date else "")
        elif sort_by == 'time':
            self.exams.sort(key=lambda e: e.time if e.time else "")
        
        self.refresh_exams()
    
    def _on_mousewheel(self, event, canvas):
        """Handle mouse wheel scrolling"""
        if event.num == 5 or event.delta < 0:
            canvas.yview_scroll(1, "units")
        elif event.num == 4 or event.delta > 0:
            canvas.yview_scroll(-1, "units")
    
    def setup_assignments_tab(self):
        # Main container using grid for responsive layout
        container = tk.Frame(self.assignments_tab, bg=self.bg_color)
        container.grid(row=0, column=0, sticky="nsew", padx=0, pady=5)
        container.grid_rowconfigure(1, weight=1)
        container.grid_columnconfigure(0, weight=1)
        
        # Top frame for button and title
        top_frame = tk.Frame(container, bg=self.bg_color)
        top_frame.grid(row=0, column=0, sticky="ew", padx=5)
        top_frame.grid_columnconfigure(1, weight=1)
        
        # Add Assignment button
        tk.Button(top_frame, text="Add Assignment", command=self.add_assignment,
                 bg="#2196F3", fg="white", font=("Arial", 12)).grid(row=0, column=0, sticky="ew", padx=(0, 10))
        
        # Centered title
        tk.Label(top_frame, text="Assignments", font=("Arial", 18, "bold"),
                bg=self.bg_color, fg=self.fg_color).grid(row=0, column=1, sticky="ew", pady=10)
        
        # Sort button on the right
        tk.Button(top_frame, text="Sort by", command=self.show_sort_menu,
                 bg="#555555", fg="white", font=("Arial", 12)).grid(row=0, column=2, sticky="ew", padx=(10, 0))
        
        # Left frame for list and scrollbar
        left_frame = tk.Frame(container, bg=self.bg_color)
        left_frame.grid(row=1, column=0, sticky="nsew", padx=0, pady=0)
        left_frame.grid_rowconfigure(0, weight=1)
        left_frame.grid_columnconfigure(0, weight=1)
        
        # Create canvas with scrollbar for scrollable content
        canvas = tk.Canvas(left_frame, bg=self.bg_color, highlightthickness=0)
        scrollbar = tk.Scrollbar(left_frame, orient="vertical", command=canvas.yview,
                               bg="#1f1f1f", troughcolor="#2b2b2b", activebackground="#3c3c3c", width=15)
        scrollable_frame = tk.Frame(canvas, bg=self.bg_color)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.grid(row=0, column=0, sticky="nsew")
        scrollbar.grid(row=0, column=1, sticky="ns")
        
        # Bind mouse wheel scrolling
        canvas.bind("<MouseWheel>", lambda e: self._on_mousewheel(e, canvas))
        canvas.bind("<Button-4>", lambda e: self._on_mousewheel(e, canvas))
        canvas.bind("<Button-5>", lambda e: self._on_mousewheel(e, canvas))
        scrollable_frame.bind("<MouseWheel>", lambda e: self._on_mousewheel(e, canvas))
        scrollable_frame.bind("<Button-4>", lambda e: self._on_mousewheel(e, canvas))
        scrollable_frame.bind("<Button-5>", lambda e: self._on_mousewheel(e, canvas))
        
        self.assignments_frame = scrollable_frame
        
        self.refresh_assignments()
    
    def setup_exams_tab(self):
        # Main container using grid for responsive layout
        container = tk.Frame(self.exams_tab, bg=self.bg_color)
        container.grid(row=0, column=0, sticky="nsew", padx=0, pady=5)
        container.grid_rowconfigure(1, weight=1)
        container.grid_columnconfigure(0, weight=1)
        
        # Top frame for button and title
        top_frame = tk.Frame(container, bg=self.bg_color)
        top_frame.grid(row=0, column=0, sticky="ew", padx=5)
        top_frame.grid_columnconfigure(1, weight=1)
        
        # Add Exam button
        tk.Button(top_frame, text="Add Exam", command=self.add_exam,
                 bg="#2196F3", fg="white", font=("Arial", 12)).grid(row=0, column=0, sticky="ew", padx=(0, 10))
        
        # Centered title
        tk.Label(top_frame, text="Exams", font=("Arial", 18, "bold"),
                bg=self.bg_color, fg=self.fg_color).grid(row=0, column=1, sticky="ew", pady=10)
        
        # Sort button on the right
        tk.Button(top_frame, text="Sort", command=self.show_exam_sort_menu,
                 bg="#555555", fg="white", font=("Arial", 10)).grid(row=0, column=2, sticky="ew", padx=(10, 0))
        
        # Left frame for list and scrollbar
        left_frame = tk.Frame(container, bg=self.bg_color)
        left_frame.grid(row=1, column=0, sticky="nsew", padx=0, pady=0)
        left_frame.grid_rowconfigure(0, weight=1)
        left_frame.grid_columnconfigure(0, weight=1)
        
        # Create canvas with scrollbar for scrollable content
        canvas = tk.Canvas(left_frame, bg=self.bg_color, highlightthickness=0)
        scrollbar = tk.Scrollbar(left_frame, orient="vertical", command=canvas.yview,
                               bg="#1f1f1f", troughcolor="#2b2b2b", activebackground="#3c3c3c", width=15)
        scrollable_frame = tk.Frame(canvas, bg=self.bg_color)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.grid(row=0, column=0, sticky="nsew")
        scrollbar.grid(row=0, column=1, sticky="ns")
        
        # Bind mouse wheel scrolling
        canvas.bind("<MouseWheel>", lambda e: self._on_mousewheel(e, canvas))
        canvas.bind("<Button-4>", lambda e: self._on_mousewheel(e, canvas))
        canvas.bind("<Button-5>", lambda e: self._on_mousewheel(e, canvas))
        scrollable_frame.bind("<MouseWheel>", lambda e: self._on_mousewheel(e, canvas))
        scrollable_frame.bind("<Button-4>", lambda e: self._on_mousewheel(e, canvas))
        scrollable_frame.bind("<Button-5>", lambda e: self._on_mousewheel(e, canvas))
        
        self.exams_frame = scrollable_frame
        
        self.refresh_exams()
    
    def refresh_assignments(self):
        for widget in self.assignments_frame.winfo_children():
            widget.destroy()
        
        for i, a in enumerate(self.assignments):
            block = tk.Frame(self.assignments_frame, bg="#3c3c3c", relief="solid", 
                           borderwidth=1, highlightthickness=0)
            block.pack(fill='x', padx=5, pady=5)
            
            # Header frame with title and menu button
            header = tk.Frame(block, bg="#3c3c3c")
            header.pack(fill='x', padx=10, pady=(8, 2))
            
            title = tk.Label(header, text=f"{a.course} - {a.name}", 
                           font=("Arial", 13, "bold"), bg="#3c3c3c", fg=self.fg_color)
            title.pack(side='left', anchor="w", expand=True)
            
            # Dropdown menu button
            def create_menu(idx=i):
                menu_btn = tk.Button(header, text="⋮", font=("Arial", 14, "bold"),
                                   bg="#3c3c3c", fg=self.fg_color, relief="flat", width=3,
                                   command=lambda: self.show_assignment_menu(idx, menu_btn))
                menu_btn.pack(side='right')
                return menu_btn
            
            create_menu()
            
            details = tk.Label(block, 
                             text=f"Due: {a.due_date} | Priority: {a.priority} | Status: {a.status}",
                             font=("Arial", 11), bg="#3c3c3c", fg="#a0a0a0")
            details.pack(anchor="w", padx=10, pady=(2, 8))
    
    def refresh_exams(self):
        for widget in self.exams_frame.winfo_children():
            widget.destroy()
        
        for i, e in enumerate(self.exams):
            block = tk.Frame(self.exams_frame, bg="#3c3c3c", relief="solid",
                           borderwidth=1, highlightthickness=0)
            block.pack(fill='x', padx=5, pady=5)
            
            # Header frame with title and menu button
            header = tk.Frame(block, bg="#3c3c3c")
            header.pack(fill='x', padx=10, pady=(8, 2))
            
            title = tk.Label(header, text=f"{e.course} Exam",
                           font=("Arial", 13, "bold"), bg="#3c3c3c", fg=self.fg_color)
            title.pack(side='left', anchor="w", expand=True)
            
            # Dropdown menu button
            def create_menu(idx=i):
                menu_btn = tk.Button(header, text="⋮", font=("Arial", 14, "bold"),
                                   bg="#3c3c3c", fg=self.fg_color, relief="flat", width=3,
                                   command=lambda: self.show_exam_menu(idx, menu_btn))
                menu_btn.pack(side='right')
                return menu_btn
            
            create_menu()
            
            details = tk.Label(block,
                             text=f"Date: {e.date} | Topics: {e.topics}",
                             font=("Arial", 11), bg="#3c3c3c", fg="#a0a0a0")
            details.pack(anchor="w", padx=10, pady=(2, 8))
    
    def add_assignment(self):
        dialog = AssignmentDialog(self.root, "Add Assignment")
        if dialog.result:
            assignment = Assignment(
                dialog.result['course'],
                dialog.result['name'],
                dialog.result['due_date'],
                dialog.result['priority'],
                dialog.result['status']
            )
            self.assignments.append(assignment)
            self.refresh_assignments()
            self.show_info("Success", "Assignment added!")
    
    def update_assignment(self):
        self.show_warning("No Selection", "Click the ⋮ menu on an assignment to update it.")
    
    def update_assignment_at(self, idx):
        assignment = self.assignments[idx]
        dialog = AssignmentDialog(self.root, "Update Assignment", assignment)
        if dialog.result:
            assignment.course = dialog.result['course']
            assignment.name = dialog.result['name']
            assignment.due_date = dialog.result['due_date']
            assignment.priority = dialog.result['priority']
            assignment.status = dialog.result['status']
            self.refresh_assignments()
            self.show_info("Success", "Assignment updated!")
    
    def remove_assignment(self):
        self.show_warning("No Selection", "Click the ⋮ menu on an assignment to remove it.")
    
    def remove_assignment_at(self, idx):
        assignment = self.assignments[idx]
        if self.show_yes_no("Confirm", f"Remove assignment '{assignment.name}'?"):
            self.assignments.pop(idx)
            self.refresh_assignments()
            self.show_info("Success", "Assignment removed!")
    
    def add_exam(self):
        dialog = ExamDialog(self.root, "Add Exam")
        if dialog.result:
            exam = Exam(
                dialog.result['course'],
                dialog.result['date'],
                dialog.result['topics']
            )
            self.exams.append(exam)
            self.refresh_exams()
            self.show_info("Success", "Exam added!")
    
    def update_exam(self):
        self.show_warning("No Selection", "Click the ⋮ menu on an exam to update it.")
    
    def update_exam_at(self, idx):
        exam = self.exams[idx]
        dialog = ExamDialog(self.root, "Update Exam", exam)
        if dialog.result:
            exam.course = dialog.result['course']
            exam.date = dialog.result['date']
            exam.topics = dialog.result['topics']
            self.refresh_exams()
            self.show_info("Success", "Exam updated!")
    
    def remove_exam(self):
        self.show_warning("No Selection", "Click the ⋮ menu on an exam to remove it.")
    
    def remove_exam_at(self, idx):
        exam = self.exams[idx]
        if self.show_yes_no("Confirm", f"Remove {exam.course} exam?"):
            self.exams.pop(idx)
            self.refresh_exams()
            self.show_info("Success", "Exam removed!")
    
    def show_assignment_menu(self, idx, button):
        menu = tk.Menu(self.root, tearoff=0, bg="#3c3c3c", fg=self.fg_color, font=("Arial", 12))
        menu.add_command(label="Update", command=lambda: self.update_assignment_at(idx))
        menu.add_command(label="Remove", command=lambda: self.remove_assignment_at(idx))
        
        # Position menu below button
        x = button.winfo_rootx()
        y = button.winfo_rooty() + button.winfo_height()
        menu.post(x, y)
    
    def show_exam_menu(self, idx, button):
        menu = tk.Menu(self.root, tearoff=0, bg="#3c3c3c", fg=self.fg_color, font=("Arial", 12))
        menu.add_command(label="Update", command=lambda: self.update_exam_at(idx))
        menu.add_command(label="Remove", command=lambda: self.remove_exam_at(idx))
        
        # Position menu below button
        x = button.winfo_rootx()
        y = button.winfo_rooty() + button.winfo_height()
        menu.post(x, y)
    
    def on_closing(self):
        save_data(self.assignments, self.exams)
        self.root.destroy()


class AssignmentDialog:
    def __init__(self, parent, title, assignment=None):
        self.result = None
        
        self.dialog = tk.Toplevel(parent)
        self.dialog.title(title)
        self.dialog.geometry("400x300")
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        # Center dialog on parent window
        self.dialog.update_idletasks()
        parent_x = parent.winfo_x()
        parent_y = parent.winfo_y()
        parent_width = parent.winfo_width()
        parent_height = parent.winfo_height()
        x = parent_x + (parent_width - 400) // 2
        y = parent_y + (parent_height - 300) // 2
        self.dialog.geometry(f"400x300+{x}+{y}")
        
        # Dark theme colors
        bg_color = "#2b2b2b"
        fg_color = "#e0e0e0"
        entry_bg = "#3c3c3c"
        
        self.dialog.configure(bg=bg_color)
        
        # Course
        tk.Label(self.dialog, text="Course:", bg=bg_color, fg=fg_color).grid(row=0, column=0, padx=10, pady=10, sticky='e')
        self.course_entry = tk.Entry(self.dialog, width=30, bg=entry_bg, fg=fg_color, insertbackground=fg_color)
        self.course_entry.grid(row=0, column=1, padx=10, pady=10)
        
        # Name
        tk.Label(self.dialog, text="Assignment Name:", bg=bg_color, fg=fg_color).grid(row=1, column=0, padx=10, pady=10, sticky='e')
        self.name_entry = tk.Entry(self.dialog, width=30, bg=entry_bg, fg=fg_color, insertbackground=fg_color)
        self.name_entry.grid(row=1, column=1, padx=10, pady=10)
        
        # Due Date
        tk.Label(self.dialog, text="Due Date (YYYY-MM-DD):", bg=bg_color, fg=fg_color).grid(row=2, column=0, padx=10, pady=10, sticky='e')
        self.due_date_entry = tk.Entry(self.dialog, width=30, bg=entry_bg, fg=fg_color, insertbackground=fg_color)
        self.due_date_entry.grid(row=2, column=1, padx=10, pady=10)
        
        # Priority
        tk.Label(self.dialog, text="Priority:", bg=bg_color, fg=fg_color).grid(row=3, column=0, padx=10, pady=10, sticky='e')
        self.priority_var = tk.StringVar(value="Medium")
        priority_combo = ttk.Combobox(self.dialog, textvariable=self.priority_var, 
                                      values=["High", "Medium", "Low"], width=27)
        priority_combo.grid(row=3, column=1, padx=10, pady=10)
        
        # Status
        tk.Label(self.dialog, text="Status:", bg=bg_color, fg=fg_color).grid(row=4, column=0, padx=10, pady=10, sticky='e')
        self.status_var = tk.StringVar(value="Not started")
        status_combo = ttk.Combobox(self.dialog, textvariable=self.status_var,
                                    values=["Not started", "In progress", "Completed"], width=27)
        status_combo.grid(row=4, column=1, padx=10, pady=10)
        
        # If updating, populate fields
        if assignment:
            self.course_entry.insert(0, assignment.course)
            self.name_entry.insert(0, assignment.name)
            self.due_date_entry.insert(0, assignment.due_date)
            self.priority_var.set(assignment.priority)
            self.status_var.set(assignment.status)
        
        # Buttons
        btn_frame = tk.Frame(self.dialog, bg=bg_color)
        btn_frame.grid(row=5, column=0, columnspan=2, pady=20)
        
        tk.Button(btn_frame, text="OK", command=self.ok, width=10, bg="#4CAF50", fg="white").pack(side='left', padx=5)
        tk.Button(btn_frame, text="Cancel", command=self.cancel, width=10, bg="#F44336", fg="white").pack(side='left', padx=5)
        
        self.dialog.wait_window()
    
    def ok(self):
        course = self.course_entry.get().strip()
        name = self.name_entry.get().strip()
        due_date = self.due_date_entry.get().strip()
        
        if not course or not name or not due_date:
            show_dark_warning(self.dialog, "Missing Fields", "Please fill in all fields.")
            return
        
        self.result = {
            'course': course,
            'name': name,
            'due_date': due_date,
            'priority': self.priority_var.get(),
            'status': self.status_var.get()
        }
        self.dialog.destroy()
    
    def cancel(self):
        self.dialog.destroy()


class ExamDialog:
    def __init__(self, parent, title, exam=None):
        self.result = None
        
        self.dialog = tk.Toplevel(parent)
        self.dialog.title(title)
        self.dialog.geometry("400x250")
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        # Center dialog on parent window
        self.dialog.update_idletasks()
        parent_x = parent.winfo_x()
        parent_y = parent.winfo_y()
        parent_width = parent.winfo_width()
        parent_height = parent.winfo_height()
        x = parent_x + (parent_width - 400) // 2
        y = parent_y + (parent_height - 250) // 2
        self.dialog.geometry(f"400x250+{x}+{y}")
        
        # Dark theme colors
        bg_color = "#2b2b2b"
        fg_color = "#e0e0e0"
        entry_bg = "#3c3c3c"
        
        self.dialog.configure(bg=bg_color)
        
        # Course
        tk.Label(self.dialog, text="Course:", bg=bg_color, fg=fg_color).grid(row=0, column=0, padx=10, pady=10, sticky='e')
        self.course_entry = tk.Entry(self.dialog, width=30, bg=entry_bg, fg=fg_color, insertbackground=fg_color)
        self.course_entry.grid(row=0, column=1, padx=10, pady=10)
        
        # Date
        tk.Label(self.dialog, text="Exam Date (YYYY-MM-DD):", bg=bg_color, fg=fg_color).grid(row=1, column=0, padx=10, pady=10, sticky='e')
        self.date_entry = tk.Entry(self.dialog, width=30, bg=entry_bg, fg=fg_color, insertbackground=fg_color)
        self.date_entry.grid(row=1, column=1, padx=10, pady=10)
        
        # Topics
        tk.Label(self.dialog, text="Topics:", bg=bg_color, fg=fg_color).grid(row=2, column=0, padx=10, pady=10, sticky='e')
        self.topics_entry = tk.Entry(self.dialog, width=30, bg=entry_bg, fg=fg_color, insertbackground=fg_color)
        self.topics_entry.grid(row=2, column=1, padx=10, pady=10)
        
        # If updating, populate fields
        if exam:
            self.course_entry.insert(0, exam.course)
            self.date_entry.insert(0, exam.date)
            self.topics_entry.insert(0, exam.topics)
        
        # Buttons
        btn_frame = tk.Frame(self.dialog, bg=bg_color)
        btn_frame.grid(row=3, column=0, columnspan=2, pady=20)
        
        tk.Button(btn_frame, text="OK", command=self.ok, width=10, bg="#4CAF50", fg="white").pack(side='left', padx=5)
        tk.Button(btn_frame, text="Cancel", command=self.cancel, width=10, bg="#F44336", fg="white").pack(side='left', padx=5)
        
        self.dialog.wait_window()
    
    def ok(self):
        course = self.course_entry.get().strip()
        date = self.date_entry.get().strip()
        topics = self.topics_entry.get().strip()
        
        if not course or not date or not topics:
            show_dark_warning(self.dialog, "Missing Fields", "Please fill in all fields.")
            return
        
        self.result = {
            'course': course,
            'date': date,
            'topics': topics
        }
        self.dialog.destroy()
    
    def cancel(self):
        self.dialog.destroy()


def show_dark_warning(parent, title, message):
    """Helper function for dark theme warning dialogs"""
    dialog = tk.Toplevel(parent)
    dialog.title(title)
    dialog.geometry("400x150")
    dialog.transient(parent)
    dialog.grab_set()
    dialog.configure(bg="#2b2b2b")
    
    tk.Label(dialog, text=message, bg="#2b2b2b", fg="#e0e0e0",
            wraplength=350, font=("Arial", 11)).pack(pady=20)
    
    tk.Button(dialog, text="OK", command=dialog.destroy, bg="#FF9800",
             fg="white", font=("Arial", 10), width=10).pack(pady=10)
    
    # Center dialog on parent window
    dialog.update_idletasks()
    parent_x = parent.winfo_x()
    parent_y = parent.winfo_y()
    parent_width = parent.winfo_width()
    parent_height = parent.winfo_height()
    x = parent_x + (parent_width - 400) // 2
    y = parent_y + (parent_height - 150) // 2
    dialog.geometry(f"400x150+{x}+{y}")
    
    dialog.wait_window()


def main():
    root = tk.Tk()
    app = AssignmentTrackerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
