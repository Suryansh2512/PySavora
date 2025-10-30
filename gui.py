import tkinter as tk
from tkinter import ttk, messagebox
from ttkthemes import ThemedTk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import threading

class ExpenseTrackerGUI:
    def __init__(self, root, database):
        """Initialize the main GUI window"""
        self.root = root
        self.db = database
        self.root.title("SAVORA - Smart Financial Tracking")
        
        # Make window full screen
        self.root.state('zoomed')  # For Windows
        self.root.update()
        
        # Get screen dimensions
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        self.root.geometry(f"{screen_width}x{screen_height}+0+0")
        
        # Apply modern theme
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Configure colors and fonts
        title_font = ('Helvetica', 24, 'bold')
        header_font = ('Helvetica', 14, 'bold')
        normal_font = ('Helvetica', 11)
        
        self.style.configure('Title.TLabel', font=title_font)
        self.style.configure('TLabel', font=normal_font)
        self.style.configure('TButton', font=normal_font)
        self.style.configure('Heading.TLabel', font=header_font)
        self.style.configure('Treeview', font=normal_font)
        self.style.configure('Treeview.Heading', font=header_font)
        
        # Configure progress bar
        self.style.configure("red.Horizontal.TProgressbar", background='#28a745')
        
        # Define comprehensive expense categories
        self.categories = [
            "Housing & Utilities",
            "Groceries & Household",
            "Transportation",
            "Health & Medical",
            "Entertainment & Leisure",
            "Shopping & Personal",
            "Dining Out & Restaurants",
            "Education & Learning",
            "Investments & Savings",
            "Insurance",
            "Travel & Vacation",
            "Bills & Subscriptions",
            "Family & Children",
            "Gifts & Donations",
            "Business Expenses",
            "Others"
        ]
        
        # Add title at the top
        title_frame = ttk.Frame(root)
        title_frame.pack(fill=tk.X, padx=20, pady=(20,10))
        title_label = ttk.Label(title_frame, text="SAVORA", style='Title.TLabel')
        title_label.pack()
        
        # Create notebook for multiple tabs
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(pady=10, expand=True)
        
        # Create tabs
        self.add_expense_frame = ttk.Frame(self.notebook)
        self.view_summary_frame = ttk.Frame(self.notebook)
        
        self.notebook.add(self.add_expense_frame, text="Add Expense")
        self.notebook.add(self.view_summary_frame, text="View Summary")
        
        self.setup_add_expense_tab()
        self.setup_view_summary_tab()
    
    def setup_add_expense_tab(self):
        """Setup the Add Expense tab with entry fields and buttons"""
        # Create main container with padding
        main_container = ttk.Frame(self.add_expense_frame)
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Split into left and right panels
        left_panel = ttk.Frame(main_container)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        right_panel = ttk.Frame(main_container)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))
        
        # Form title
        ttk.Label(left_panel, text="Add New Expense", style='Heading.TLabel').pack(pady=(0, 20))
        
        # Create form frame
        form_frame = ttk.Frame(left_panel)
        form_frame.pack(fill=tk.X, pady=10)
        
        # Category dropdown with label frame
        category_frame = ttk.LabelFrame(form_frame, text="Category", padding=10)
        category_frame.pack(fill=tk.X, pady=5)
        
        self.category_var = tk.StringVar()
        category_dropdown = ttk.Combobox(category_frame, 
                                       textvariable=self.category_var,
                                       values=self.categories,
                                       width=40)
        category_dropdown.pack(fill=tk.X)
        category_dropdown.set(self.categories[0])
        
        # Amount entry with label frame
        amount_frame = ttk.LabelFrame(form_frame, text="Amount", padding=10)
        amount_frame.pack(fill=tk.X, pady=5)
        
        self.amount_var = tk.StringVar()
        amount_entry = ttk.Entry(amount_frame, textvariable=self.amount_var, width=40)
        amount_entry.pack(fill=tk.X)
        
        # Description entry with label frame
        desc_frame = ttk.LabelFrame(form_frame, text="Description", padding=10)
        desc_frame.pack(fill=tk.X, pady=5)
        
        self.description_var = tk.StringVar()
        desc_entry = ttk.Entry(desc_frame, textvariable=self.description_var, width=40)
        desc_entry.pack(fill=tk.X)
        
        # Add button with some styling
        button_frame = ttk.Frame(form_frame)
        button_frame.pack(fill=tk.X, pady=20)
        
        add_button = ttk.Button(button_frame, text="Add Expense", 
                              command=self.add_expense,
                              style='Accent.TButton')
        add_button.pack()
        
        # Expenses list in right panel
        list_frame = ttk.LabelFrame(right_panel, text="Recent Expenses", padding=10)
        list_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create treeview with scrollbar
        tree_frame = ttk.Frame(list_frame)
        tree_frame.pack(fill=tk.BOTH, expand=True)
        
        self.expense_tree = ttk.Treeview(tree_frame, 
                                       columns=("ID", "Category", "Amount", "Description", "Date"),
                                       show="headings",
                                       height=20)
        
        # Add scrollbars
        yscroll = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.expense_tree.yview)
        xscroll = ttk.Scrollbar(tree_frame, orient=tk.HORIZONTAL, command=self.expense_tree.xview)
        self.expense_tree.configure(yscrollcommand=yscroll.set, xscrollcommand=xscroll.set)
        
        # Configure column headings
        self.expense_tree.heading("ID", text="ID")
        self.expense_tree.heading("Category", text="Category")
        self.expense_tree.heading("Amount", text="Amount")
        self.expense_tree.heading("Description", text="Description")
        self.expense_tree.heading("Date", text="Date")
        
        # Configure column widths
        self.expense_tree.column("ID", width=50)
        self.expense_tree.column("Category", width=150)
        self.expense_tree.column("Amount", width=100)
        self.expense_tree.column("Description", width=200)
        self.expense_tree.column("Date", width=150)
        
        # Pack the treeview and scrollbars
        self.expense_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        yscroll.pack(side=tk.RIGHT, fill=tk.Y)
        xscroll.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Delete button
        delete_frame = ttk.Frame(right_panel)
        delete_frame.pack(fill=tk.X, pady=10)
        
        ttk.Button(delete_frame, text="Delete Selected", 
                  command=self.delete_expense).pack()
        
        self.refresh_expense_list()
        
        # Expenses list
        self.expense_tree = ttk.Treeview(self.add_expense_frame, 
                                       columns=("ID", "Category", "Amount", "Description", "Date"),
                                       show="headings")
        
        # Define column headings
        self.expense_tree.heading("ID", text="ID")
        self.expense_tree.heading("Category", text="Category")
        self.expense_tree.heading("Amount", text="Amount")
        self.expense_tree.heading("Description", text="Description")
        self.expense_tree.heading("Date", text="Date")
        
        # Set column widths
        self.expense_tree.column("ID", width=50)
        self.expense_tree.column("Category", width=150)
        self.expense_tree.column("Amount", width=100)
        self.expense_tree.column("Description", width=200)
        self.expense_tree.column("Date", width=150)
        
        # Pack the treeview and scrollbars
        self.expense_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        yscroll.pack(side=tk.RIGHT, fill=tk.Y)
        xscroll.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Delete button in its own frame
        button_frame = ttk.Frame(right_panel)
        button_frame.pack(fill=tk.X, pady=10)
        
        delete_button = ttk.Button(button_frame, text="Delete Selected", 
                                 command=self.delete_expense)
        delete_button.pack()
        
        self.refresh_expense_list()
    
    def setup_view_summary_tab(self):
        """Setup the View Summary tab with expense totals and graphs"""
        # Create main container with padding
        main_container = ttk.Frame(self.view_summary_frame, padding="20")
        main_container.pack(fill=tk.BOTH, expand=True)
        
        # Add title
        title_frame = ttk.Frame(main_container)
        title_frame.pack(fill=tk.X, pady=(0, 20))
        ttk.Label(title_frame, text="Financial Overview", 
                 style='Title.TLabel').pack()
        
        # Create main frames
        self.summary_left_frame = ttk.Frame(main_container)
        self.summary_left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        self.summary_right_frame = ttk.Frame(main_container)
        self.summary_right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))
        
        # Summary tree in left frame
        tree_frame = ttk.LabelFrame(self.summary_left_frame, text="Expense Summary", padding=10)
        tree_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create treeview with scrollbar
        tree_container = ttk.Frame(tree_frame)
        tree_container.pack(fill=tk.BOTH, expand=True)
        
        self.summary_tree = ttk.Treeview(tree_container, 
                                       columns=("Category", "Total"),
                                       show="headings",
                                       height=15)
        
        # Add scrollbars
        yscroll = ttk.Scrollbar(tree_container, orient=tk.VERTICAL, command=self.summary_tree.yview)
        self.summary_tree.configure(yscrollcommand=yscroll.set)
        
        # Configure columns
        self.summary_tree.heading("Category", text="Category")
        self.summary_tree.heading("Total", text="Total Amount")
        self.summary_tree.column("Category", width=200)
        self.summary_tree.column("Total", width=200)
        
        # Pack the treeview and scrollbar
        self.summary_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        yscroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Total expenses label
        self.total_label = ttk.Label(tree_frame, 
                                   text="Total Expenses: $0",
                                   style='Heading.TLabel')
        self.total_label.pack(pady=10)
        
        # Refresh button with loading indicator
        self.refresh_frame = ttk.Frame(tree_frame)
        self.refresh_frame.pack(fill=tk.X, pady=10)
        
        self.progress = ttk.Progressbar(self.refresh_frame, 
                                      style="red.Horizontal.TProgressbar",
                                      mode='indeterminate')
        
        ttk.Button(self.refresh_frame, text="Refresh Summary", 
                  command=self.refresh_summary_with_loading).pack(pady=5)
        
        # Right frame for graphs
        graph_frame = ttk.LabelFrame(self.summary_right_frame, text="Expense Visualization", padding=10)
        graph_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create figure for graphs
        self.fig = Figure(figsize=(8, 8))
        self.canvas = FigureCanvasTkAgg(self.fig, master=graph_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        self.refresh_summary()
        
        self.summary_tree = ttk.Treeview(self.summary_left_frame, 
                                       columns=("Category", "Total"),
                                       show="headings",
                                       height=8)
        
        self.summary_tree.heading("Category", text="Category")
        self.summary_tree.heading("Total", text="Total Amount")
        
        self.summary_tree.column("Category", width=150)
        self.summary_tree.column("Total", width=150)
        
        self.summary_tree.pack(pady=10, fill=tk.X)
        
        # Total expenses label
        self.total_label = ttk.Label(self.summary_left_frame, 
                                   text="Total Expenses: $0",
                                   style='Heading.TLabel')
        self.total_label.pack(pady=10)
        
        # Graphs in right frame
        ttk.Label(self.summary_right_frame, text="Expense Visualization", 
                 style='Heading.TLabel').pack(pady=(0, 10))
        
        # Create figure for graphs
        self.fig = Figure(figsize=(6, 6))
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.summary_right_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Refresh button with loading indicator
        self.refresh_frame = ttk.Frame(self.summary_left_frame)
        self.refresh_frame.pack(fill=tk.X, pady=10)
        
        self.progress = ttk.Progressbar(self.refresh_frame, 
                                      style="red.Horizontal.TProgressbar",
                                      mode='indeterminate')
        
        ttk.Button(self.refresh_frame, text="Refresh Summary", 
                  command=self.refresh_summary_with_loading).pack(pady=5)
        
        self.refresh_summary()
    
    def add_expense(self):
        """Add a new expense to the database"""
        try:
            amount = float(self.amount_var.get())
            if amount <= 0:
                raise ValueError("Amount must be positive")
                
            category = self.category_var.get()
            description = self.description_var.get()
            
            self.db.add_expense(category, amount, description)
            
            # Clear entry fields
            self.amount_var.set("")
            self.description_var.set("")
            
            self.refresh_expense_list()
            self.refresh_summary()
            messagebox.showinfo("Success", "Expense added successfully!")
            
        except ValueError as e:
            messagebox.showerror("Error", str(e))
    
    def delete_expense(self):
        """Delete the selected expense"""
        selected_item = self.expense_tree.selection()
        if not selected_item:
            messagebox.showwarning("Warning", "Please select an expense to delete")
            return
            
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this expense?"):
            expense_id = self.expense_tree.item(selected_item)['values'][0]
            self.db.delete_expense(expense_id)
            self.refresh_expense_list()
            self.refresh_summary()
            messagebox.showinfo("Success", "Expense deleted successfully!")
    
    def refresh_expense_list(self):
        """Refresh the expense list in the Add Expense tab"""
        for item in self.expense_tree.get_children():
            self.expense_tree.delete(item)
            
        for expense in self.db.get_all_expenses():
            self.expense_tree.insert("", "end", values=expense)
    
    def refresh_summary_with_loading(self):
        """Refresh summary with loading indicator"""
        self.progress.pack(fill=tk.X, pady=5)
        self.progress.start()
        
        # Run the refresh in a separate thread
        thread = threading.Thread(target=self.refresh_summary)
        thread.start()
    
    def refresh_summary(self):
        """Refresh the summary view with updated totals and graphs"""
        # Clear existing data
        for item in self.summary_tree.get_children():
            self.summary_tree.delete(item)
        
        # Get expense data
        expenses = self.db.get_expenses_by_category()
        categories = []
        amounts = []
        total = 0
        
        for category, amount in expenses:
            self.summary_tree.insert("", "end", values=(category, f"${amount:.2f}"))
            categories.append(category)
            amounts.append(amount)
            total += amount
        
        # Update total label
        self.total_label.config(text=f"Total Expenses: ${total:.2f}")
        
        # Clear and update graphs
        self.fig.clear()
        
        # Create pie chart
        ax1 = self.fig.add_subplot(211)
        ax1.pie(amounts, labels=categories, autopct='%1.1f%%')
        ax1.set_title('Expense Distribution')
        
        # Create bar chart
        ax2 = self.fig.add_subplot(212)
        ax2.bar(categories, amounts)
        ax2.set_title('Expense Comparison')
        ax2.tick_params(axis='x', rotation=45)
        
        # Adjust layout and display
        self.fig.tight_layout()
        self.canvas.draw()
        
        # Stop loading indicator
        if hasattr(self, 'progress'):
            self.progress.stop()
            self.progress.pack_forget()