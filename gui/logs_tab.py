import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import numpy as np
from datetime import date, timedelta
from utils.constants import COLORS

class LogsTab:
    def __init__(self, parent, controller):
        self.controller = controller
        self.frame = ttk.Frame(parent, style='Custom.TFrame')
        self.setup_logs_tab()
        
    def setup_logs_tab(self):
        main_frame = ttk.Frame(self.frame, style='Custom.TFrame')
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Daily summary card
        summary_card = ttk.LabelFrame(main_frame, text="📊 Daily Summary", padding=15, style='Card.TFrame')
        summary_card.pack(fill='both', expand=True)
        
        self.summary_text = scrolledtext.ScrolledText(summary_card, height=15, width=80, font=('Arial', 10))
        self.summary_text.pack(fill='both', expand=True, pady=10)
        
        # Buttons card
        button_card = ttk.Frame(summary_card, style='Custom.TFrame')
        button_card.pack(fill='x', pady=10)
        
        ttk.Button(button_card, text="📅 Generate Today's Summary", 
                  command=self.generate_daily_summary, style='Accent.TButton').pack(side='left', padx=5)
        ttk.Button(button_card, text="💾 Save Log to File", 
                  command=self.save_log_to_file, style='Success.TButton').pack(side='left', padx=5)
        ttk.Button(button_card, text="🔄 Load Data", 
                  command=self.load_data).pack(side='left', padx=5)
        ttk.Button(button_card, text="🗑️ Clear All Data", 
                  command=self.clear_data, style='Danger.TButton').pack(side='left', padx=5)
    
    def generate_daily_summary(self):
        today = date.today().strftime('%Y-%m-%d')
        
        # Filter today's data
        today_workouts = [w for w in self.controller.workout_data if w['date'] == today]
        today_meals = [m for m in self.controller.meal_data if m['date'] == today]
        today_weight = next((w for w in self.controller.weight_data if w['date'] == today), None)
        
        # Calculate totals
        total_calories_burned = np.sum([w['calories'] for w in today_workouts])
        total_calories_consumed = np.sum([m['calories'] for m in today_meals])
        calorie_balance = total_calories_consumed - total_calories_burned
        
        # Generate summary text
        summary = f"📊 DAILY SUMMARY - {today}\n"
        summary += "=" * 50 + "\n\n"
        
        summary += f"⚖️ Current Weight: {today_weight['weight'] if today_weight else 'N/A'} kg\n\n"
        
        summary += "💪 WORKOUTS:\n"
        if today_workouts:
            for workout in today_workouts:
                summary += f"  • {workout['exercise']}: {workout['duration']} min, {workout['calories']} cal\n"
            summary += f"  Total Calories Burned: {total_calories_burned:.2f}\n"
        else:
            summary += "  No workouts logged today\n"
        summary += "\n"
        
        summary += "🍎 MEALS:\n"
        if today_meals:
            for meal in today_meals:
                summary += f"  • {meal['food']}: {meal['quantity']}g, {meal['calories']} cal\n"
            summary += f"  Total Calories Consumed: {total_calories_consumed:.2f}\n"
        else:
            summary += "  No meals logged today\n"
        summary += "\n"
        
        summary += f"⚡ CALORIE BALANCE: {calorie_balance:.2f} calories\n"
        
        if calorie_balance > 0:
            summary += "📈 You are in a calorie surplus (weight gain)\n"
        else:
            summary += "📉 You are in a calorie deficit (weight loss)\n"
        
        # Add weekly averages
        week_ago = (date.today() - timedelta(days=7)).strftime('%Y-%m-%d')
        weekly_workouts = [w for w in self.controller.workout_data if w['date'] >= week_ago]
        weekly_meals = [m for m in self.controller.meal_data if m['date'] >= week_ago]
        
        if weekly_workouts:
            avg_daily_calories_burned = np.mean([w['calories'] for w in weekly_workouts])
            summary += f"\n📅 Weekly Average Calories Burned: {avg_daily_calories_burned:.2f}\n"
        
        if weekly_meals:
            avg_daily_calories_consumed = np.mean([m['calories'] for m in weekly_meals])
            summary += f"📅 Weekly Average Calories Consumed: {avg_daily_calories_consumed:.2f}\n"
        
        # Display summary
        self.summary_text.delete('1.0', tk.END)
        self.summary_text.insert('1.0', summary)
    
    def save_log_to_file(self):
        filename = f"fitness_log_{date.today().strftime('%Y%m%d')}.txt"
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                log_content = self.summary_text.get('1.0', tk.END)
                f.write(log_content)
            messagebox.showinfo("Success", f"Log saved to {filename} 💾")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save log: {str(e)}")
    
    def load_data(self):
        self.controller.load_data()
        self.controller._update_id_counters()
        self.controller.workout_tab.refresh_workout_history()
        self.controller.diet_tab.refresh_meal_history()
        self.controller.progress_tab.update_charts()
        self.controller.analytics_tab.update_analytics()
        messagebox.showinfo("Success", "Data loaded successfully! 🔄")
    
    def clear_data(self):
        if messagebox.askyesno("Confirm", "Are you sure you want to clear all data? This cannot be undone."):
            self.controller.workout_data = []
            self.controller.meal_data = []
            self.controller.weight_data = []
            
            self.controller.workout_tab.refresh_workout_history()
            self.controller.diet_tab.refresh_meal_history()
            self.controller.progress_tab.update_charts()
            self.controller.analytics_tab.update_analytics()
            self.controller._set_suggested_inputs()
            self.controller.save_data()
            
            messagebox.showinfo("Success", "All data cleared! 🗑️")