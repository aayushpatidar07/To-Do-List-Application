"""
UI Module for To-Do List Application
Handles all Tkinter GUI components and user interactions
"""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from database import Database


class TodoApp:
    """Main application class for To-Do List GUI"""
    
    def __init__(self, root):
        """
        Initialize the To-Do List application
        
        Args:
            root: Tkinter root window
        """
        self.root = root
        self.root.title("To-Do List Manager")
        self.root.geometry("1000x600")
        self.root.resizable(False, False)
        
        # Initialize database
        self.db = Database()
        
        # Color scheme (Light theme)
        self.bg_color = "#f0f0f0"
        self.frame_bg = "#ffffff"
        self.button_color = "#4CAF50"
        self.button_fg = "#ffffff"
        self.overdue_color = "#ff6b6b"
        
        self.root.configure(bg=self.bg_color)
        
        # Create UI components
        self.create_widgets()
        
        # Load tasks on startup
        self.load_tasks()
        
        # Check for overdue tasks
        self.check_overdue_tasks()
    
    def create_widgets(self):
        """Create all GUI widgets"""
        
        # Title Label
        title_label = tk.Label(
            self.root,
            text="📝 To-Do List Manager",
            font=("Arial", 24, "bold"),
            bg=self.bg_color,
            fg="#333333"
        )
        title_label.pack(pady=10)
        
        # Main container frame
        main_frame = tk.Frame(self.root, bg=self.bg_color)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Left Frame - Input Fields
        left_frame = tk.Frame(main_frame, bg=self.frame_bg, relief=tk.RIDGE, bd=2)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, padx=(0, 10), pady=5)
        
        # Input Fields
        tk.Label(left_frame, text="Task Details", font=("Arial", 14, "bold"), 
                 bg=self.frame_bg).grid(row=0, column=0, columnspan=2, pady=10)
        
        # Title
        tk.Label(left_frame, text="Title:", font=("Arial", 11), bg=self.frame_bg).grid(
            row=1, column=0, sticky=tk.W, padx=10, pady=5)
        self.title_entry = tk.Entry(left_frame, width=30, font=("Arial", 10))
        self.title_entry.grid(row=1, column=1, padx=10, pady=5)
        
        # Description
        tk.Label(left_frame, text="Description:", font=("Arial", 11), bg=self.frame_bg).grid(
            row=2, column=0, sticky=tk.NW, padx=10, pady=5)
        self.desc_text = tk.Text(left_frame, width=30, height=4, font=("Arial", 10))
        self.desc_text.grid(row=2, column=1, padx=10, pady=5)
        
        # Deadline
        tk.Label(left_frame, text="Deadline:", font=("Arial", 11), bg=self.frame_bg).grid(
            row=3, column=0, sticky=tk.W, padx=10, pady=5)
        self.deadline_entry = tk.Entry(left_frame, width=30, font=("Arial", 10))
        self.deadline_entry.grid(row=3, column=1, padx=10, pady=5)
        self.deadline_entry.insert(0, "YYYY-MM-DD")
        
        # Status
        tk.Label(left_frame, text="Status:", font=("Arial", 11), bg=self.frame_bg).grid(
            row=4, column=0, sticky=tk.W, padx=10, pady=5)
        self.status_var = tk.StringVar(value="Pending")
        status_dropdown = ttk.Combobox(
            left_frame, 
            textvariable=self.status_var, 
            values=["Pending", "Done"],
            state="readonly",
            width=28,
            font=("Arial", 10)
        )
        status_dropdown.grid(row=4, column=1, padx=10, pady=5)
        
        # Buttons Frame
        button_frame = tk.Frame(left_frame, bg=self.frame_bg)
        button_frame.grid(row=5, column=0, columnspan=2, pady=20)
        
        # Add Task Button
        add_btn = tk.Button(
            button_frame,
            text="➕ Add Task",
            command=self.add_task,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 10, "bold"),
            width=12,
            cursor="hand2"
        )
        add_btn.grid(row=0, column=0, padx=5, pady=5)
        
        # Update Task Button
        update_btn = tk.Button(
            button_frame,
            text="✏️ Update Task",
            command=self.update_task,
            bg="#2196F3",
            fg="white",
            font=("Arial", 10, "bold"),
            width=12,
            cursor="hand2"
        )
        update_btn.grid(row=0, column=1, padx=5, pady=5)
        
        # Delete Task Button
        delete_btn = tk.Button(
            button_frame,
            text="🗑️ Delete Task",
            command=self.delete_task,
            bg="#f44336",
            fg="white",
            font=("Arial", 10, "bold"),
            width=12,
            cursor="hand2"
        )
        delete_btn.grid(row=1, column=0, padx=5, pady=5)
        
        # Clear Fields Button
        clear_btn = tk.Button(
            button_frame,
            text="🔄 Clear Fields",
            command=self.clear_fields,
            bg="#FF9800",
            fg="white",
            font=("Arial", 10, "bold"),
            width=12,
            cursor="hand2"
        )
        clear_btn.grid(row=1, column=1, padx=5, pady=5)
        
        # Right Frame - Task List
        right_frame = tk.Frame(main_frame, bg=self.frame_bg, relief=tk.RIDGE, bd=2)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, pady=5)
        
        # Search Frame
        search_frame = tk.Frame(right_frame, bg=self.frame_bg)
        search_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(search_frame, text="Search:", font=("Arial", 11), bg=self.frame_bg).pack(
            side=tk.LEFT, padx=5)
        self.search_entry = tk.Entry(search_frame, width=30, font=("Arial", 10))
        self.search_entry.pack(side=tk.LEFT, padx=5)
        
        search_btn = tk.Button(
            search_frame,
            text="🔍 Search",
            command=self.search_tasks,
            bg="#9C27B0",
            fg="white",
            font=("Arial", 10, "bold"),
            cursor="hand2"
        )
        search_btn.pack(side=tk.LEFT, padx=5)
        
        show_all_btn = tk.Button(
            search_frame,
            text="📋 Show All",
            command=self.load_tasks,
            bg="#607D8B",
            fg="white",
            font=("Arial", 10, "bold"),
            cursor="hand2"
        )
        show_all_btn.pack(side=tk.LEFT, padx=5)
        
        # Treeview Frame
        tree_frame = tk.Frame(right_frame, bg=self.frame_bg)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Scrollbars
        tree_scroll_y = tk.Scrollbar(tree_frame)
        tree_scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        
        tree_scroll_x = tk.Scrollbar(tree_frame, orient=tk.HORIZONTAL)
        tree_scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Treeview
        self.task_tree = ttk.Treeview(
            tree_frame,
            columns=("ID", "Title", "Description", "Deadline", "Status"),
            show="headings",
            yscrollcommand=tree_scroll_y.set,
            xscrollcommand=tree_scroll_x.set,
            height=15
        )
        
        tree_scroll_y.config(command=self.task_tree.yview)
        tree_scroll_x.config(command=self.task_tree.xview)
        
        # Define columns
        self.task_tree.heading("ID", text="ID")
        self.task_tree.heading("Title", text="Title")
        self.task_tree.heading("Description", text="Description")
        self.task_tree.heading("Deadline", text="Deadline")
        self.task_tree.heading("Status", text="Status")
        
        self.task_tree.column("ID", width=50, anchor=tk.CENTER)
        self.task_tree.column("Title", width=150, anchor=tk.W)
        self.task_tree.column("Description", width=250, anchor=tk.W)
        self.task_tree.column("Deadline", width=100, anchor=tk.CENTER)
        self.task_tree.column("Status", width=80, anchor=tk.CENTER)
        
        self.task_tree.pack(fill=tk.BOTH, expand=True)
        
        # Bind double-click to load task for editing
        self.task_tree.bind("<Double-1>", self.load_selected_task)
        
        # Configure tags for overdue tasks
        self.task_tree.tag_configure('overdue', background=self.overdue_color, foreground='white')
    
    def add_task(self):
        """Add a new task to the database"""
        title = self.title_entry.get().strip()
        description = self.desc_text.get("1.0", tk.END).strip()
        deadline = self.deadline_entry.get().strip()
        status = self.status_var.get()
        
        # Validation
        if not title:
            messagebox.showerror("Error", "Please enter a task title!")
            return
        
        if not deadline or deadline == "YYYY-MM-DD":
            messagebox.showerror("Error", "Please enter a valid deadline!")
            return
        
        # Validate date format
        try:
            datetime.strptime(deadline, '%Y-%m-%d')
        except ValueError:
            messagebox.showerror("Error", "Invalid date format! Use YYYY-MM-DD")
            return
        
        # Add to database
        if self.db.add_task(title, description, deadline, status):
            messagebox.showinfo("Success", "Task added successfully!")
            self.clear_fields()
            self.load_tasks()
        else:
            messagebox.showerror("Error", "Failed to add task!")
    
    def update_task(self):
        """Update the selected task"""
        selected_item = self.task_tree.selection()
        
        if not selected_item:
            messagebox.showerror("Error", "Please select a task to update!")
            return
        
        # Get selected task ID
        task_id = self.task_tree.item(selected_item)['values'][0]
        
        title = self.title_entry.get().strip()
        description = self.desc_text.get("1.0", tk.END).strip()
        deadline = self.deadline_entry.get().strip()
        status = self.status_var.get()
        
        # Validation
        if not title:
            messagebox.showerror("Error", "Please enter a task title!")
            return
        
        if not deadline or deadline == "YYYY-MM-DD":
            messagebox.showerror("Error", "Please enter a valid deadline!")
            return
        
        # Validate date format
        try:
            datetime.strptime(deadline, '%Y-%m-%d')
        except ValueError:
            messagebox.showerror("Error", "Invalid date format! Use YYYY-MM-DD")
            return
        
        # Update in database
        if self.db.update_task(task_id, title, description, deadline, status):
            messagebox.showinfo("Success", "Task updated successfully!")
            self.clear_fields()
            self.load_tasks()
        else:
            messagebox.showerror("Error", "Failed to update task!")
    
    def delete_task(self):
        """Delete the selected task with confirmation"""
        selected_item = self.task_tree.selection()
        
        if not selected_item:
            messagebox.showerror("Error", "Please select a task to delete!")
            return
        
        # Get selected task ID
        task_id = self.task_tree.item(selected_item)['values'][0]
        task_title = self.task_tree.item(selected_item)['values'][1]
        
        # Confirmation dialog
        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete task:\n'{task_title}'?"
        )
        
        if confirm:
            if self.db.delete_task(task_id):
                messagebox.showinfo("Success", "Task deleted successfully!")
                self.clear_fields()
                self.load_tasks()
            else:
                messagebox.showerror("Error", "Failed to delete task!")
    
    def load_tasks(self):
        """Load all tasks from database and display in treeview"""
        # Clear existing items
        for item in self.task_tree.get_children():
            self.task_tree.delete(item)
        
        # Fetch tasks from database
        tasks = self.db.get_all_tasks()
        today = datetime.now().strftime('%Y-%m-%d')
        
        # Insert tasks into treeview
        for task in tasks:
            task_id, title, description, deadline, status = task
            
            # Check if task is overdue
            if deadline < today and status == "Pending":
                self.task_tree.insert(
                    "",
                    tk.END,
                    values=(task_id, title, description, deadline, status),
                    tags=('overdue',)
                )
            else:
                self.task_tree.insert(
                    "",
                    tk.END,
                    values=(task_id, title, description, deadline, status)
                )
    
    def search_tasks(self):
        """Search tasks by title"""
        search_term = self.search_entry.get().strip()
        
        if not search_term:
            messagebox.showwarning("Warning", "Please enter a search term!")
            return
        
        # Clear existing items
        for item in self.task_tree.get_children():
            self.task_tree.delete(item)
        
        # Search in database
        tasks = self.db.search_tasks(search_term)
        today = datetime.now().strftime('%Y-%m-%d')
        
        if not tasks:
            messagebox.showinfo("No Results", f"No tasks found matching '{search_term}'")
            return
        
        # Insert matching tasks
        for task in tasks:
            task_id, title, description, deadline, status = task
            
            # Check if task is overdue
            if deadline < today and status == "Pending":
                self.task_tree.insert(
                    "",
                    tk.END,
                    values=(task_id, title, description, deadline, status),
                    tags=('overdue',)
                )
            else:
                self.task_tree.insert(
                    "",
                    tk.END,
                    values=(task_id, title, description, deadline, status)
                )
    
    def load_selected_task(self, event):
        """Load selected task data into input fields for editing"""
        selected_item = self.task_tree.selection()
        
        if selected_item:
            task_data = self.task_tree.item(selected_item)['values']
            
            # Clear and populate fields
            self.clear_fields()
            
            self.title_entry.insert(0, task_data[1])
            self.desc_text.insert("1.0", task_data[2])
            self.deadline_entry.delete(0, tk.END)
            self.deadline_entry.insert(0, task_data[3])
            self.status_var.set(task_data[4])
    
    def clear_fields(self):
        """Clear all input fields"""
        self.title_entry.delete(0, tk.END)
        self.desc_text.delete("1.0", tk.END)
        self.deadline_entry.delete(0, tk.END)
        self.deadline_entry.insert(0, "YYYY-MM-DD")
        self.status_var.set("Pending")
        self.search_entry.delete(0, tk.END)
        
        # Clear selection in treeview
        for item in self.task_tree.selection():
            self.task_tree.selection_remove(item)
    
    def check_overdue_tasks(self):
        """Check for overdue tasks and show alert"""
        overdue_tasks = self.db.get_overdue_tasks()
        
        if overdue_tasks:
            overdue_count = len(overdue_tasks)
            task_list = "\n".join([f"• {task[1]} (Due: {task[3]})" for task in overdue_tasks[:5]])
            
            if overdue_count > 5:
                task_list += f"\n... and {overdue_count - 5} more"
            
            messagebox.showwarning(
                "⚠️ Overdue Tasks Alert",
                f"You have {overdue_count} overdue task(s):\n\n{task_list}\n\nPlease complete or update them!"
            )
