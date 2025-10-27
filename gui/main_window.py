import tkinter as tk
from tkinter import ttk
from datetime import date
from utils.constants import COLORS
from utils.helpers import load_data, update_id_counters, get_latest_weight, save_data
from gui.workout_tab import WorkoutTab
from gui.diet_tab import DietTab
from gui.progress_tab import ProgressTab
from gui.logs_tab import LogsTab
from gui.analytics_tab import AnalyticsTab

class ModernFitnessDietTracker:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("🏋️ Fitness & Diet Tracker Pro")
        self.root.geometry("1400x900")
        self.root.configure(bg=COLORS['background'])
        
        # Set application icon (you can replace with actual icon file)
        try:
            self.root.iconbitmap('fitness_icon.ico')  # Optional: add an icon file
        except:
            pass
        
        # Initialize data storage
        self.workout_data = []
        self.meal_data = []
        self.weight_data = []

        # Unique ID counters
        self.workout_id_counter = 0
        self.meal_id_counter = 0
        self.weight_id_counter = 0

        # Load existing data
        self.load_data()
        self._update_id_counters()
        
        self.setup_gui()
        self._set_suggested_inputs()
        
    def setup_gui(self):
        # Configure style for modern look
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Configure custom styles
        self.style.configure('Custom.TFrame', background=COLORS['background'])
        self.style.configure('Card.TFrame', background=COLORS['card_bg'], relief='raised', borderwidth=1)
        self.style.configure('Title.TLabel', background=COLORS['background'], foreground=COLORS['primary'], font=('Arial', 16, 'bold'))
        self.style.configure('Header.TLabel', background=COLORS['card_bg'], foreground=COLORS['dark'], font=('Arial', 12, 'bold'))
        
        # Create notebook for tabs with modern style
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=15, pady=15)
        
        # Initialize tabs
        self.workout_tab = WorkoutTab(self.notebook, self)
        self.diet_tab = DietTab(self.notebook, self)
        self.progress_tab = ProgressTab(self.notebook, self)
        self.logs_tab = LogsTab(self.notebook, self)
        self.analytics_tab = AnalyticsTab(self.notebook, self)
        
        self.notebook.add(self.workout_tab.frame, text='💪 Workout Log')
        self.notebook.add(self.diet_tab.frame, text='🍎 Diet Log')
        self.notebook.add(self.progress_tab.frame, text='📊 Progress Charts')
        self.notebook.add(self.logs_tab.frame, text='📝 Daily Logs')
        self.notebook.add(self.analytics_tab.frame, text='📈 Analytics')
        
    def load_data(self):
        data = load_data()
        self.workout_data = data.get('workout_data', [])
        self.meal_data = data.get('meal_data', [])
        self.weight_data = data.get('weight_data', [])
        
    def _update_id_counters(self):
        self.workout_id_counter, self.meal_id_counter, self.weight_id_counter = update_id_counters(
            self.workout_data, self.meal_data, self.weight_data
        )
    
    def _set_suggested_inputs(self):
        latest_weight = get_latest_weight(self.weight_data)
        if latest_weight and hasattr(self, 'workout_tab'):
            self.workout_tab.weight_var.set(latest_weight)
    
    def save_data(self):
        save_data(self.workout_data, self.meal_data, self.weight_data)