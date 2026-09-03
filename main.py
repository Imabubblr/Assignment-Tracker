# main.py
import tkinter as tk
import customtkinter as ctk
from datetime import datetime, timedelta
from storage import load_data, save_data
from models import Assignment, Exam
from course_manager import CourseManager
from dialogs import (
    DateEditDialog,
    PriorityEditDialog,
    StatusEditDialog,
    AssignmentDialog,
    ExamDialog,
)

# Import the open_calendar method from DateEditDialog
from dialogs import DateEditDialog

# Import the LATE priority from dialogs
from dialogs import ACCENT_COLOR, SUCCESS_COLOR, DANGER_COLOR, CARD_COLOR, TEXT_PRIMARY, TEXT_MUTED


class AssignmentTrackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Assignment Tracker")
        self.root.geometry("800x600")

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Clean dark palette
        self.bg_color = "#0f1115"
        self.surface_color = "#171a21"
        self.card_color = "#1e222b"
        self.border_color = "#2a2f3a"
        self.text_primary = "#e6e8ee"
        self.text_muted = "#9aa3b2"
        self.accent_color = "#3b82f6"
        self.accent_hover = "#2563eb"
        self.success_color = "#22c55e"
        self.warning_color = "#f59e0b"
        self.danger_color = "#ef4444"

        self.font_title = ctk.CTkFont(family="Segoe UI", size=18, weight="bold")
        self.font_section = ctk.CTkFont(family="Segoe UI", size=13, weight="bold")
        self.font_body = ctk.CTkFont(family="Segoe UI", size=12)
        self.font_small = ctk.CTkFont(family="Segoe UI", size=11)
        
        self.root.configure(fg_color=self.bg_color)
        
        # Load data
        self.assignments, self.exams, self.courses, self.course_colors = load_data()
        self.assignment_blocks = {}
        self.exam_blocks = {}

        self.course_manager = CourseManager(self.courses, self.course_colors)
        if not self.course_manager.courses:
            derived = sorted({a.course for a in self.assignments} | {e.course for e in self.exams})
            for course in derived:
                self.course_manager.ensure(course)
        
        # Create tab view
        self.tabview = ctk.CTkTabview(
            root,
            fg_color=self.bg_color,
            segmented_button_fg_color=self.surface_color,
            segmented_button_selected_color=self.accent_color,
            segmented_button_selected_hover_color=self.accent_hover,
            segmented_button_unselected_color=self.surface_color,
            segmented_button_unselected_hover_color=self.card_color,
        )
        self.tabview.pack(fill="both", expand=True, padx=10, pady=10)

        self.assignments_tab = self.tabview.add("Assignments")
        self.exams_tab = self.tabview.add("Exams")
        self.courses_tab = self.tabview.add("Courses")
        
        # Configure grid weights for responsive sizing
        self.assignments_tab.grid_rowconfigure(0, weight=1)
        self.assignments_tab.grid_columnconfigure(0, weight=1)
        self.exams_tab.grid_rowconfigure(0, weight=1)
        self.exams_tab.grid_columnconfigure(0, weight=1)
        self.courses_tab.grid_rowconfigure(0, weight=1)
        self.courses_tab.grid_columnconfigure(0, weight=1)
        
        # Setup tabs
        self.setup_assignments_tab()
        self.setup_exams_tab()
        self.setup_courses_tab()
        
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
        dialog = ctk.CTkToplevel(self.root)
        dialog.title(title)
        dialog.geometry("400x150")
        dialog.transient(self.root)
        dialog.grab_set()
        dialog.configure(fg_color=self.surface_color)

        ctk.CTkLabel(
            dialog,
            text=message,
            text_color=self.text_primary,
            wraplength=350,
            font=self.font_body,
        ).pack(pady=20)

        ctk.CTkButton(
            dialog,
            text="OK",
            command=dialog.destroy,
            fg_color=self.success_color,
            text_color="white",
            font=self.font_small,
            width=120,
        ).pack(pady=10)
        
        self.center_window(dialog, 400, 150)
        dialog.wait_window()
    
    def show_warning(self, title, message):
        """Custom dark theme warning dialog"""
        dialog = ctk.CTkToplevel(self.root)
        dialog.title(title)
        dialog.geometry("400x150")
        dialog.transient(self.root)
        dialog.grab_set()
        dialog.configure(fg_color=self.surface_color)

        ctk.CTkLabel(
            dialog,
            text=message,
            text_color=self.text_primary,
            wraplength=350,
            font=self.font_body,
        ).pack(pady=20)

        ctk.CTkButton(
            dialog,
            text="OK",
            command=dialog.destroy,
            fg_color=self.warning_color,
            text_color="white",
            font=self.font_small,
            width=120,
        ).pack(pady=10)
        
        self.center_window(dialog, 400, 150)
        dialog.wait_window()
    
    def show_yes_no(self, title, message):
        """Custom dark theme yes/no dialog"""
        dialog = ctk.CTkToplevel(self.root)
        dialog.title(title)
        dialog.geometry("400x150")
        dialog.transient(self.root)
        dialog.grab_set()
        dialog.configure(fg_color=self.surface_color)

        ctk.CTkLabel(
            dialog,
            text=message,
            text_color=self.text_primary,
            wraplength=350,
            font=self.font_body,
        ).pack(pady=20)
        
        result = [False]
        
        def on_yes():
            result[0] = True
            dialog.destroy()
        
        btn_frame = ctk.CTkFrame(dialog, fg_color=self.surface_color)
        btn_frame.pack(pady=10)

        ctk.CTkButton(
            btn_frame,
            text="Yes",
            command=on_yes,
            fg_color=self.success_color,
            text_color="white",
            font=self.font_small,
            width=80,
        ).pack(side="left", padx=5)
        ctk.CTkButton(
            btn_frame,
            text="No",
            command=dialog.destroy,
            fg_color=self.danger_color,
            text_color="white",
            font=self.font_small,
            width=80,
        ).pack(side="left", padx=5)
        
        self.center_window(dialog, 400, 150)
        dialog.wait_window()
        return result[0]
    
    def _show_popup_menu(self, options, x, y):
        popup = ctk.CTkToplevel(self.root)
        popup.overrideredirect(True)
        popup.geometry(f"+{x}+{y}")
        popup.attributes("-topmost", True)
        popup.configure(fg_color=self.surface_color)

        container = ctk.CTkFrame(
            popup,
            fg_color=self.card_color,
            corner_radius=10,
            border_width=1,
            border_color=self.border_color,
        )
        container.pack(padx=2, pady=2)

        for label, command in options:
            ctk.CTkButton(
                container,
                text=label,
                command=lambda c=command: (c(), popup.destroy()),
                fg_color=self.card_color,
                text_color=self.text_primary,
                hover_color=self.accent_color,
                corner_radius=8,
                width=180,
                height=30,
            ).pack(padx=6, pady=4)

        popup.bind("<FocusOut>", lambda e: popup.destroy())
        popup.focus_force()

    def show_sort_menu(self):
        """Show sort options menu"""
        options = [
            ("Sort by Class", lambda: self.sort_assignments("course")),
            ("Sort by Due Date", lambda: self.sort_assignments("due_date")),
            ("Sort by Priority", lambda: self.sort_assignments("priority")),
            ("Sort by Status", lambda: self.sort_assignments("status")),
        ]
        self._show_popup_menu(options, self.root.winfo_pointerx(), self.root.winfo_pointery())
    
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
        options = [
            ("Sort by Course", lambda: self.sort_exams("course")),
            ("Sort by Date", lambda: self.sort_exams("date")),
            ("Sort by Time", lambda: self.sort_exams("time")),
        ]
        self._show_popup_menu(options, self.root.winfo_pointerx(), self.root.winfo_pointery())
    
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
        badge = ctk.CTkFrame(parent, fg_color=bg_color, corner_radius=12)
        badge.pack(side="left", padx=(0, 8))
        ctk.CTkLabel(
            badge,
            text=text,
            text_color="white",
            font=self.font_small,
        ).pack(padx=8, pady=4)
        return badge

    def _course_color(self, course):
        return self.course_manager.color(course)

    def _show_color_menu(self, course, x, y):
        popup = ctk.CTkToplevel(self.root)
        popup.overrideredirect(True)
        popup.geometry(f"+{x}+{y}")
        popup.attributes("-topmost", True)
        popup.configure(fg_color=self.surface_color)

        container = ctk.CTkFrame(
            popup,
            fg_color=self.card_color,
            corner_radius=10,
            border_width=1,
            border_color=self.border_color,
        )
        container.pack(padx=2, pady=2)

        grid = ctk.CTkFrame(container, fg_color=self.card_color)
        grid.pack(padx=8, pady=8)

        def pick_color(color):
            self.course_manager.set_color(course, color)
            popup.destroy()
            self.refresh_courses()
            self.refresh_assignments()
            self.refresh_exams()

        for i, color in enumerate(self.course_manager.palette):
            btn = ctk.CTkButton(
                grid,
                text="",
                fg_color=color,
                hover_color=color,
                width=28,
                height=28,
                corner_radius=6,
                command=lambda c=color: pick_color(c),
            )
            btn.grid(row=i // 5, column=i % 5, padx=4, pady=4)

        popup.bind("<FocusOut>", lambda e: popup.destroy())
        popup.focus_force()

    def _course_visible(self, course):
        return self.course_manager.is_visible(course)

    def _ensure_course(self, course):
        course = course.strip()
        if not course:
            return
        if self.course_manager.ensure(course):
            self.refresh_courses()

    
    def setup_assignments_tab(self):
        # Main container using grid for responsive layout
        container = ctk.CTkFrame(self.assignments_tab, fg_color=self.bg_color)
        container.grid(row=0, column=0, sticky="nsew", padx=10, pady=6)
        container.grid_rowconfigure(1, weight=1)
        container.grid_columnconfigure(0, weight=1)
        
        # Top frame for button and title
        top_frame = ctk.CTkFrame(container, fg_color=self.surface_color, corner_radius=12)
        top_frame.grid(row=0, column=0, sticky="ew", padx=2, pady=(0, 8))
        top_frame.grid_columnconfigure(1, weight=1)
        
        # Add Assignment button
        ctk.CTkButton(
            top_frame,
            text="Add Assignment",
            command=self.add_assignment,
            fg_color=self.accent_color,
            hover_color=self.accent_hover,
            text_color="white",
            font=self.font_body,
            height=36,
            corner_radius=10,
        ).grid(row=0, column=0, sticky="ew", padx=(0, 10))
        
        # Centered title
        ctk.CTkLabel(
            top_frame,
            text="Assignments",
            font=self.font_title,
            text_color=self.text_primary,
        ).grid(row=0, column=1, sticky="ew", pady=10)
        
        # Sort button on the right
        ctk.CTkButton(
            top_frame,
            text="Sort by",
            command=self.show_sort_menu,
            fg_color=self.surface_color,
            hover_color=self.card_color,
            text_color=self.text_primary,
            font=self.font_small,
            height=32,
            corner_radius=10,
        ).grid(row=0, column=2, sticky="ew", padx=(10, 0))

        # Scrollable area for list
        self.assignments_frame = ctk.CTkScrollableFrame(
            container,
            fg_color=self.bg_color,
            corner_radius=0,
        )
        self.assignments_frame.grid(row=1, column=0, sticky="nsew", padx=0, pady=0)
        self.assignments_frame.grid_columnconfigure(0, weight=1)
        self.assignments_frame.grid_columnconfigure(1, weight=1)
        
        self.refresh_assignments()
    
    def setup_exams_tab(self):
        # Main container using grid for responsive layout
        container = ctk.CTkFrame(self.exams_tab, fg_color=self.bg_color)
        container.grid(row=0, column=0, sticky="nsew", padx=10, pady=6)
        container.grid_rowconfigure(1, weight=1)
        container.grid_columnconfigure(0, weight=1)
        
        # Top frame for button and title
        top_frame = ctk.CTkFrame(container, fg_color=self.surface_color, corner_radius=12)
        top_frame.grid(row=0, column=0, sticky="ew", padx=2, pady=(0, 8))
        top_frame.grid_columnconfigure(1, weight=1)
        
        # Add Exam button
        ctk.CTkButton(
            top_frame,
            text="Add Exam",
            command=self.add_exam,
            fg_color=self.accent_color,
            hover_color=self.accent_hover,
            text_color="white",
            font=self.font_body,
            height=36,
            corner_radius=10,
        ).grid(row=0, column=0, sticky="ew", padx=(0, 10))
        
        # Centered title
        ctk.CTkLabel(
            top_frame,
            text="Exams",
            font=self.font_title,
            text_color=self.text_primary,
        ).grid(row=0, column=1, sticky="ew", pady=10)
        
        # Sort button on the right
        ctk.CTkButton(
            top_frame,
            text="Sort",
            command=self.show_exam_sort_menu,
            fg_color=self.surface_color,
            hover_color=self.card_color,
            text_color=self.text_primary,
            font=self.font_small,
            height=32,
            corner_radius=10,
        ).grid(row=0, column=2, sticky="ew", padx=(10, 0))

        # Scrollable area for list
        self.exams_frame = ctk.CTkScrollableFrame(
            container,
            fg_color=self.bg_color,
            corner_radius=0,
        )
        self.exams_frame.grid(row=1, column=0, sticky="nsew", padx=0, pady=0)
        self.exams_frame.grid_columnconfigure(0, weight=1)
        self.exams_frame.grid_columnconfigure(1, weight=1)
        
        self.refresh_exams()

    def setup_courses_tab(self):
        container = ctk.CTkFrame(self.courses_tab, fg_color=self.bg_color)
        container.grid(row=0, column=0, sticky="nsew", padx=10, pady=0)
        container.grid_rowconfigure(1, weight=0)
        container.grid_rowconfigure(2, weight=1)
        container.grid_columnconfigure(0, weight=1)

        header = ctk.CTkFrame(container, fg_color=self.surface_color, corner_radius=12)
        header.grid(row=0, column=0, sticky="ew", padx=2, pady=(0, 0))
        header.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(
            header,
            text="Courses",
            font=self.font_title,
            text_color=self.text_primary,
        ).grid(row=0, column=0, sticky="w", padx=10, pady=6)

        controls = ctk.CTkFrame(header, fg_color=self.surface_color)
        controls.grid(row=0, column=1, sticky="e", padx=10, pady=4)

        ctk.CTkButton(
            controls,
            text="Show all",
            command=self.show_all_courses,
            fg_color=self.surface_color,
            hover_color=self.card_color,
            text_color=self.text_primary,
            font=self.font_small,
            height=30,
            corner_radius=10,
        ).pack(side="left", padx=4)

        ctk.CTkButton(
            controls,
            text="Hide all",
            command=self.hide_all_courses,
            fg_color=self.surface_color,
            hover_color=self.card_color,
            text_color=self.text_primary,
            font=self.font_small,
            height=30,
            corner_radius=10,
        ).pack(side="left", padx=4)

        add_panel = ctk.CTkFrame(container, fg_color=self.card_color, corner_radius=12)
        add_panel.grid(row=1, column=0, sticky="ew", padx=2, pady=(0, 4))
        add_panel.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(
            add_panel,
            text="Add course",
            font=self.font_section,
            text_color=self.text_primary,
        ).grid(row=0, column=0, sticky="w", padx=10, pady=0)

        self.course_entry = ctk.CTkEntry(
            add_panel,
            fg_color=self.surface_color,
            text_color=self.text_primary,
            border_color=self.border_color,
            font=self.font_body,
            height=34,
        )
        self.course_entry.grid(row=0, column=1, sticky="ew", padx=10, pady=0)

        ctk.CTkButton(
            add_panel,
            text="Add",
            command=self.add_course,
            fg_color=self.accent_color,
            hover_color=self.accent_hover,
            text_color="white",
            font=self.font_small,
            height=34,
            corner_radius=10,
        ).grid(row=0, column=2, sticky="e", padx=10, pady=0)

        self.courses_frame = ctk.CTkScrollableFrame(
            container,
            fg_color=self.bg_color,
            corner_radius=0,
        )
        self.courses_frame.grid(row=2, column=0, sticky="nsew", padx=0, pady=(0, 2))
        self.courses_frame.grid_columnconfigure(0, weight=1)

        self.refresh_courses()
    
    def refresh_assignments(self):
        old_widgets = list(self.assignments_frame.winfo_children())
        self.assignment_blocks = {}
        self._regrid_assignment_blocks(full_rebuild=True)
        for widget in old_widgets:
            widget.destroy()

    def _visible_assignment_indices(self):
            visible_indices = []
            for i, a in enumerate(self.assignments):
                if not self._course_visible(a.course):
                    continue
                
                # Filter out completed assignments (hide them from view)
                if a.status == "Completed":
                    continue
                
                visible_indices.append(i)
            return visible_indices

    def _update_assignment_priorities(self):
            """Update assignment priorities based on deadlines - set to LATE if due date passed"""
            today = datetime.now().date()
            for assignment in self.assignments:
                # Only update if assignment is not already LATE
                if assignment.priority != "LATE":
                    # Parse due date
                    try:
                        # Convert due_date string to date
                        if assignment.due_date:
                            # Due date is stored as string "YYYY-MM-DD"
                            due_date = datetime.strptime(assignment.due_date, "%Y-%m-%d").date()
                        
                            # If due date has passed, set priority to LATE
                            if due_date < today:
                                assignment.priority = "LATE"
                                # Update the assignment block to reflect the priority change
                                self.update_assignment_block(self.assignments.index(assignment))
                    except (ValueError, AttributeError):
                        # Skip if date parsing fails
                        continue

    def _regrid_assignment_blocks(self, full_rebuild=False):
        visible = self._visible_assignment_indices()
        for display_idx, idx in enumerate(visible):
            if full_rebuild or idx not in self.assignment_blocks:
                block = self._make_assignment_block(idx, self.assignments[idx])
                self.assignment_blocks[idx] = block
            block = self.assignment_blocks[idx]
            row = display_idx // 2
            col = display_idx % 2
            block.grid(row=row, column=col, sticky="nsew", padx=5, pady=5)

        for idx in list(self.assignment_blocks.keys()):
            if idx not in visible:
                self.assignment_blocks[idx].destroy()
                del self.assignment_blocks[idx]

    def update_assignment_block(self, idx):
        if idx < 0 or idx >= len(self.assignments):
            return

        old_block = self.assignment_blocks.get(idx)

        if self._course_visible(self.assignments[idx].course):
            self.assignment_blocks[idx] = self._make_assignment_block(idx, self.assignments[idx])
        elif idx in self.assignment_blocks:
            del self.assignment_blocks[idx]

        self._regrid_assignment_blocks()

        if old_block:
            old_block.destroy()

    def _make_assignment_block(self, idx, assignment):
        block = ctk.CTkFrame(
            self.assignments_frame,
            fg_color=self.card_color,
            corner_radius=12,
            border_width=1,
            border_color=self.border_color,
        )

        # Header frame with title and trash button
        header = ctk.CTkFrame(block, fg_color=self.card_color)
        header.pack(fill='x', padx=10, pady=(8, 2))

        title = ctk.CTkLabel(
            header,
            text=f"{assignment.name}",
            font=self.font_section,
            text_color=self.text_primary,
            wraplength=200,
        )
        title.pack(side='left', anchor="w", expand=True)

        edit_btn = ctk.CTkButton(
            header,
            text="Edit",
            font=self.font_small,
            fg_color=self.surface_color,
            text_color=self.text_primary,
            hover_color=self.card_color,
            corner_radius=6,
            width=52,
            height=28,
            command=lambda idx=idx: self.update_assignment_at(idx),
        )
        edit_btn.pack(side='right', padx=6)

        trash_btn = ctk.CTkButton(
            header,
            text="X",
            font=self.font_body,
            fg_color=self.danger_color,
            text_color="white",
            hover_color="#dc2626",
            corner_radius=6,
            width=32,
            height=28,
            command=lambda idx=idx: self.remove_assignment_at(idx)
        )
        trash_btn.pack(side='right')

        # Details frame with rounded rectangles
        details_frame = ctk.CTkFrame(block, fg_color=self.card_color)
        details_frame.pack(anchor="w", padx=10, pady=(2, 8))

        course_color = self._course_color(assignment.course)
        self._create_rounded_rect_label(details_frame, f"{assignment.course}", course_color)
        self._create_rounded_rect_label(details_frame, f"📅 {assignment.due_date}", "#60a5fa")

        priority_colors = {
            "High": self.danger_color,
            "Medium": self.warning_color,
            "Low": "#64748b",
        }
        priority_color = priority_colors.get(assignment.priority, "#64748b")
        priority_badge = self._create_rounded_rect_label(details_frame, f"⚡ {assignment.priority}", priority_color)

        status_colors = {
            "Not started": "#64748b",
            "In progress": self.accent_color,
            "Completed": self.success_color,
        }
        status_color = status_colors.get(assignment.status, "#64748b")
        status_badge = self._create_rounded_rect_label(details_frame, f"✓ {assignment.status}", status_color)

        return block

    def refresh_exams(self):
        old_widgets = list(self.exams_frame.winfo_children())
        self.exam_blocks = {}
        self._regrid_exam_blocks(full_rebuild=True)
        for widget in old_widgets:
            widget.destroy()

    def _visible_exam_indices(self):
        return [i for i, e in enumerate(self.exams) if self._course_visible(e.course)]

    def _regrid_exam_blocks(self, full_rebuild=False):
        visible = self._visible_exam_indices()
        for display_idx, idx in enumerate(visible):
            if full_rebuild or idx not in self.exam_blocks:
                block = self._make_exam_block(idx, self.exams[idx])
                self.exam_blocks[idx] = block
            block = self.exam_blocks[idx]
            row = display_idx // 2
            col = display_idx % 2
            block.grid(row=row, column=col, sticky="nsew", padx=5, pady=5)

        for idx in list(self.exam_blocks.keys()):
            if idx not in visible:
                self.exam_blocks[idx].destroy()
                del self.exam_blocks[idx]

    def update_exam_block(self, idx):
        if idx < 0 or idx >= len(self.exams):
            return

        old_block = self.exam_blocks.get(idx)

        if self._course_visible(self.exams[idx].course):
            self.exam_blocks[idx] = self._make_exam_block(idx, self.exams[idx])
        elif idx in self.exam_blocks:
            del self.exam_blocks[idx]

        self._regrid_exam_blocks()

        if old_block:
            old_block.destroy()

    def _make_exam_block(self, idx, e):
        block = ctk.CTkFrame(
            self.exams_frame,
            fg_color=self.card_color,
            corner_radius=12,
            border_width=1,
            border_color=self.border_color,
        )
        # Header frame with title and trash button
        header = ctk.CTkFrame(block, fg_color=self.card_color)
        header.pack(fill='x', padx=10, pady=(8, 2))

        exam_type = getattr(e, "exam_type", "Exam")
        title = ctk.CTkLabel(
            header,
            text=f"{exam_type}",
            font=self.font_section,
            text_color=self.text_primary,
            wraplength=200,
        )
        title.pack(side='left', anchor="w", expand=True)

        edit_btn = ctk.CTkButton(
            header,
            text="Edit",
            font=self.font_small,
            fg_color=self.surface_color,
            text_color=self.text_primary,
            hover_color=self.card_color,
            corner_radius=6,
            width=52,
            height=28,
            command=lambda idx=idx: self.update_exam_at(idx),
        )
        edit_btn.pack(side='right', padx=6)

        # Trash can button for removal
        def create_trash():
            trash_btn = ctk.CTkButton(
                header,
                text="X",
                font=self.font_body,
                fg_color=self.danger_color,
                text_color="white",
                hover_color="#dc2626",
                corner_radius=6,
                width=32,
                height=28,
                command=lambda idx=idx: self.remove_exam_at(idx)
            )
            trash_btn.pack(side='right')
            return trash_btn

        create_trash()

        # Details frame with rounded rectangles
        details_frame = ctk.CTkFrame(block, fg_color=self.card_color)
        details_frame.pack(fill="x", padx=10, pady=(2, 8))

        badges_frame = ctk.CTkFrame(details_frame, fg_color=self.card_color)
        badges_frame.pack(anchor="w")

        # Create rounded rectangle for date with click handler
        def create_date_badge():
            course_color = self._course_color(e.course)
            self._create_rounded_rect_label(badges_frame, f"{e.course}", course_color)
            self._create_rounded_rect_label(badges_frame, f"📅 {e.date}", "#60a5fa")

        create_date_badge()

        def create_location_badge():
            location_text = e.location if getattr(e, "location", "") else "Location TBD"
            self._create_rounded_rect_label(badges_frame, f"📍 {location_text}", "#f97316")

        create_location_badge()

        # Topics label (third line)
        topics_label = ctk.CTkLabel(
            details_frame,
            text=f"Topics: {e.topics}",
            font=self.font_small,
            text_color=self.text_muted,
            wraplength=240,
            justify="left",
        )
        topics_label.pack(anchor="w", padx=6, pady=(6, 2))

        return block
    
    def edit_assignment_date(self, idx):
        """Edit just the due date of an assignment"""
        assignment = self.assignments[idx]
        dialog = DateEditDialog(self.root, "Edit Due Date", assignment.due_date)
        if dialog.result:
            assignment.due_date = dialog.result
            self.update_assignment_block(idx)
    
    def edit_assignment_priority(self, idx, event=None):
        """Edit priority with a dropdown aligned to the clicked badge"""
        assignment = self.assignments[idx]
        def set_priority(value):
            assignment.priority = value
            self.update_assignment_block(idx)

        widget = event.widget if event else self.root
        x = widget.winfo_rootx()
        y = widget.winfo_rooty() + widget.winfo_height()
        options = [(value, lambda v=value: set_priority(v)) for value in ["High", "Medium", "Low"]]
        self._show_popup_menu(options, x, y)
    
    def edit_assignment_status(self, idx, event=None):
        """Edit status with a dropdown aligned to the clicked badge"""
        assignment = self.assignments[idx]
        def set_status(value):
            assignment.status = value
            self.update_assignment_block(idx)

        widget = event.widget if event else self.root
        x = widget.winfo_rootx()
        y = widget.winfo_rooty() + widget.winfo_height()
        options = [(value, lambda v=value: set_status(v)) for value in ["Not started", "In progress", "Completed"]]
        self._show_popup_menu(options, x, y)
    
    def add_assignment(self):
        dialog = AssignmentDialog(self.root, "Add Assignment", courses=self.course_manager.courses)
        if dialog.result:
            assignment = Assignment(
                dialog.result['course'],
                dialog.result['name'],
                dialog.result['due_date'],
                dialog.result['priority'],
                dialog.result['status']
            )
            self.assignments.append(assignment)
            self._ensure_course(assignment.course)
            self.update_assignment_block(len(self.assignments) - 1)
            self.show_info("Success", "Assignment added!")
    
    def update_assignment(self):
        self.show_warning("No Selection", "Click the ⋮ menu on an assignment to update it.")
    
    def update_assignment_at(self, idx):
        assignment = self.assignments[idx]
        dialog = AssignmentDialog(self.root, "Update Assignment", assignment, courses=self.course_manager.courses)
        if dialog.result:
            old_course = assignment.course
            assignment.course = dialog.result['course']
            assignment.name = dialog.result['name']
            assignment.due_date = dialog.result['due_date']
            assignment.priority = dialog.result['priority']
            assignment.status = dialog.result['status']
            if assignment.course != old_course:
                self._ensure_course(assignment.course)
            self.update_assignment_block(idx)
    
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
            self.update_exam_block(idx)
    
    def add_exam(self):
        dialog = ExamDialog(self.root, "Add Exam", courses=self.course_manager.courses)
        if dialog.result:
            exam = Exam(
                course=dialog.result['course'],
                date=dialog.result['date'],
                topics=dialog.result['topics'],
                location=dialog.result['location'],
                exam_type=dialog.result['exam_type']
            )
            self.exams.append(exam)
            self._ensure_course(exam.course)
            self.update_exam_block(len(self.exams) - 1)
            self.show_info("Success", "Exam added!")
    
    def update_exam(self):
        self.show_warning("No Selection", "Click the ⋮ menu on an exam to update it.")
    
    def update_exam_at(self, idx):
        exam = self.exams[idx]
        dialog = ExamDialog(self.root, "Update Exam", exam, courses=self.course_manager.courses)
        if dialog.result:
            old_course = exam.course
            exam.course = dialog.result['course']
            exam.date = dialog.result['date']
            exam.topics = dialog.result['topics']
            exam.location = dialog.result['location']
            exam.exam_type = dialog.result['exam_type']
            if exam.course != old_course:
                self._ensure_course(exam.course)
            self.update_exam_block(idx)
    
    def remove_exam(self):
        self.show_warning("No Selection", "Click the ⋮ menu on an exam to remove it.")
    
    def remove_exam_at(self, idx):
        self.exams.pop(idx)
        self.refresh_exams()
    
    def on_closing(self):
        save_data(
            self.assignments,
            self.exams,
            self.course_manager.courses,
            self.course_manager.colors,
        )
        self.root.destroy()

    def add_course(self):
        name = self.course_entry.get().strip()
        if not name:
            return
        self.course_entry.delete(0, "end")
        self._ensure_course(name)

    def show_all_courses(self):
        self.course_manager.set_filter_all()
        self.refresh_courses()
        self.refresh_assignments()
        self.refresh_exams()

    def hide_all_courses(self):
        self.course_manager.set_filter_none()
        self.refresh_courses()
        self.refresh_assignments()
        self.refresh_exams()

    def refresh_courses(self):
        old_widgets = list(self.courses_frame.winfo_children())

        for course in self.course_manager.courses:
            row = ctk.CTkFrame(self.courses_frame, fg_color=self.card_color, corner_radius=10)
            row.pack(fill="x", padx=6, pady=4)

            badge = ctk.CTkFrame(
                row,
                fg_color=self._course_color(course),
                corner_radius=8,
                width=14,
                height=14,
            )
            badge.pack(side="left", padx=10, pady=10)

            label = ctk.CTkLabel(
                row,
                text=course,
                font=self.font_body,
                text_color=self.text_primary,
            )
            label.pack(side="left", padx=6)

            color_btn = ctk.CTkButton(
                row,
                text="",
                fg_color=self._course_color(course),
                hover_color=self._course_color(course),
                width=24,
                height=24,
                corner_radius=6,
                command=lambda name=course: self._show_color_menu(
                    name,
                    row.winfo_rootx() + row.winfo_width() - 140,
                    row.winfo_rooty() + row.winfo_height(),
                ),
            )
            color_btn.pack(side="right", padx=6)

            delete_btn = ctk.CTkButton(
                row,
                text="X",
                fg_color=self.surface_color,
                hover_color=self.card_color,
                text_color=self.text_primary,
                font=self.font_small,
                width=28,
                height=28,
                corner_radius=8,
                command=lambda name=course: self.delete_course(name),
            )
            delete_btn.pack(side="right", padx=8)

            var = tk.StringVar(value="on" if course in self.course_manager.filter else "off")
            checkbox = ctk.CTkCheckBox(
                row,
                text="Show",
                variable=var,
                onvalue="on",
                offvalue="off",
                text_color=self.text_primary,
                fg_color=self.accent_color,
                font=self.font_small,
            )
            checkbox.pack(side="right", padx=10)

            def toggle_course(name=course, state_var=var):
                if state_var.get() == "on":
                    self.course_manager.filter.add(name)
                else:
                    self.course_manager.filter.discard(name)
                self.refresh_assignments()
                self.refresh_exams()

            checkbox.configure(command=toggle_course)

        for widget in old_widgets:
            widget.destroy()

    def delete_course(self, course):
        if not self.show_yes_no(
            "Delete Course",
            f"Delete '{course}' and all related assignments and exams?",
        ):
            return

        self.assignments = [a for a in self.assignments if a.course != course]
        self.exams = [e for e in self.exams if e.course != course]
        self.course_manager.remove(course)
        self.refresh_courses()
        self.refresh_assignments()
        self.refresh_exams()
def main():
    root = ctk.CTk()
    app = AssignmentTrackerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
