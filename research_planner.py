import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime, timedelta
import sqlite3
import csv
from tkcalendar import DateEntry
import json

class ResearchPlanner:
    def __init__(self, root):
        self.root = root
        self.root.title("Research Task Planner - Lab Management System")
        self.root.geometry("1400x800")
        
        # Initialize database
        self.init_database()
        
        # Color scheme
        self.colors = {
            'bg': '#f0f0f0',
            'primary': '#2c3e50',
            'secondary': '#3498db',
            'success': '#27ae60',
            'warning': '#f39c12',
            'danger': '#e74c3c',
            'high': '#e74c3c',
            'medium': '#f39c12',
            'low': '#3498db'
        }
        
        self.root.configure(bg=self.colors['bg'])
        
        # Status and priority options
        self.status_options = ['Not Started', 'In Progress', 'Completed', 'Blocked', 'On Hold']
        self.priority_options = ['High', 'Medium', 'Low']
        
        # Create UI
        self.create_menu()
        self.create_widgets()
        self.load_initial_data()
        
    def init_database(self):
        """Initialize SQLite database"""
        self.conn = sqlite3.connect('research_planner.db')
        self.cursor = self.conn.cursor()
        
        # Create tasks table
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task_name TEXT NOT NULL,
                description TEXT,
                project TEXT,
                equipment TEXT,
                status TEXT,
                priority TEXT,
                deadline DATE,
                created_date DATE,
                completed_date DATE,
                notes TEXT
            )
        ''')
        
        # Create projects table
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS projects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                project_name TEXT UNIQUE NOT NULL,
                description TEXT,
                start_date DATE,
                target_date DATE,
                status TEXT
            )
        ''')
        
        # Create equipment table
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS equipment (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                equipment_name TEXT UNIQUE NOT NULL,
                description TEXT,
                location TEXT,
                status TEXT
            )
        ''')
        
        self.conn.commit()
        
    def create_menu(self):
        """Create menu bar"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Export Tasks to CSV", command=self.export_tasks)
        file_menu.add_command(label="Import Tasks from CSV", command=self.import_tasks)
        file_menu.add_separator()
        file_menu.add_command(label="Backup Database", command=self.backup_database)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        
        # View menu
        view_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="View", menu=view_menu)
        view_menu.add_command(label="Refresh All", command=self.refresh_all_views)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self.show_about)
        
    def create_widgets(self):
        """Create main widgets"""
        # Create notebook (tabs)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Create tabs
        self.create_dashboard_tab()
        self.create_all_tasks_tab()
        self.create_equipment_view_tab()
        self.create_project_view_tab()
        self.create_calendar_tab()
        self.create_manage_tab()
        
    def create_dashboard_tab(self):
        """Create dashboard overview tab"""
        dashboard_frame = ttk.Frame(self.notebook)
        self.notebook.add(dashboard_frame, text='📊 Dashboard')
        
        # Title
        title = tk.Label(dashboard_frame, text="Research Task Dashboard", 
                        font=('Arial', 18, 'bold'), bg=self.colors['bg'])
        title.pack(pady=10)
        
        # Stats frame
        stats_frame = tk.Frame(dashboard_frame, bg=self.colors['bg'])
        stats_frame.pack(fill='x', padx=20, pady=10)
        
        # Create stat cards
        self.stat_cards = {}
        stat_info = [
            ('total_tasks', 'Total Tasks', self.colors['primary']),
            ('in_progress', 'In Progress', self.colors['secondary']),
            ('completed', 'Completed', self.colors['success']),
            ('overdue', 'Overdue', self.colors['danger']),
            ('due_today', 'Due Today', self.colors['warning']),
            ('high_priority', 'High Priority', self.colors['high'])
        ]
        
        for i, (key, label, color) in enumerate(stat_info):
            row = i // 3
            col = i % 3
            card = self.create_stat_card(stats_frame, label, "0", color)
            card.grid(row=row, column=col, padx=10, pady=10, sticky='ew')
            stats_frame.columnconfigure(col, weight=1)
            self.stat_cards[key] = card
        
        # Recent tasks section
        recent_frame = tk.LabelFrame(dashboard_frame, text="Recent Tasks (Last 7 Days)", 
                                    font=('Arial', 12, 'bold'), bg=self.colors['bg'])
        recent_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Recent tasks treeview
        columns = ('Task', 'Project', 'Status', 'Priority', 'Deadline')
        self.recent_tree = ttk.Treeview(recent_frame, columns=columns, show='tree headings', height=8)
        
        self.recent_tree.heading('#0', text='ID')
        self.recent_tree.column('#0', width=50)
        
        for col in columns:
            self.recent_tree.heading(col, text=col)
            if col == 'Task':
                self.recent_tree.column(col, width=300)
            elif col == 'Deadline':
                self.recent_tree.column(col, width=100)
            else:
                self.recent_tree.column(col, width=120)
        
        scrollbar = ttk.Scrollbar(recent_frame, orient='vertical', command=self.recent_tree.yview)
        self.recent_tree.configure(yscrollcommand=scrollbar.set)
        
        self.recent_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
    def create_stat_card(self, parent, label, value, color):
        """Create a stat card widget"""
        card_frame = tk.Frame(parent, bg=color, relief='raised', borderwidth=2)
        
        value_label = tk.Label(card_frame, text=value, font=('Arial', 24, 'bold'), 
                              bg=color, fg='white')
        value_label.pack(pady=(10, 5))
        
        label_label = tk.Label(card_frame, text=label, font=('Arial', 10), 
                              bg=color, fg='white')
        label_label.pack(pady=(0, 10))
        
        # Store reference to value label for updates
        card_frame.value_label = value_label
        
        return card_frame
        
    def create_all_tasks_tab(self):
        """Create all tasks view tab"""
        tasks_frame = ttk.Frame(self.notebook)
        self.notebook.add(tasks_frame, text='📋 All Tasks')
        
        # Top controls
        control_frame = tk.Frame(tasks_frame, bg=self.colors['bg'])
        control_frame.pack(fill='x', padx=10, pady=10)
        
        # Filter section
        filter_frame = tk.LabelFrame(control_frame, text="Filters", bg=self.colors['bg'])
        filter_frame.pack(side='left', fill='x', expand=True, padx=(0, 10))
        
        tk.Label(filter_frame, text="Status:", bg=self.colors['bg']).grid(row=0, column=0, padx=5, pady=5)
        self.filter_status = ttk.Combobox(filter_frame, values=['All'] + self.status_options, width=15)
        self.filter_status.set('All')
        self.filter_status.grid(row=0, column=1, padx=5, pady=5)
        self.filter_status.bind('<<ComboboxSelected>>', lambda e: self.load_all_tasks())
        
        tk.Label(filter_frame, text="Priority:", bg=self.colors['bg']).grid(row=0, column=2, padx=5, pady=5)
        self.filter_priority = ttk.Combobox(filter_frame, values=['All'] + self.priority_options, width=15)
        self.filter_priority.set('All')
        self.filter_priority.grid(row=0, column=3, padx=5, pady=5)
        self.filter_priority.bind('<<ComboboxSelected>>', lambda e: self.load_all_tasks())
        
        tk.Label(filter_frame, text="Search:", bg=self.colors['bg']).grid(row=0, column=4, padx=5, pady=5)
        self.search_var = tk.StringVar()
        self.search_var.trace('w', lambda *args: self.load_all_tasks())
        search_entry = tk.Entry(filter_frame, textvariable=self.search_var, width=30)
        search_entry.grid(row=0, column=5, padx=5, pady=5)
        
        # Action buttons
        button_frame = tk.Frame(control_frame, bg=self.colors['bg'])
        button_frame.pack(side='right')
        
        tk.Button(button_frame, text="➕ New Task", command=self.add_task_dialog,
                 bg=self.colors['success'], fg='white', font=('Arial', 10, 'bold'),
                 padx=15, pady=5).pack(side='left', padx=5)
        
        tk.Button(button_frame, text="✏️ Edit Task", command=self.edit_task_dialog,
                 bg=self.colors['secondary'], fg='white', font=('Arial', 10, 'bold'),
                 padx=15, pady=5).pack(side='left', padx=5)
        
        tk.Button(button_frame, text="🗑️ Delete Task", command=self.delete_task,
                 bg=self.colors['danger'], fg='white', font=('Arial', 10, 'bold'),
                 padx=15, pady=5).pack(side='left', padx=5)
        
        # Treeview
        tree_frame = tk.Frame(tasks_frame)
        tree_frame.pack(fill='both', expand=True, padx=10, pady=(0, 10))
        
        columns = ('Task', 'Project', 'Equipment', 'Status', 'Priority', 'Deadline', 'Notes')
        self.all_tasks_tree = ttk.Treeview(tree_frame, columns=columns, show='tree headings')
        
        self.all_tasks_tree.heading('#0', text='ID')
        self.all_tasks_tree.column('#0', width=50)
        
        for col in columns:
            self.all_tasks_tree.heading(col, text=col)
            if col == 'Task':
                self.all_tasks_tree.column(col, width=250)
            elif col == 'Notes':
                self.all_tasks_tree.column(col, width=200)
            else:
                self.all_tasks_tree.column(col, width=120)
        
        scrollbar_y = ttk.Scrollbar(tree_frame, orient='vertical', command=self.all_tasks_tree.yview)
        scrollbar_x = ttk.Scrollbar(tree_frame, orient='horizontal', command=self.all_tasks_tree.xview)
        self.all_tasks_tree.configure(yscrollcommand=scrollbar_y.set, xscrollcommand=scrollbar_x.set)
        
        self.all_tasks_tree.grid(row=0, column=0, sticky='nsew')
        scrollbar_y.grid(row=0, column=1, sticky='ns')
        scrollbar_x.grid(row=1, column=0, sticky='ew')
        
        tree_frame.grid_rowconfigure(0, weight=1)
        tree_frame.grid_columnconfigure(0, weight=1)
        
        # Double click to edit
        self.all_tasks_tree.bind('<Double-1>', lambda e: self.edit_task_dialog())
        
    def create_equipment_view_tab(self):
        """Create equipment-based view tab"""
        equipment_frame = ttk.Frame(self.notebook)
        self.notebook.add(equipment_frame, text='🔬 Equipment View')
        
        # Split into two panes
        paned = tk.PanedWindow(equipment_frame, orient='horizontal')
        paned.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Left pane - Equipment list
        left_frame = tk.Frame(paned, bg=self.colors['bg'])
        paned.add(left_frame, width=300)
        
        tk.Label(left_frame, text="Equipment List", font=('Arial', 12, 'bold'),
                bg=self.colors['bg']).pack(pady=10)
        
        # Equipment listbox
        listbox_frame = tk.Frame(left_frame)
        listbox_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        self.equipment_listbox = tk.Listbox(listbox_frame, font=('Arial', 10))
        scrollbar = ttk.Scrollbar(listbox_frame, orient='vertical', command=self.equipment_listbox.yview)
        self.equipment_listbox.configure(yscrollcommand=scrollbar.set)
        
        self.equipment_listbox.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        self.equipment_listbox.bind('<<ListboxSelect>>', self.on_equipment_selected)
        
        # Right pane - Tasks for selected equipment
        right_frame = tk.Frame(paned, bg=self.colors['bg'])
        paned.add(right_frame)
        
        self.equipment_label = tk.Label(right_frame, text="Select equipment to view tasks",
                                       font=('Arial', 12, 'bold'), bg=self.colors['bg'])
        self.equipment_label.pack(pady=10)
        
        # Tasks treeview
        tree_frame = tk.Frame(right_frame)
        tree_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        columns = ('Task', 'Project', 'Status', 'Priority', 'Deadline')
        self.equipment_tasks_tree = ttk.Treeview(tree_frame, columns=columns, show='tree headings')
        
        self.equipment_tasks_tree.heading('#0', text='ID')
        self.equipment_tasks_tree.column('#0', width=50)
        
        for col in columns:
            self.equipment_tasks_tree.heading(col, text=col)
            if col == 'Task':
                self.equipment_tasks_tree.column(col, width=300)
            else:
                self.equipment_tasks_tree.column(col, width=120)
        
        scrollbar = ttk.Scrollbar(tree_frame, orient='vertical', command=self.equipment_tasks_tree.yview)
        self.equipment_tasks_tree.configure(yscrollcommand=scrollbar.set)
        
        self.equipment_tasks_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
    def create_project_view_tab(self):
        """Create project-based view tab"""
        project_frame = ttk.Frame(self.notebook)
        self.notebook.add(project_frame, text='📁 Project View')
        
        # Split into two panes
        paned = tk.PanedWindow(project_frame, orient='horizontal')
        paned.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Left pane - Project list
        left_frame = tk.Frame(paned, bg=self.colors['bg'])
        paned.add(left_frame, width=300)
        
        tk.Label(left_frame, text="Projects", font=('Arial', 12, 'bold'),
                bg=self.colors['bg']).pack(pady=10)
        
        # Project listbox
        listbox_frame = tk.Frame(left_frame)
        listbox_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        self.project_listbox = tk.Listbox(listbox_frame, font=('Arial', 10))
        scrollbar = ttk.Scrollbar(listbox_frame, orient='vertical', command=self.project_listbox.yview)
        self.project_listbox.configure(yscrollcommand=scrollbar.set)
        
        self.project_listbox.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        self.project_listbox.bind('<<ListboxSelect>>', self.on_project_selected)
        
        # Right pane - Tasks for selected project
        right_frame = tk.Frame(paned, bg=self.colors['bg'])
        paned.add(right_frame)
        
        self.project_label = tk.Label(right_frame, text="Select project to view tasks",
                                     font=('Arial', 12, 'bold'), bg=self.colors['bg'])
        self.project_label.pack(pady=10)
        
        # Project info frame
        self.project_info_frame = tk.LabelFrame(right_frame, text="Project Details",
                                               bg=self.colors['bg'], font=('Arial', 10, 'bold'))
        self.project_info_frame.pack(fill='x', padx=10, pady=5)
        
        self.project_info_text = tk.Text(self.project_info_frame, height=4, wrap='word',
                                        font=('Arial', 9))
        self.project_info_text.pack(fill='x', padx=5, pady=5)
        
        # Tasks treeview
        tree_frame = tk.Frame(right_frame)
        tree_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        columns = ('Task', 'Equipment', 'Status', 'Priority', 'Deadline')
        self.project_tasks_tree = ttk.Treeview(tree_frame, columns=columns, show='tree headings')
        
        self.project_tasks_tree.heading('#0', text='ID')
        self.project_tasks_tree.column('#0', width=50)
        
        for col in columns:
            self.project_tasks_tree.heading(col, text=col)
            if col == 'Task':
                self.project_tasks_tree.column(col, width=300)
            else:
                self.project_tasks_tree.column(col, width=120)
        
        scrollbar = ttk.Scrollbar(tree_frame, orient='vertical', command=self.project_tasks_tree.yview)
        self.project_tasks_tree.configure(yscrollcommand=scrollbar.set)
        
        self.project_tasks_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
    def create_calendar_tab(self):
        """Create calendar view tab"""
        calendar_frame = ttk.Frame(self.notebook)
        self.notebook.add(calendar_frame, text='📅 Calendar')
        
        tk.Label(calendar_frame, text="Task Calendar View", font=('Arial', 16, 'bold'),
                bg=self.colors['bg']).pack(pady=10)
        
        # Month selection
        month_frame = tk.Frame(calendar_frame, bg=self.colors['bg'])
        month_frame.pack(pady=10)
        
        tk.Label(month_frame, text="View Month:", bg=self.colors['bg'],
                font=('Arial', 10)).pack(side='left', padx=5)
        
        self.calendar_month = DateEntry(month_frame, width=15, background='darkblue',
                                        foreground='white', borderwidth=2)
        self.calendar_month.pack(side='left', padx=5)
        
        tk.Button(month_frame, text="Show Tasks", command=self.load_calendar_view,
                 bg=self.colors['secondary'], fg='white', font=('Arial', 10, 'bold'),
                 padx=15, pady=5).pack(side='left', padx=5)
        
        # Calendar tasks treeview
        tree_frame = tk.Frame(calendar_frame)
        tree_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        columns = ('Date', 'Task', 'Project', 'Equipment', 'Status', 'Priority')
        self.calendar_tree = ttk.Treeview(tree_frame, columns=columns, show='tree headings')
        
        self.calendar_tree.heading('#0', text='ID')
        self.calendar_tree.column('#0', width=50)
        
        for col in columns:
            self.calendar_tree.heading(col, text=col)
            if col == 'Task':
                self.calendar_tree.column(col, width=300)
            elif col == 'Date':
                self.calendar_tree.column(col, width=100)
            else:
                self.calendar_tree.column(col, width=120)
        
        scrollbar = ttk.Scrollbar(tree_frame, orient='vertical', command=self.calendar_tree.yview)
        self.calendar_tree.configure(yscrollcommand=scrollbar.set)
        
        self.calendar_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
    def create_manage_tab(self):
        """Create management tab for projects and equipment"""
        manage_frame = ttk.Frame(self.notebook)
        self.notebook.add(manage_frame, text='⚙️ Manage')
        
        # Create sub-notebook
        sub_notebook = ttk.Notebook(manage_frame)
        sub_notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Projects management
        projects_tab = self.create_projects_management_tab()
        sub_notebook.add(projects_tab, text='Projects')
        
        # Equipment management
        equipment_tab = self.create_equipment_management_tab()
        sub_notebook.add(equipment_tab, text='Equipment')
        
    def create_projects_management_tab(self):
        """Create projects management subtab"""
        frame = tk.Frame(self.notebook)
        
        tk.Label(frame, text="Manage Projects", font=('Arial', 14, 'bold'),
                bg=self.colors['bg']).pack(pady=10)
        
        # Buttons
        button_frame = tk.Frame(frame, bg=self.colors['bg'])
        button_frame.pack(pady=10)
        
        tk.Button(button_frame, text="➕ Add Project", command=self.add_project_dialog,
                 bg=self.colors['success'], fg='white', font=('Arial', 10, 'bold'),
                 padx=15, pady=5).pack(side='left', padx=5)
        
        tk.Button(button_frame, text="✏️ Edit Project", command=self.edit_project_dialog,
                 bg=self.colors['secondary'], fg='white', font=('Arial', 10, 'bold'),
                 padx=15, pady=5).pack(side='left', padx=5)
        
        tk.Button(button_frame, text="🗑️ Delete Project", command=self.delete_project,
                 bg=self.colors['danger'], fg='white', font=('Arial', 10, 'bold'),
                 padx=15, pady=5).pack(side='left', padx=5)
        
        # Treeview
        tree_frame = tk.Frame(frame)
        tree_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        columns = ('Project Name', 'Description', 'Start Date', 'Target Date', 'Status')
        self.projects_tree = ttk.Treeview(tree_frame, columns=columns, show='tree headings')
        
        self.projects_tree.heading('#0', text='ID')
        self.projects_tree.column('#0', width=50)
        
        for col in columns:
            self.projects_tree.heading(col, text=col)
            if col == 'Description':
                self.projects_tree.column(col, width=300)
            else:
                self.projects_tree.column(col, width=150)
        
        scrollbar = ttk.Scrollbar(tree_frame, orient='vertical', command=self.projects_tree.yview)
        self.projects_tree.configure(yscrollcommand=scrollbar.set)
        
        self.projects_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        return frame
        
    def create_equipment_management_tab(self):
        """Create equipment management subtab"""
        frame = tk.Frame(self.notebook)
        
        tk.Label(frame, text="Manage Equipment", font=('Arial', 14, 'bold'),
                bg=self.colors['bg']).pack(pady=10)
        
        # Buttons
        button_frame = tk.Frame(frame, bg=self.colors['bg'])
        button_frame.pack(pady=10)
        
        tk.Button(button_frame, text="➕ Add Equipment", command=self.add_equipment_dialog,
                 bg=self.colors['success'], fg='white', font=('Arial', 10, 'bold'),
                 padx=15, pady=5).pack(side='left', padx=5)
        
        tk.Button(button_frame, text="✏️ Edit Equipment", command=self.edit_equipment_dialog,
                 bg=self.colors['secondary'], fg='white', font=('Arial', 10, 'bold'),
                 padx=15, pady=5).pack(side='left', padx=5)
        
        tk.Button(button_frame, text="🗑️ Delete Equipment", command=self.delete_equipment,
                 bg=self.colors['danger'], fg='white', font=('Arial', 10, 'bold'),
                 padx=15, pady=5).pack(side='left', padx=5)
        
        # Treeview
        tree_frame = tk.Frame(frame)
        tree_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        columns = ('Equipment Name', 'Description', 'Location', 'Status')
        self.equipment_tree = ttk.Treeview(tree_frame, columns=columns, show='tree headings')
        
        self.equipment_tree.heading('#0', text='ID')
        self.equipment_tree.column('#0', width=50)
        
        for col in columns:
            self.equipment_tree.heading(col, text=col)
            if col == 'Description':
                self.equipment_tree.column(col, width=300)
            else:
                self.equipment_tree.column(col, width=150)
        
        scrollbar = ttk.Scrollbar(tree_frame, orient='vertical', command=self.equipment_tree.yview)
        self.equipment_tree.configure(yscrollcommand=scrollbar.set)
        
        self.equipment_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        return frame
        
    def load_initial_data(self):
        """Load initial data into all views"""
        self.load_dashboard()
        self.load_all_tasks()
        self.load_equipment_list()
        self.load_project_list()
        self.load_projects_table()
        self.load_equipment_table()
        
    def load_dashboard(self):
        """Load dashboard statistics"""
        today = datetime.now().date()
        
        # Total tasks
        self.cursor.execute("SELECT COUNT(*) FROM tasks")
        total = self.cursor.fetchone()[0]
        self.stat_cards['total_tasks'].value_label.config(text=str(total))
        
        # In progress
        self.cursor.execute("SELECT COUNT(*) FROM tasks WHERE status = 'In Progress'")
        in_progress = self.cursor.fetchone()[0]
        self.stat_cards['in_progress'].value_label.config(text=str(in_progress))
        
        # Completed
        self.cursor.execute("SELECT COUNT(*) FROM tasks WHERE status = 'Completed'")
        completed = self.cursor.fetchone()[0]
        self.stat_cards['completed'].value_label.config(text=str(completed))
        
        # Overdue
        self.cursor.execute("""
            SELECT COUNT(*) FROM tasks 
            WHERE deadline < ? AND status != 'Completed'
        """, (today,))
        overdue = self.cursor.fetchone()[0]
        self.stat_cards['overdue'].value_label.config(text=str(overdue))
        
        # Due today
        self.cursor.execute("""
            SELECT COUNT(*) FROM tasks 
            WHERE deadline = ? AND status != 'Completed'
        """, (today,))
        due_today = self.cursor.fetchone()[0]
        self.stat_cards['due_today'].value_label.config(text=str(due_today))
        
        # High priority
        self.cursor.execute("""
            SELECT COUNT(*) FROM tasks 
            WHERE priority = 'High' AND status != 'Completed'
        """)
        high_priority = self.cursor.fetchone()[0]
        self.stat_cards['high_priority'].value_label.config(text=str(high_priority))
        
        # Load recent tasks
        seven_days_ago = today - timedelta(days=7)
        self.cursor.execute("""
            SELECT id, task_name, project, status, priority, deadline
            FROM tasks
            WHERE created_date >= ?
            ORDER BY created_date DESC
            LIMIT 20
        """, (seven_days_ago,))
        
        self.recent_tree.delete(*self.recent_tree.get_children())
        
        for row in self.cursor.fetchall():
            task_id, name, project, status, priority, deadline = row
            
            # Color coding
            tags = ()
            if status == 'Completed':
                tags = ('completed',)
            elif deadline and deadline < str(today) and status != 'Completed':
                tags = ('overdue',)
            elif priority == 'High':
                tags = ('high',)
            
            self.recent_tree.insert('', 'end', text=str(task_id),
                                   values=(name, project or '-', status, priority, deadline or '-'),
                                   tags=tags)
        
        # Configure tags
        self.recent_tree.tag_configure('completed', foreground='green')
        self.recent_tree.tag_configure('overdue', foreground='red', font=('Arial', 9, 'bold'))
        self.recent_tree.tag_configure('high', foreground='red')
        
    def load_all_tasks(self):
        """Load all tasks with filters"""
        # Build query
        query = "SELECT id, task_name, project, equipment, status, priority, deadline, notes FROM tasks WHERE 1=1"
        params = []
        
        # Status filter
        if self.filter_status.get() != 'All':
            query += " AND status = ?"
            params.append(self.filter_status.get())
        
        # Priority filter
        if self.filter_priority.get() != 'All':
            query += " AND priority = ?"
            params.append(self.filter_priority.get())
        
        # Search filter
        search_text = self.search_var.get()
        if search_text:
            query += " AND (task_name LIKE ? OR description LIKE ? OR notes LIKE ?)"
            search_param = f"%{search_text}%"
            params.extend([search_param, search_param, search_param])
        
        query += " ORDER BY deadline ASC, priority DESC"
        
        self.cursor.execute(query, params)
        
        # Clear treeview
        self.all_tasks_tree.delete(*self.all_tasks_tree.get_children())
        
        today = datetime.now().date()
        
        for row in self.cursor.fetchall():
            task_id, name, project, equipment, status, priority, deadline, notes = row
            
            # Color coding
            tags = ()
            if status == 'Completed':
                tags = ('completed',)
            elif deadline and deadline < str(today) and status != 'Completed':
                tags = ('overdue',)
            elif priority == 'High':
                tags = ('high',)
            
            self.all_tasks_tree.insert('', 'end', text=str(task_id),
                                      values=(name, project or '-', equipment or '-', 
                                            status, priority, deadline or '-', notes or '-'),
                                      tags=tags)
        
        # Configure tags
        self.all_tasks_tree.tag_configure('completed', foreground='green')
        self.all_tasks_tree.tag_configure('overdue', background='#ffcccc')
        self.all_tasks_tree.tag_configure('high', foreground='red')
        
    def load_equipment_list(self):
        """Load equipment list"""
        self.cursor.execute("SELECT DISTINCT equipment FROM tasks WHERE equipment IS NOT NULL AND equipment != '' ORDER BY equipment")
        
        self.equipment_listbox.delete(0, tk.END)
        for row in self.cursor.fetchall():
            self.equipment_listbox.insert(tk.END, row[0])
            
    def load_project_list(self):
        """Load project list"""
        self.cursor.execute("SELECT DISTINCT project FROM tasks WHERE project IS NOT NULL AND project != '' ORDER BY project")
        
        self.project_listbox.delete(0, tk.END)
        for row in self.cursor.fetchall():
            self.project_listbox.insert(tk.END, row[0])
            
    def on_equipment_selected(self, event):
        """Handle equipment selection"""
        selection = self.equipment_listbox.curselection()
        if not selection:
            return
        
        equipment = self.equipment_listbox.get(selection[0])
        self.equipment_label.config(text=f"Tasks using: {equipment}")
        
        # Load tasks for this equipment
        self.cursor.execute("""
            SELECT id, task_name, project, status, priority, deadline
            FROM tasks
            WHERE equipment = ?
            ORDER BY deadline ASC
        """, (equipment,))
        
        self.equipment_tasks_tree.delete(*self.equipment_tasks_tree.get_children())
        
        today = datetime.now().date()
        
        for row in self.cursor.fetchall():
            task_id, name, project, status, priority, deadline = row
            
            tags = ()
            if status == 'Completed':
                tags = ('completed',)
            elif deadline and deadline < str(today) and status != 'Completed':
                tags = ('overdue',)
            elif priority == 'High':
                tags = ('high',)
            
            self.equipment_tasks_tree.insert('', 'end', text=str(task_id),
                                           values=(name, project or '-', status, priority, deadline or '-'),
                                           tags=tags)
        
        self.equipment_tasks_tree.tag_configure('completed', foreground='green')
        self.equipment_tasks_tree.tag_configure('overdue', background='#ffcccc')
        self.equipment_tasks_tree.tag_configure('high', foreground='red')
        
    def on_project_selected(self, event):
        """Handle project selection"""
        selection = self.project_listbox.curselection()
        if not selection:
            return
        
        project = self.project_listbox.get(selection[0])
        self.project_label.config(text=f"Project: {project}")
        
        # Load project info
        self.cursor.execute("""
            SELECT description, start_date, target_date, status
            FROM projects
            WHERE project_name = ?
        """, (project,))
        
        result = self.cursor.fetchone()
        if result:
            desc, start, target, status = result
            info_text = f"Description: {desc or 'N/A'}\n"
            info_text += f"Start Date: {start or 'N/A'}\n"
            info_text += f"Target Date: {target or 'N/A'}\n"
            info_text += f"Status: {status or 'N/A'}"
            
            self.project_info_text.delete('1.0', tk.END)
            self.project_info_text.insert('1.0', info_text)
        
        # Load tasks for this project
        self.cursor.execute("""
            SELECT id, task_name, equipment, status, priority, deadline
            FROM tasks
            WHERE project = ?
            ORDER BY deadline ASC
        """, (project,))
        
        self.project_tasks_tree.delete(*self.project_tasks_tree.get_children())
        
        today = datetime.now().date()
        
        for row in self.cursor.fetchall():
            task_id, name, equipment, status, priority, deadline = row
            
            tags = ()
            if status == 'Completed':
                tags = ('completed',)
            elif deadline and deadline < str(today) and status != 'Completed':
                tags = ('overdue',)
            elif priority == 'High':
                tags = ('high',)
            
            self.project_tasks_tree.insert('', 'end', text=str(task_id),
                                         values=(name, equipment or '-', status, priority, deadline or '-'),
                                         tags=tags)
        
        self.project_tasks_tree.tag_configure('completed', foreground='green')
        self.project_tasks_tree.tag_configure('overdue', background='#ffcccc')
        self.project_tasks_tree.tag_configure('high', foreground='red')
        
    def load_calendar_view(self):
        """Load calendar view for selected month"""
        selected_date = self.calendar_month.get_date()
        start_date = selected_date.replace(day=1)
        
        # Get last day of month
        if start_date.month == 12:
            end_date = start_date.replace(year=start_date.year + 1, month=1, day=1) - timedelta(days=1)
        else:
            end_date = start_date.replace(month=start_date.month + 1, day=1) - timedelta(days=1)
        
        self.cursor.execute("""
            SELECT id, deadline, task_name, project, equipment, status, priority
            FROM tasks
            WHERE deadline BETWEEN ? AND ?
            ORDER BY deadline ASC, priority DESC
        """, (start_date, end_date))
        
        self.calendar_tree.delete(*self.calendar_tree.get_children())
        
        today = datetime.now().date()
        
        for row in self.cursor.fetchall():
            task_id, deadline, name, project, equipment, status, priority = row
            
            tags = ()
            if status == 'Completed':
                tags = ('completed',)
            elif deadline < str(today) and status != 'Completed':
                tags = ('overdue',)
            elif priority == 'High':
                tags = ('high',)
            
            self.calendar_tree.insert('', 'end', text=str(task_id),
                                    values=(deadline, name, project or '-', equipment or '-', 
                                          status, priority),
                                    tags=tags)
        
        self.calendar_tree.tag_configure('completed', foreground='green')
        self.calendar_tree.tag_configure('overdue', background='#ffcccc')
        self.calendar_tree.tag_configure('high', foreground='red')
        
    def load_projects_table(self):
        """Load projects table"""
        self.cursor.execute("""
            SELECT id, project_name, description, start_date, target_date, status
            FROM projects
            ORDER BY project_name
        """)
        
        self.projects_tree.delete(*self.projects_tree.get_children())
        
        for row in self.cursor.fetchall():
            self.projects_tree.insert('', 'end', text=str(row[0]), values=row[1:])
            
    def load_equipment_table(self):
        """Load equipment table"""
        self.cursor.execute("""
            SELECT id, equipment_name, description, location, status
            FROM equipment
            ORDER BY equipment_name
        """)
        
        self.equipment_tree.delete(*self.equipment_tree.get_children())
        
        for row in self.cursor.fetchall():
            self.equipment_tree.insert('', 'end', text=str(row[0]), values=row[1:])
            
    def add_task_dialog(self):
        """Show add task dialog"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Add New Task")
        dialog.geometry("600x700")
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Get projects and equipment for dropdown
        self.cursor.execute("SELECT project_name FROM projects ORDER BY project_name")
        projects = [row[0] for row in self.cursor.fetchall()]
        
        self.cursor.execute("SELECT equipment_name FROM equipment ORDER BY equipment_name")
        equipment_list = [row[0] for row in self.cursor.fetchall()]
        
        # Form fields
        fields = {}
        row = 0
        
        # Task name
        tk.Label(dialog, text="Task Name *", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='w', padx=10, pady=5)
        fields['task_name'] = tk.Entry(dialog, width=50, font=('Arial', 10))
        fields['task_name'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Description
        tk.Label(dialog, text="Description", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='nw', padx=10, pady=5)
        fields['description'] = tk.Text(dialog, width=50, height=4, font=('Arial', 9))
        fields['description'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Project
        tk.Label(dialog, text="Project", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='w', padx=10, pady=5)
        fields['project'] = ttk.Combobox(dialog, values=projects, width=47, font=('Arial', 10))
        fields['project'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Equipment
        tk.Label(dialog, text="Equipment", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='w', padx=10, pady=5)
        fields['equipment'] = ttk.Combobox(dialog, values=equipment_list, width=47, font=('Arial', 10))
        fields['equipment'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Status
        tk.Label(dialog, text="Status *", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='w', padx=10, pady=5)
        fields['status'] = ttk.Combobox(dialog, values=self.status_options, width=47, font=('Arial', 10))
        fields['status'].set('Not Started')
        fields['status'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Priority
        tk.Label(dialog, text="Priority *", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='w', padx=10, pady=5)
        fields['priority'] = ttk.Combobox(dialog, values=self.priority_options, width=47, font=('Arial', 10))
        fields['priority'].set('Medium')
        fields['priority'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Deadline
        tk.Label(dialog, text="Deadline", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='w', padx=10, pady=5)
        fields['deadline'] = DateEntry(dialog, width=47, background='darkblue',
                                      foreground='white', borderwidth=2)
        fields['deadline'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Notes
        tk.Label(dialog, text="Notes", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='nw', padx=10, pady=5)
        fields['notes'] = tk.Text(dialog, width=50, height=6, font=('Arial', 9))
        fields['notes'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Buttons
        button_frame = tk.Frame(dialog)
        button_frame.grid(row=row, column=0, columnspan=2, pady=20)
        
        def save_task():
            task_name = fields['task_name'].get().strip()
            if not task_name:
                messagebox.showerror("Error", "Task name is required!")
                return
            
            description = fields['description'].get('1.0', tk.END).strip()
            project = fields['project'].get().strip() or None
            equipment = fields['equipment'].get().strip() or None
            status = fields['status'].get()
            priority = fields['priority'].get()
            deadline = fields['deadline'].get_date()
            notes = fields['notes'].get('1.0', tk.END).strip() or None
            created_date = datetime.now().date()
            
            self.cursor.execute("""
                INSERT INTO tasks (task_name, description, project, equipment, status, priority, 
                                 deadline, created_date, notes)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (task_name, description, project, equipment, status, priority, deadline, created_date, notes))
            
            self.conn.commit()
            messagebox.showinfo("Success", "Task added successfully!")
            dialog.destroy()
            self.refresh_all_views()
        
        tk.Button(button_frame, text="💾 Save", command=save_task,
                 bg=self.colors['success'], fg='white', font=('Arial', 11, 'bold'),
                 padx=30, pady=8).pack(side='left', padx=10)
        
        tk.Button(button_frame, text="❌ Cancel", command=dialog.destroy,
                 bg=self.colors['danger'], fg='white', font=('Arial', 11, 'bold'),
                 padx=30, pady=8).pack(side='left', padx=10)
        
    def edit_task_dialog(self):
        """Show edit task dialog"""
        selection = self.all_tasks_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a task to edit!")
            return
        
        task_id = int(self.all_tasks_tree.item(selection[0])['text'])
        
        # Get task data
        self.cursor.execute("""
            SELECT task_name, description, project, equipment, status, priority, deadline, notes
            FROM tasks WHERE id = ?
        """, (task_id,))
        
        task_data = self.cursor.fetchone()
        if not task_data:
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title(f"Edit Task #{task_id}")
        dialog.geometry("600x700")
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Get projects and equipment for dropdown
        self.cursor.execute("SELECT project_name FROM projects ORDER BY project_name")
        projects = [row[0] for row in self.cursor.fetchall()]
        
        self.cursor.execute("SELECT equipment_name FROM equipment ORDER BY equipment_name")
        equipment_list = [row[0] for row in self.cursor.fetchall()]
        
        # Form fields
        fields = {}
        row = 0
        
        # Task name
        tk.Label(dialog, text="Task Name *", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='w', padx=10, pady=5)
        fields['task_name'] = tk.Entry(dialog, width=50, font=('Arial', 10))
        fields['task_name'].insert(0, task_data[0])
        fields['task_name'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Description
        tk.Label(dialog, text="Description", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='nw', padx=10, pady=5)
        fields['description'] = tk.Text(dialog, width=50, height=4, font=('Arial', 9))
        if task_data[1]:
            fields['description'].insert('1.0', task_data[1])
        fields['description'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Project
        tk.Label(dialog, text="Project", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='w', padx=10, pady=5)
        fields['project'] = ttk.Combobox(dialog, values=projects, width=47, font=('Arial', 10))
        if task_data[2]:
            fields['project'].set(task_data[2])
        fields['project'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Equipment
        tk.Label(dialog, text="Equipment", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='w', padx=10, pady=5)
        fields['equipment'] = ttk.Combobox(dialog, values=equipment_list, width=47, font=('Arial', 10))
        if task_data[3]:
            fields['equipment'].set(task_data[3])
        fields['equipment'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Status
        tk.Label(dialog, text="Status *", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='w', padx=10, pady=5)
        fields['status'] = ttk.Combobox(dialog, values=self.status_options, width=47, font=('Arial', 10))
        fields['status'].set(task_data[4])
        fields['status'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Priority
        tk.Label(dialog, text="Priority *", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='w', padx=10, pady=5)
        fields['priority'] = ttk.Combobox(dialog, values=self.priority_options, width=47, font=('Arial', 10))
        fields['priority'].set(task_data[5])
        fields['priority'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Deadline
        tk.Label(dialog, text="Deadline", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='w', padx=10, pady=5)
        fields['deadline'] = DateEntry(dialog, width=47, background='darkblue',
                                      foreground='white', borderwidth=2)
        if task_data[6]:
            fields['deadline'].set_date(datetime.strptime(task_data[6], '%Y-%m-%d').date())
        fields['deadline'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Notes
        tk.Label(dialog, text="Notes", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='nw', padx=10, pady=5)
        fields['notes'] = tk.Text(dialog, width=50, height=6, font=('Arial', 9))
        if task_data[7]:
            fields['notes'].insert('1.0', task_data[7])
        fields['notes'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Buttons
        button_frame = tk.Frame(dialog)
        button_frame.grid(row=row, column=0, columnspan=2, pady=20)
        
        def update_task():
            task_name = fields['task_name'].get().strip()
            if not task_name:
                messagebox.showerror("Error", "Task name is required!")
                return
            
            description = fields['description'].get('1.0', tk.END).strip()
            project = fields['project'].get().strip() or None
            equipment = fields['equipment'].get().strip() or None
            status = fields['status'].get()
            priority = fields['priority'].get()
            deadline = fields['deadline'].get_date()
            notes = fields['notes'].get('1.0', tk.END).strip() or None
            
            # Update completed date if status changed to Completed
            completed_date = None
            if status == 'Completed' and task_data[4] != 'Completed':
                completed_date = datetime.now().date()
            
            self.cursor.execute("""
                UPDATE tasks 
                SET task_name=?, description=?, project=?, equipment=?, status=?, priority=?, 
                    deadline=?, notes=?, completed_date=?
                WHERE id=?
            """, (task_name, description, project, equipment, status, priority, 
                 deadline, notes, completed_date, task_id))
            
            self.conn.commit()
            messagebox.showinfo("Success", "Task updated successfully!")
            dialog.destroy()
            self.refresh_all_views()
        
        tk.Button(button_frame, text="💾 Update", command=update_task,
                 bg=self.colors['success'], fg='white', font=('Arial', 11, 'bold'),
                 padx=30, pady=8).pack(side='left', padx=10)
        
        tk.Button(button_frame, text="❌ Cancel", command=dialog.destroy,
                 bg=self.colors['danger'], fg='white', font=('Arial', 11, 'bold'),
                 padx=30, pady=8).pack(side='left', padx=10)
        
    def delete_task(self):
        """Delete selected task"""
        selection = self.all_tasks_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a task to delete!")
            return
        
        task_id = int(self.all_tasks_tree.item(selection[0])['text'])
        task_name = self.all_tasks_tree.item(selection[0])['values'][0]
        
        if messagebox.askyesno("Confirm Delete", f"Delete task '{task_name}'?"):
            self.cursor.execute("DELETE FROM tasks WHERE id=?", (task_id,))
            self.conn.commit()
            messagebox.showinfo("Success", "Task deleted successfully!")
            self.refresh_all_views()
            
    def add_project_dialog(self):
        """Show add project dialog"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Add New Project")
        dialog.geometry("500x400")
        dialog.transient(self.root)
        dialog.grab_set()
        
        fields = {}
        row = 0
        
        # Project name
        tk.Label(dialog, text="Project Name *", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='w', padx=10, pady=5)
        fields['name'] = tk.Entry(dialog, width=40, font=('Arial', 10))
        fields['name'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Description
        tk.Label(dialog, text="Description", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='nw', padx=10, pady=5)
        fields['description'] = tk.Text(dialog, width=40, height=5, font=('Arial', 9))
        fields['description'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Start date
        tk.Label(dialog, text="Start Date", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='w', padx=10, pady=5)
        fields['start_date'] = DateEntry(dialog, width=37, background='darkblue',
                                        foreground='white', borderwidth=2)
        fields['start_date'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Target date
        tk.Label(dialog, text="Target Date", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='w', padx=10, pady=5)
        fields['target_date'] = DateEntry(dialog, width=37, background='darkblue',
                                         foreground='white', borderwidth=2)
        fields['target_date'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Status
        tk.Label(dialog, text="Status", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='w', padx=10, pady=5)
        fields['status'] = ttk.Combobox(dialog, values=['Active', 'On Hold', 'Completed', 'Cancelled'], width=37)
        fields['status'].set('Active')
        fields['status'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Buttons
        button_frame = tk.Frame(dialog)
        button_frame.grid(row=row, column=0, columnspan=2, pady=20)
        
        def save_project():
            name = fields['name'].get().strip()
            if not name:
                messagebox.showerror("Error", "Project name is required!")
                return
            
            description = fields['description'].get('1.0', tk.END).strip()
            start_date = fields['start_date'].get_date()
            target_date = fields['target_date'].get_date()
            status = fields['status'].get()
            
            try:
                self.cursor.execute("""
                    INSERT INTO projects (project_name, description, start_date, target_date, status)
                    VALUES (?, ?, ?, ?, ?)
                """, (name, description, start_date, target_date, status))
                
                self.conn.commit()
                messagebox.showinfo("Success", "Project added successfully!")
                dialog.destroy()
                self.load_projects_table()
                self.load_project_list()
            except sqlite3.IntegrityError:
                messagebox.showerror("Error", "Project name already exists!")
        
        tk.Button(button_frame, text="💾 Save", command=save_project,
                 bg=self.colors['success'], fg='white', font=('Arial', 11, 'bold'),
                 padx=30, pady=8).pack(side='left', padx=10)
        
        tk.Button(button_frame, text="❌ Cancel", command=dialog.destroy,
                 bg=self.colors['danger'], fg='white', font=('Arial', 11, 'bold'),
                 padx=30, pady=8).pack(side='left', padx=10)
        
    def edit_project_dialog(self):
        """Show edit project dialog"""
        selection = self.projects_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a project to edit!")
            return
        
        project_id = int(self.projects_tree.item(selection[0])['text'])
        
        self.cursor.execute("""
            SELECT project_name, description, start_date, target_date, status
            FROM projects WHERE id = ?
        """, (project_id,))
        
        project_data = self.cursor.fetchone()
        if not project_data:
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title(f"Edit Project: {project_data[0]}")
        dialog.geometry("500x400")
        dialog.transient(self.root)
        dialog.grab_set()
        
        fields = {}
        row = 0
        
        # Project name
        tk.Label(dialog, text="Project Name *", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='w', padx=10, pady=5)
        fields['name'] = tk.Entry(dialog, width=40, font=('Arial', 10))
        fields['name'].insert(0, project_data[0])
        fields['name'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Description
        tk.Label(dialog, text="Description", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='nw', padx=10, pady=5)
        fields['description'] = tk.Text(dialog, width=40, height=5, font=('Arial', 9))
        if project_data[1]:
            fields['description'].insert('1.0', project_data[1])
        fields['description'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Start date
        tk.Label(dialog, text="Start Date", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='w', padx=10, pady=5)
        fields['start_date'] = DateEntry(dialog, width=37, background='darkblue',
                                        foreground='white', borderwidth=2)
        if project_data[2]:
            fields['start_date'].set_date(datetime.strptime(project_data[2], '%Y-%m-%d').date())
        fields['start_date'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Target date
        tk.Label(dialog, text="Target Date", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='w', padx=10, pady=5)
        fields['target_date'] = DateEntry(dialog, width=37, background='darkblue',
                                         foreground='white', borderwidth=2)
        if project_data[3]:
            fields['target_date'].set_date(datetime.strptime(project_data[3], '%Y-%m-%d').date())
        fields['target_date'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Status
        tk.Label(dialog, text="Status", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='w', padx=10, pady=5)
        fields['status'] = ttk.Combobox(dialog, values=['Active', 'On Hold', 'Completed', 'Cancelled'], width=37)
        fields['status'].set(project_data[4] if project_data[4] else 'Active')
        fields['status'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Buttons
        button_frame = tk.Frame(dialog)
        button_frame.grid(row=row, column=0, columnspan=2, pady=20)
        
        def update_project():
            name = fields['name'].get().strip()
            if not name:
                messagebox.showerror("Error", "Project name is required!")
                return
            
            description = fields['description'].get('1.0', tk.END).strip()
            start_date = fields['start_date'].get_date()
            target_date = fields['target_date'].get_date()
            status = fields['status'].get()
            
            try:
                self.cursor.execute("""
                    UPDATE projects 
                    SET project_name=?, description=?, start_date=?, target_date=?, status=?
                    WHERE id=?
                """, (name, description, start_date, target_date, status, project_id))
                
                self.conn.commit()
                messagebox.showinfo("Success", "Project updated successfully!")
                dialog.destroy()
                self.load_projects_table()
                self.load_project_list()
            except sqlite3.IntegrityError:
                messagebox.showerror("Error", "Project name already exists!")
        
        tk.Button(button_frame, text="💾 Update", command=update_project,
                 bg=self.colors['success'], fg='white', font=('Arial', 11, 'bold'),
                 padx=30, pady=8).pack(side='left', padx=10)
        
        tk.Button(button_frame, text="❌ Cancel", command=dialog.destroy,
                 bg=self.colors['danger'], fg='white', font=('Arial', 11, 'bold'),
                 padx=30, pady=8).pack(side='left', padx=10)
        
    def delete_project(self):
        """Delete selected project"""
        selection = self.projects_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a project to delete!")
            return
        
        project_id = int(self.projects_tree.item(selection[0])['text'])
        project_name = self.projects_tree.item(selection[0])['values'][0]
        
        # Check if project has tasks
        self.cursor.execute("SELECT COUNT(*) FROM tasks WHERE project = ?", (project_name,))
        task_count = self.cursor.fetchone()[0]
        
        if task_count > 0:
            if not messagebox.askyesno("Warning", 
                f"Project '{project_name}' has {task_count} task(s). Delete anyway?"):
                return
        
        if messagebox.askyesno("Confirm Delete", f"Delete project '{project_name}'?"):
            self.cursor.execute("DELETE FROM projects WHERE id=?", (project_id,))
            self.conn.commit()
            messagebox.showinfo("Success", "Project deleted successfully!")
            self.load_projects_table()
            self.load_project_list()
            
    def add_equipment_dialog(self):
        """Show add equipment dialog"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Add New Equipment")
        dialog.geometry("500x350")
        dialog.transient(self.root)
        dialog.grab_set()
        
        fields = {}
        row = 0
        
        # Equipment name
        tk.Label(dialog, text="Equipment Name *", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='w', padx=10, pady=5)
        fields['name'] = tk.Entry(dialog, width=40, font=('Arial', 10))
        fields['name'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Description
        tk.Label(dialog, text="Description", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='nw', padx=10, pady=5)
        fields['description'] = tk.Text(dialog, width=40, height=5, font=('Arial', 9))
        fields['description'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Location
        tk.Label(dialog, text="Location", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='w', padx=10, pady=5)
        fields['location'] = tk.Entry(dialog, width=40, font=('Arial', 10))
        fields['location'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Status
        tk.Label(dialog, text="Status", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='w', padx=10, pady=5)
        fields['status'] = ttk.Combobox(dialog, values=['Available', 'In Use', 'Maintenance', 'Broken'], width=37)
        fields['status'].set('Available')
        fields['status'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Buttons
        button_frame = tk.Frame(dialog)
        button_frame.grid(row=row, column=0, columnspan=2, pady=20)
        
        def save_equipment():
            name = fields['name'].get().strip()
            if not name:
                messagebox.showerror("Error", "Equipment name is required!")
                return
            
            description = fields['description'].get('1.0', tk.END).strip()
            location = fields['location'].get().strip()
            status = fields['status'].get()
            
            try:
                self.cursor.execute("""
                    INSERT INTO equipment (equipment_name, description, location, status)
                    VALUES (?, ?, ?, ?)
                """, (name, description, location, status))
                
                self.conn.commit()
                messagebox.showinfo("Success", "Equipment added successfully!")
                dialog.destroy()
                self.load_equipment_table()
                self.load_equipment_list()
            except sqlite3.IntegrityError:
                messagebox.showerror("Error", "Equipment name already exists!")
        
        tk.Button(button_frame, text="💾 Save", command=save_equipment,
                 bg=self.colors['success'], fg='white', font=('Arial', 11, 'bold'),
                 padx=30, pady=8).pack(side='left', padx=10)
        
        tk.Button(button_frame, text="❌ Cancel", command=dialog.destroy,
                 bg=self.colors['danger'], fg='white', font=('Arial', 11, 'bold'),
                 padx=30, pady=8).pack(side='left', padx=10)
        
    def edit_equipment_dialog(self):
        """Show edit equipment dialog"""
        selection = self.equipment_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select equipment to edit!")
            return
        
        equipment_id = int(self.equipment_tree.item(selection[0])['text'])
        
        self.cursor.execute("""
            SELECT equipment_name, description, location, status
            FROM equipment WHERE id = ?
        """, (equipment_id,))
        
        equipment_data = self.cursor.fetchone()
        if not equipment_data:
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title(f"Edit Equipment: {equipment_data[0]}")
        dialog.geometry("500x350")
        dialog.transient(self.root)
        dialog.grab_set()
        
        fields = {}
        row = 0
        
        # Equipment name
        tk.Label(dialog, text="Equipment Name *", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='w', padx=10, pady=5)
        fields['name'] = tk.Entry(dialog, width=40, font=('Arial', 10))
        fields['name'].insert(0, equipment_data[0])
        fields['name'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Description
        tk.Label(dialog, text="Description", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='nw', padx=10, pady=5)
        fields['description'] = tk.Text(dialog, width=40, height=5, font=('Arial', 9))
        if equipment_data[1]:
            fields['description'].insert('1.0', equipment_data[1])
        fields['description'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Location
        tk.Label(dialog, text="Location", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='w', padx=10, pady=5)
        fields['location'] = tk.Entry(dialog, width=40, font=('Arial', 10))
        if equipment_data[2]:
            fields['location'].insert(0, equipment_data[2])
        fields['location'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Status
        tk.Label(dialog, text="Status", font=('Arial', 10, 'bold')).grid(row=row, column=0, sticky='w', padx=10, pady=5)
        fields['status'] = ttk.Combobox(dialog, values=['Available', 'In Use', 'Maintenance', 'Broken'], width=37)
        fields['status'].set(equipment_data[3] if equipment_data[3] else 'Available')
        fields['status'].grid(row=row, column=1, padx=10, pady=5)
        row += 1
        
        # Buttons
        button_frame = tk.Frame(dialog)
        button_frame.grid(row=row, column=0, columnspan=2, pady=20)
        
        def update_equipment():
            name = fields['name'].get().strip()
            if not name:
                messagebox.showerror("Error", "Equipment name is required!")
                return
            
            description = fields['description'].get('1.0', tk.END).strip()
            location = fields['location'].get().strip()
            status = fields['status'].get()
            
            try:
                self.cursor.execute("""
                    UPDATE equipment 
                    SET equipment_name=?, description=?, location=?, status=?
                    WHERE id=?
                """, (name, description, location, status, equipment_id))
                
                self.conn.commit()
                messagebox.showinfo("Success", "Equipment updated successfully!")
                dialog.destroy()
                self.load_equipment_table()
                self.load_equipment_list()
            except sqlite3.IntegrityError:
                messagebox.showerror("Error", "Equipment name already exists!")
        
        tk.Button(button_frame, text="💾 Update", command=update_equipment,
                 bg=self.colors['success'], fg='white', font=('Arial', 11, 'bold'),
                 padx=30, pady=8).pack(side='left', padx=10)
        
        tk.Button(button_frame, text="❌ Cancel", command=dialog.destroy,
                 bg=self.colors['danger'], fg='white', font=('Arial', 11, 'bold'),
                 padx=30, pady=8).pack(side='left', padx=10)
        
    def delete_equipment(self):
        """Delete selected equipment"""
        selection = self.equipment_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select equipment to delete!")
            return
        
        equipment_id = int(self.equipment_tree.item(selection[0])['text'])
        equipment_name = self.equipment_tree.item(selection[0])['values'][0]
        
        # Check if equipment has tasks
        self.cursor.execute("SELECT COUNT(*) FROM tasks WHERE equipment = ?", (equipment_name,))
        task_count = self.cursor.fetchone()[0]
        
        if task_count > 0:
            if not messagebox.askyesno("Warning", 
                f"Equipment '{equipment_name}' has {task_count} task(s). Delete anyway?"):
                return
        
        if messagebox.askyesno("Confirm Delete", f"Delete equipment '{equipment_name}'?"):
            self.cursor.execute("DELETE FROM equipment WHERE id=?", (equipment_id,))
            self.conn.commit()
            messagebox.showinfo("Success", "Equipment deleted successfully!")
            self.load_equipment_table()
            self.load_equipment_list()
            
    def export_tasks(self):
        """Export tasks to CSV"""
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
            initialfile=f"tasks_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        )
        
        if not filename:
            return
        
        self.cursor.execute("""
            SELECT id, task_name, description, project, equipment, status, priority, 
                   deadline, created_date, completed_date, notes
            FROM tasks
            ORDER BY id
        """)
        
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['ID', 'Task Name', 'Description', 'Project', 'Equipment', 
                           'Status', 'Priority', 'Deadline', 'Created Date', 'Completed Date', 'Notes'])
            writer.writerows(self.cursor.fetchall())
        
        messagebox.showinfo("Success", f"Tasks exported to {filename}")
        
    def import_tasks(self):
        """Import tasks from CSV"""
        filename = filedialog.askopenfilename(
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        
        if not filename:
            return
        
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                reader = csv.reader(f)
                next(reader)  # Skip header
                
                count = 0
                for row in reader:
                    if len(row) >= 8:  # Minimum required columns
                        self.cursor.execute("""
                            INSERT INTO tasks (task_name, description, project, equipment, 
                                             status, priority, deadline, notes)
                            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                        """, (row[1], row[2], row[3], row[4], row[5], row[6], row[7], 
                             row[10] if len(row) > 10 else None))
                        count += 1
                
                self.conn.commit()
                messagebox.showinfo("Success", f"Imported {count} tasks from {filename}")
                self.refresh_all_views()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to import tasks: {str(e)}")
            
    def backup_database(self):
        """Backup database"""
        filename = filedialog.asksaveasfilename(
            defaultextension=".db",
            filetypes=[("Database files", "*.db"), ("All files", "*.*")],
            initialfile=f"research_planner_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.db"
        )
        
        if not filename:
            return
        
        try:
            import shutil
            shutil.copy2('research_planner.db', filename)
            messagebox.showinfo("Success", f"Database backed up to {filename}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to backup database: {str(e)}")
            
    def refresh_all_views(self):
        """Refresh all views"""
        self.load_dashboard()
        self.load_all_tasks()
        self.load_equipment_list()
        self.load_project_list()
        self.load_projects_table()
        self.load_equipment_table()
        
    def show_about(self):
        """Show about dialog"""
        about_text = """Research Task Planner
Version 1.0

A comprehensive task management system for laboratory research.

Features:
• Task management with status tracking
• Equipment-based task organization
• Project-based task organization
• Calendar view
• Dashboard with statistics
• Export/Import functionality
• Database backup

Developed for efficient research workflow management."""
        
        messagebox.showinfo("About Research Task Planner", about_text)
        
    def __del__(self):
        """Cleanup on exit"""
        if hasattr(self, 'conn'):
            self.conn.close()

def main():
    root = tk.Tk()
    app = ResearchPlanner(root)
    root.mainloop()

if __name__ == "__main__":
    main()
