import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.dates as mdates
import numpy as np
import pandas as pd
from datetime import date
from utils.constants import COLORS
from utils.helpers import validate_date

class ProgressTab:
    def __init__(self, parent, controller):
        self.controller = controller
        self.frame = ttk.Frame(parent, style='Custom.TFrame')
        self.cursor1 = None
        self.cursor2 = None
        self.setup_progress_tab()
        
    def setup_progress_tab(self):
        main_frame = ttk.Frame(self.frame, style='Custom.TFrame')
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Weight tracking card
        weight_card = ttk.LabelFrame(main_frame, text="⚖️ Weight Tracking", padding=15, style='Card.TFrame')
        weight_card.pack(fill='x', pady=(0, 10))
        
        ttk.Label(weight_card, text="Current Weight (kg):", style='Header.TLabel').grid(row=0, column=0, padx=5)
        self.current_weight_var = tk.StringVar()
        ttk.Entry(weight_card, textvariable=self.current_weight_var, width=10).grid(row=0, column=1, padx=5)
        
        ttk.Label(weight_card, text="Date:", style='Header.TLabel').grid(row=0, column=2, padx=5)
        self.weight_date_var = tk.StringVar(value=date.today().strftime('%Y-%m-%d'))
        ttk.Entry(weight_card, textvariable=self.weight_date_var, width=12).grid(row=0, column=3, padx=5)
        
        ttk.Button(weight_card, text="➕ Add Weight Entry", 
                  command=self.add_weight_entry, style='Success.TButton').grid(row=0, column=4, padx=5)
        
        # Chart frame
        chart_card = ttk.LabelFrame(main_frame, text="📈 Progress Charts", padding=15, style='Card.TFrame')
        chart_card.pack(fill='both', expand=True)
        
        # Create matplotlib figure with custom style
        plt.style.use('seaborn-v0_8')
        self.fig, (self.ax1, self.ax2) = plt.subplots(1, 2, figsize=(14, 6))
        self.fig.patch.set_facecolor(COLORS['card_bg'])
        
        # Embed matplotlib figure in tkinter
        self.canvas = FigureCanvasTkAgg(self.fig, chart_card)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        
        # Update charts initially
        self.update_charts()
    
    def add_weight_entry(self):
        try:
            weight = float(self.current_weight_var.get())
            date_str = self.weight_date_var.get()

            if not validate_date(date_str):
                return

            self.controller.weight_id_counter += 1
            weight_entry = {
                'id': self.controller.weight_id_counter,
                'date': date_str,
                'weight': weight
            }
            self.controller.weight_data.append(weight_entry)
            self.controller.weight_data.sort(key=lambda x: x['date'], reverse=True)
            self.controller.save_data()
            self.update_charts()
            self.controller.analytics_tab.update_analytics()
            messagebox.showinfo("Success", "Weight entry added successfully! ⚖️")
            
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid weight")
    
    def update_charts(self):
        # Clear previous plots
        self.ax1.clear()
        self.ax2.clear()
        
        # Clear previous mplcursors instances
        if self.cursor1:
            self.cursor1.remove()
            self.cursor1 = None
        if self.cursor2:
            self.cursor2.remove()
            self.cursor2 = None

        # Plot 1: Calorie Intake vs. Burned
        self.ax1.set_title('Daily Calorie Intake vs. Burned', fontsize=14, fontweight='bold', color=COLORS['primary'])
        self.ax1.set_xlabel('Date', fontsize=12)
        self.ax1.set_ylabel('Calories', fontsize=12)
        self.ax1.grid(True, alpha=0.3)
        self.ax1.set_facecolor(COLORS['card_bg'])

        # Set date formatter and locator
        date_format = mdates.DateFormatter('%Y-%m-%d')
        self.ax1.xaxis.set_major_formatter(date_format)
        self.ax1.xaxis.set_major_locator(mdates.WeekdayLocator(interval=1))
        
        calorie_burned_line = None
        daily_calories_burned_series = None
        
        if self.controller.workout_data:
            workout_df = pd.DataFrame(self.controller.workout_data)
            workout_df['date'] = pd.to_datetime(workout_df['date']).dt.tz_localize(None)
            daily_calories_burned_series = workout_df.groupby('date')['calories'].sum()
            calorie_burned_line, = self.ax1.plot(daily_calories_burned_series.index, daily_calories_burned_series.values, 
                          marker='o', linewidth=2, label='Calories Burned', color=COLORS['secondary'])

        calorie_consumed_line = None
        daily_calories_consumed_series = None
        
        if self.controller.meal_data:
            meal_df = pd.DataFrame(self.controller.meal_data)
            meal_df['date'] = pd.to_datetime(meal_df['date']).dt.tz_localize(None)
            daily_calories_consumed_series = meal_df.groupby('date')['calories'].sum()
            calorie_consumed_line, = self.ax1.plot(daily_calories_consumed_series.index, daily_calories_consumed_series.values, 
                          marker='s', linewidth=2, label='Calories Consumed', color=COLORS['accent'])
        
        if self.controller.workout_data or self.controller.meal_data:
            self.ax1.legend()
        
        self.ax1.tick_params(axis='x', rotation=45)
        
        # Plot 2: Weight progress
        self.ax2.set_title('Weight Progress', fontsize=14, fontweight='bold', color=COLORS['primary'])
        self.ax2.set_xlabel('Date', fontsize=12)
        self.ax2.set_ylabel('Weight (kg)', fontsize=12)
        self.ax2.grid(True, alpha=0.3)
        self.ax2.set_facecolor(COLORS['card_bg'])
        
        if self.controller.weight_data:
            weight_df = pd.DataFrame(self.controller.weight_data)
            weight_df['date'] = pd.to_datetime(weight_df['date']).dt.tz_localize(None)
            weight_df = weight_df.sort_values('date')
            
            weight_line, = self.ax2.plot(weight_df['date'], weight_df['weight'], marker='D', 
                                       linewidth=2, color=COLORS['success'], markersize=6)
            
            # Add trend line
            if len(weight_df) > 1:
                z = np.polyfit(mdates.date2num(weight_df['date']), weight_df['weight'], 1)
                p = np.poly1d(z)
                self.ax2.plot(weight_df['date'], p(mdates.date2num(weight_df['date'])), 
                            "r--", alpha=0.7, label='Trend')
                self.ax2.legend()
        
        self.ax2.xaxis.set_major_formatter(date_format)
        self.ax2.xaxis.set_major_locator(mdates.WeekdayLocator(interval=1))
        self.ax2.tick_params(axis='x', rotation=45)

        self.fig.tight_layout()
        self.canvas.draw()