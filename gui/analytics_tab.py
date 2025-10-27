import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
import pandas as pd
from utils.constants import COLORS, FOOD_DB

class AnalyticsTab:
    def __init__(self, parent, controller):
        self.controller = controller
        self.frame = ttk.Frame(parent, style='Custom.TFrame')
        self.setup_analytics_tab()
        
    def setup_analytics_tab(self):
        main_frame = ttk.Frame(self.frame, style='Custom.TFrame')
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Analytics cards in grid
        analytics_grid = ttk.Frame(main_frame, style='Custom.TFrame')
        analytics_grid.pack(fill='both', expand=True)
        
        # Top row - Summary cards
        summary_frame = ttk.Frame(analytics_grid, style='Custom.TFrame')
        summary_frame.pack(fill='x', pady=(0, 10))
        
        # Create summary cards
        self.total_workouts_card = self.create_summary_card(summary_frame, "Total Workouts", "0", COLORS['primary'], 0)
        self.total_calories_burned_card = self.create_summary_card(summary_frame, "Calories Burned", "0", COLORS['secondary'], 1)
        self.total_meals_card = self.create_summary_card(summary_frame, "Total Meals", "0", COLORS['accent'], 2)
        self.total_calories_consumed_card = self.create_summary_card(summary_frame, "Calories Consumed", "0", COLORS['success'], 3)
        
        # Bottom row - Analytics charts
        charts_frame = ttk.Frame(analytics_grid, style='Custom.TFrame')
        charts_frame.pack(fill='both', expand=True)
        
        # Left - Exercise distribution
        left_card = ttk.LabelFrame(charts_frame, text="🏃 Exercise Distribution", padding=10, style='Card.TFrame')
        left_card.pack(side='left', fill='both', expand=True, padx=(0, 5))
        
        self.exercise_fig, self.exercise_ax = plt.subplots(figsize=(6, 4))
        self.exercise_fig.patch.set_facecolor(COLORS['card_bg'])
        self.exercise_canvas = FigureCanvasTkAgg(self.exercise_fig, left_card)
        self.exercise_canvas.get_tk_widget().pack(fill='both', expand=True)
        
        # Right - Food category distribution
        right_card = ttk.LabelFrame(charts_frame, text="🍎 Food Category Distribution", padding=10, style='Card.TFrame')
        right_card.pack(side='right', fill='both', expand=True, padx=(5, 0))
        
        self.food_fig, self.food_ax = plt.subplots(figsize=(6, 4))
        self.food_fig.patch.set_facecolor(COLORS['card_bg'])
        self.food_canvas = FigureCanvasTkAgg(self.food_fig, right_card)
        self.food_canvas.get_tk_widget().pack(fill='both', expand=True)
        
        # Update analytics
        self.update_analytics()
    
    def create_summary_card(self, parent, title, value, color, column):
        card = ttk.Frame(parent, style='Card.TFrame')
        card.pack(side='left', fill='both', expand=True, padx=5)
        
        ttk.Label(card, text=title, font=('Arial', 10, 'bold'), 
                 foreground='white', background=color, padding=10).pack(fill='x')
        
        value_label = ttk.Label(card, text=value, font=('Arial', 16, 'bold'), 
                               foreground=color, background=COLORS['card_bg'], padding=5)
        value_label.pack(fill='both', expand=True)
        
        return value_label
    
    def update_analytics(self):
        # Update summary cards
        total_workouts = len(self.controller.workout_data)
        total_calories_burned = sum([w['calories'] for w in self.controller.workout_data])
        total_meals = len(self.controller.meal_data)
        total_calories_consumed = sum([m['calories'] for m in self.controller.meal_data])
        
        self.total_workouts_card.config(text=str(total_workouts))
        self.total_calories_burned_card.config(text=f"{total_calories_burned:.0f}")
        self.total_meals_card.config(text=str(total_meals))
        self.total_calories_consumed_card.config(text=f"{total_calories_consumed:.0f}")
        
        # Update exercise distribution chart
        self.exercise_ax.clear()
        if self.controller.workout_data:
            workout_df = pd.DataFrame(self.controller.workout_data)
            exercise_counts = workout_df['exercise'].value_counts()
            
            colors = plt.cm.Set3(np.linspace(0, 1, len(exercise_counts)))
            self.exercise_ax.pie(exercise_counts.values, labels=exercise_counts.index, 
                               autopct='%1.1f%%', colors=colors, startangle=90)
            self.exercise_ax.set_title('Exercise Distribution', fontweight='bold')
        
        self.exercise_canvas.draw()
        
        # Update food category distribution chart
        self.food_ax.clear()
        if self.controller.meal_data:
            meal_df = pd.DataFrame(self.controller.meal_data)
            # Get categories for each food
            meal_df['category'] = meal_df['food'].map(lambda x: FOOD_DB.get(x, {}).get('category', 'Unknown'))
            category_counts = meal_df['category'].value_counts()
            
            colors = plt.cm.Pastel1(np.linspace(0, 1, len(category_counts)))
            self.food_ax.pie(category_counts.values, labels=category_counts.index, 
                           autopct='%1.1f%%', colors=colors, startangle=90)
            self.food_ax.set_title('Food Category Distribution', fontweight='bold')
        
        self.food_canvas.draw()