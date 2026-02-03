# main.py
import tkinter as tk
from tkinter import ttk, messagebox
from storage import load_data, save_data
from models import Assignment, Exam
from dialogs import (
    DateEditDialog,
    PriorityEditDialog,
    StatusEditDialog,
    AssignmentDialog,
    ExamDialog,
)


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
        self.assignment_blocks = []
        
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
    
    def _create_rounded_rect_label(self, parent, text, bg_color):
        """Create a label with rounded rectangle background"""
        # Create a canvas for the rounded rectangle
        canvas = tk.Canvas(parent, height=26, bg="#3c3c3c", highlightthickness=0)
        canvas.pack(side='left', padx=(0, 8))
        
        # Measure text to determine width
        temp_label = tk.Label(parent, text=text, font=("Arial", 10))
        temp_label.update_idletasks()
        text_width = temp_label.winfo_reqwidth()
        temp_label.destroy()
        
        # Set canvas width with padding
        canvas_width = text_width + 16
        canvas.config(width=canvas_width)
        
        # Draw rounded rectangle
        radius = 13
        x1, y1 = 0, 0
        x2, y2 = canvas_width, 26
        
        # Create rounded rectangle using arcs and rectangles
        canvas.create_arc(x1, y1, x1 + 2*radius, y1 + 2*radius, start=90, extent=90, fill=bg_color, outline="")
        canvas.create_arc(x2 - 2*radius, y1, x2, y1 + 2*radius, start=0, extent=90, fill=bg_color, outline="")
        canvas.create_arc(x1, y2 - 2*radius, x1 + 2*radius, y2, start=180, extent=90, fill=bg_color, outline="")
        canvas.create_arc(x2 - 2*radius, y2 - 2*radius, x2, y2, start=270, extent=90, fill=bg_color, outline="")
        canvas.create_rectangle(x1 + radius, y1, x2 - radius, y2, fill=bg_color, outline="")
        canvas.create_rectangle(x1, y1 + radius, x2, y2 - radius, fill=bg_color, outline="")
        
        # Add text on top
        canvas.create_text(canvas_width // 2, 13, text=text, fill="white", font=("Arial", 10))
        
        return canvas
    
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
        
        # Configure grid columns for 2-column layout
        scrollable_frame.grid_columnconfigure(0, weight=1)
        scrollable_frame.grid_columnconfigure(1, weight=1)
        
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
        
        # Configure grid columns for 2-column layout
        scrollable_frame.grid_columnconfigure(0, weight=1)
        scrollable_frame.grid_columnconfigure(1, weight=1)
        
        self.exams_frame = scrollable_frame
        
        self.refresh_exams()
    
    def refresh_assignments(self):
        for widget in self.assignments_frame.winfo_children():
            widget.destroy()
        
        self.assignment_blocks = []
        for i, a in enumerate(self.assignments):
            block = self._make_assignment_block(i, a)
            row = i // 2
            col = i % 2
            block.grid(row=row, column=col, sticky="nsew", padx=5, pady=5)
            self.assignment_blocks.append(block)

    def _make_assignment_block(self, idx, assignment):
        block = tk.Frame(self.assignments_frame, bg="#3c3c3c", relief="solid",
                         borderwidth=1, highlightthickness=0)

        # Header frame with title and trash button
        header = tk.Frame(block, bg="#3c3c3c")
        header.pack(fill='x', padx=10, pady=(8, 2))

        title = tk.Label(header, text=f"{assignment.course} - {assignment.name}",
                         font=("Arial", 13, "bold"), bg="#3c3c3c", fg=self.fg_color, wraplength=200)
        title.pack(side='left', anchor="w", expand=True)

        trash_btn = tk.Button(
            header,
            text="🗑",
            font=("Arial", 14),
            bg="#B71C1C",
            fg="white",
            activebackground="#D32F2F",
            activeforeground="white",
            anchor="center",
            justify="center",
            compound="center",
            padx=0,
            pady=0,
            relief="flat",
            width=2,
            height=1,
            command=lambda idx=idx: self.remove_assignment_at(idx)
        )
        trash_btn.pack(side='right')

        # Details frame with rounded rectangles
        details_frame = tk.Frame(block, bg="#3c3c3c")
        details_frame.pack(anchor="w", padx=10, pady=(2, 8))

        self._create_rounded_rect_label(details_frame, f"📅 {assignment.due_date}", "#4A90E2")

        priority_colors = {"High": "#E74C3C", "Medium": "#F39C12", "Low": "#95A5A6"}
        priority_color = priority_colors.get(assignment.priority, "#95A5A6")
        priority_badge = self._create_rounded_rect_label(details_frame, f"⚡ {assignment.priority}", priority_color)
        priority_badge.bind("<Button-1>", lambda e, idx=idx: self.edit_assignment_priority(idx, e))
        priority_badge.config(cursor="hand2")

        status_colors = {"Not started": "#95A5A6", "In progress": "#3498DB", "Completed": "#27AE60"}
        status_color = status_colors.get(assignment.status, "#95A5A6")
        status_badge = self._create_rounded_rect_label(details_frame, f"✓ {assignment.status}", status_color)
        status_badge.bind("<Button-1>", lambda e, idx=idx: self.edit_assignment_status(idx, e))
        status_badge.config(cursor="hand2")

        return block

    def rebuild_assignment_block(self, idx):
        if idx < 0 or idx >= len(self.assignments):
            return

        if idx < len(self.assignment_blocks):
            self.assignment_blocks[idx].destroy()

        block = self._make_assignment_block(idx, self.assignments[idx])
        row = idx // 2
        col = idx % 2
        block.grid(row=row, column=col, sticky="nsew", padx=5, pady=5)

        if idx < len(self.assignment_blocks):
            self.assignment_blocks[idx] = block
        else:
            self.assignment_blocks.append(block)
    
    def refresh_exams(self):
        for widget in self.exams_frame.winfo_children():
            widget.destroy()
        
        for i, e in enumerate(self.exams):
            block = tk.Frame(self.exams_frame, bg="#3c3c3c", relief="solid",
                           borderwidth=1, highlightthickness=0)
            row = i // 2
            col = i % 2
            block.grid(row=row, column=col, sticky="nsew", padx=5, pady=5)
            
            # Header frame with title and trash button
            header = tk.Frame(block, bg="#3c3c3c")
            header.pack(fill='x', padx=10, pady=(8, 2))
            
            exam_type = getattr(e, "exam_type", "Exam")
            title = tk.Label(header, text=f"{e.course} {exam_type}",
                           font=("Arial", 13, "bold"), bg="#3c3c3c", fg=self.fg_color, wraplength=200)
            title.pack(side='left', anchor="w", expand=True)
            
            # Trash can button for removal
            def create_trash(idx=i):
                trash_btn = tk.Button(
                    header,
                    text="🗑",
                    font=("Arial", 14),
                    bg="#B71C1C",
                    fg="white",
                    activebackground="#D32F2F",
                    activeforeground="white",
                    anchor="center",
                    justify="center",
                    compound="center",
                    padx=0,
                    pady=0,
                    relief="flat",
                    width=2,
                    height=1,
                    command=lambda: self.remove_exam_at(idx)
                )
                trash_btn.pack(side='right')
                return trash_btn
            
            create_trash()
            
            # Details frame with rounded rectangles
            details_frame = tk.Frame(block, bg="#3c3c3c")
            details_frame.pack(anchor="w", padx=10, pady=(2, 8))
            
            # Create rounded rectangle for date with click handler
            def create_date_badge(idx=i):
                self._create_rounded_rect_label(details_frame, f"📅 {e.date}", "#9B59B6")
            
            create_date_badge()

            def create_location_badge():
                location_text = e.location if getattr(e, "location", "") else "Location TBD"
                self._create_rounded_rect_label(details_frame, f"📍 {location_text}", "#E67E22")

            create_location_badge()
            
            # Topics label (regular text)
            topics_label = tk.Label(details_frame, text=f"Topics: {e.topics}",
                                   font=("Arial", 11), bg="#3c3c3c", fg="#a0a0a0", wraplength=200)
            topics_label.pack(side='left', padx=(10, 0))
    
    def edit_assignment_date(self, idx):
        """Edit just the due date of an assignment"""
        assignment = self.assignments[idx]
        dialog = DateEditDialog(self.root, "Edit Due Date", assignment.due_date)
        if dialog.result:
            assignment.due_date = dialog.result
            self.refresh_assignments()
    
    def edit_assignment_priority(self, idx, event=None):
        """Edit priority with a dropdown aligned to the clicked badge"""
        assignment = self.assignments[idx]
        menu = tk.Menu(self.root, tearoff=False, bg="#3c3c3c", fg=self.fg_color,
                       activebackground="#2196F3", activeforeground="white")

        def set_priority(value):
            assignment.priority = value
            self.rebuild_assignment_block(idx)

        for value in ["High", "Medium", "Low"]:
            menu.add_command(label=value, command=lambda v=value: set_priority(v))

        widget = event.widget if event else self.root
        x = widget.winfo_rootx()
        y = widget.winfo_rooty() + widget.winfo_height()
        menu.tk_popup(x, y)
        menu.grab_release()
    
    def edit_assignment_status(self, idx, event=None):
        """Edit status with a dropdown aligned to the clicked badge"""
        assignment = self.assignments[idx]
        menu = tk.Menu(self.root, tearoff=False, bg="#3c3c3c", fg=self.fg_color,
                       activebackground="#2196F3", activeforeground="white")

        def set_status(value):
            assignment.status = value
            self.rebuild_assignment_block(idx)

        for value in ["Not started", "In progress", "Completed"]:
            menu.add_command(label=value, command=lambda v=value: set_status(v))

        widget = event.widget if event else self.root
        x = widget.winfo_rootx()
        y = widget.winfo_rooty() + widget.winfo_height()
        menu.tk_popup(x, y)
        menu.grab_release()
    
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
            self.rebuild_assignment_block(idx)
    
    def remove_assignment(self):
        self.show_warning("No Selection", "Click the ⋮ menu on an assignment to remove it.")
    
    def remove_assignment_at(self, idx):
        self.assignments.pop(idx)
        self.refresh_assignments()
    
    def edit_exam_date(self, idx):
        """Edit just the date of an exam"""
        exam = self.exams[idx]
        dialog = DateEditDialog(self.root, "Edit Exam Date", exam.date)
        if dialog.result:
            exam.date = dialog.result
            self.refresh_exams()
    
    def add_exam(self):
        dialog = ExamDialog(self.root, "Add Exam")
        if dialog.result:
            exam = Exam(
                course=dialog.result['course'],
                date=dialog.result['date'],
                topics=dialog.result['topics'],
                location=dialog.result['location'],
                exam_type=dialog.result['exam_type']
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
            exam.location = dialog.result['location']
            exam.exam_type = dialog.result['exam_type']
            self.refresh_exams()
    
    def remove_exam(self):
        self.show_warning("No Selection", "Click the ⋮ menu on an exam to remove it.")
    
    def remove_exam_at(self, idx):
        self.exams.pop(idx)
        self.refresh_exams()
    
    def on_closing(self):
        save_data(self.assignments, self.exams)
        self.root.destroy()
def main():
    root = tk.Tk()
    app = AssignmentTrackerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
