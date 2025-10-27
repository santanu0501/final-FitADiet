import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
from datetime import date
from utils.constants import COLORS, EXERCISE_DB
from utils.helpers import validate_date

class WorkoutTab:
    def __init__(self, parent, controller):
        self.controller = controller
        self.frame = ttk.Frame(parent, style='Custom.TFrame')
        self.setup_workout_tab()
        
    def setup_workout_tab(self):
        # Main container with padding
        main_frame = ttk.Frame(self.frame, style='Custom.TFrame')
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Left side - Input form
        left_frame = ttk.Frame(main_frame, style='Custom.TFrame')
        left_frame.pack(side='left', fill='both', padx=(0, 10))
        
        # Workout input card
        input_card = ttk.LabelFrame(left_frame, text="🏋️ Log Workout", padding=15, style='Card.TFrame')
        input_card.pack(fill='x', pady=(0, 10))
        
        # Exercise selection with category filtering
        ttk.Label(input_card, text="Exercise Type:", style='Header.TLabel').grid(row=0, column=0, sticky='w', pady=8)
        self.exercise_category_var = tk.StringVar(value='All')
        categories = ['All', 'Cardio', 'Strength', 'Flexibility']
        category_combo = ttk.Combobox(input_card, textvariable=self.exercise_category_var, values=categories, state='readonly', width=15)
        category_combo.grid(row=0, column=1, padx=5, pady=8)
        category_combo.bind('<<ComboboxSelected>>', self.filter_exercises)
        
        ttk.Label(input_card, text="Exercise:", style='Header.TLabel').grid(row=1, column=0, sticky='w', pady=8)
        self.exercise_var = tk.StringVar()
        self.exercise_combo = ttk.Combobox(input_card, textvariable=self.exercise_var, width=20)
        self.exercise_combo.grid(row=1, column=1, padx=5, pady=8)
        self.filter_exercises()
        
        # Duration
        ttk.Label(input_card, text="Duration (min):", style='Header.TLabel').grid(row=2, column=0, sticky='w', pady=8)
        self.duration_var = tk.StringVar()
        duration_entry = ttk.Entry(input_card, textvariable=self.duration_var, width=15)
        duration_entry.grid(row=2, column=1, padx=5, pady=8)
        
        # Weight
        ttk.Label(input_card, text="Your Weight (kg):", style='Header.TLabel').grid(row=3, column=0, sticky='w', pady=8)
        self.weight_var = tk.StringVar()
        weight_entry = ttk.Entry(input_card, textvariable=self.weight_var, width=15)
        weight_entry.grid(row=3, column=1, padx=5, pady=8)
        
        # Date
        ttk.Label(input_card, text="Date:", style='Header.TLabel').grid(row=4, column=0, sticky='w', pady=8)
        self.workout_date_var = tk.StringVar(value=date.today().strftime('%Y-%m-%d'))
        date_entry = ttk.Entry(input_card, textvariable=self.workout_date_var, width=15)
        date_entry.grid(row=4, column=1, padx=5, pady=8)
        
        # Buttons with modern style
        button_frame = ttk.Frame(input_card, style='Custom.TFrame')
        button_frame.grid(row=5, column=0, columnspan=2, pady=15)
        
        ttk.Button(button_frame, text="Calculate Calories", 
                  command=self.calculate_calories, style='Accent.TButton').pack(side='left', padx=5)
        ttk.Button(button_frame, text="Log Workout", 
                  command=self.log_workout, style='Success.TButton').pack(side='left', padx=5)
        
        # Results display
        self.calories_result = ttk.Label(input_card, text="Calories burned: 0", 
                                       font=('Arial', 12, 'bold'), foreground=COLORS['primary'])
        self.calories_result.grid(row=6, column=0, columnspan=2, pady=10)
        
        # Exercise info display
        self.exercise_info = ttk.Label(input_card, text="", foreground=COLORS['secondary'], font=('Arial', 9))
        self.exercise_info.grid(row=7, column=0, columnspan=2, pady=5)
        self.exercise_combo.bind('<<ComboboxSelected>>', self.show_exercise_info)
        
        # Right side - History
        right_frame = ttk.Frame(main_frame, style='Custom.TFrame')
        right_frame.pack(side='right', fill='both', expand=True)
        
        # Workout history card
        history_card = ttk.LabelFrame(right_frame, text="📋 Workout History", padding=15, style='Card.TFrame')
        history_card.pack(fill='both', expand=True)
        
        # Treeview with scrollbar
        tree_frame = ttk.Frame(history_card, style='Custom.TFrame')
        tree_frame.pack(fill='both', expand=True)
        
        columns = ('Date', 'Exercise', 'Duration', 'Weight', 'Calories')
        self.workout_tree = ttk.Treeview(tree_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.workout_tree.heading(col, text=col)
            self.workout_tree.column(col, width=120)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(tree_frame, orient='vertical', command=self.workout_tree.yview)
        self.workout_tree.configure(yscrollcommand=scrollbar.set)
        self.workout_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Edit/Delete buttons
        history_button_frame = ttk.Frame(history_card, style='Custom.TFrame')
        history_button_frame.pack(fill='x', pady=10)

        ttk.Button(history_button_frame, text="✏️ Edit Selected",
                  command=self.edit_workout_entry).pack(side='left', padx=5)
        ttk.Button(history_button_frame, text="🗑️ Delete Selected",
                  command=self.delete_workout_entry, style='Danger.TButton').pack(side='left', padx=5)
        ttk.Button(history_button_frame, text="🔄 Refresh",
                  command=self.refresh_workout_history).pack(side='right', padx=5)

        # Refresh workout history
        self.refresh_workout_history()
    
    def filter_exercises(self, event=None):
        category = self.exercise_category_var.get()
        if category == 'All':
            exercises = list(EXERCISE_DB.keys())
        else:
            exercises = [ex for ex, info in EXERCISE_DB.items() if info['category'] == category]
        
        self.exercise_combo['values'] = sorted(exercises)
    
    def show_exercise_info(self, event=None):
        exercise = self.exercise_var.get()
        if exercise in EXERCISE_DB:
            info = EXERCISE_DB[exercise]
            self.exercise_info.config(
                text=f"Category: {info['category']} | Intensity: {info['intensity']}"
            )
    
    def calculate_calories(self):
        try:
            exercise = self.exercise_var.get()
            duration = float(self.duration_var.get())
            weight = float(self.weight_var.get())
            
            if exercise not in EXERCISE_DB:
                messagebox.showerror("Error", "Please select a valid exercise")
                return
            
            # Calculate calories using numpy
            calories_per_min = EXERCISE_DB[exercise]['calories']
            calories_burned = np.round(calories_per_min * duration * weight, 2)
            
            self.calories_result.config(text=f"🔥 Calories burned: {calories_burned}")
            
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers for duration and weight")
    
    def log_workout(self):
        try:
            exercise = self.exercise_var.get()
            duration = float(self.duration_var.get())
            weight = float(self.weight_var.get())
            date_str = self.workout_date_var.get()
            
            if not validate_date(date_str):
                return

            if not exercise or exercise not in EXERCISE_DB:
                messagebox.showerror("Error", "Please select a valid exercise")
                return
            
            # Calculate calories
            calories_per_min = EXERCISE_DB[exercise]['calories']
            calories_burned = np.round(calories_per_min * duration * weight, 2)

            self.controller.workout_id_counter += 1
            # Add to workout data
            workout_entry = {
                'id': self.controller.workout_id_counter,
                'date': date_str,
                'exercise': exercise,
                'duration': duration,
                'weight': weight,
                'calories': calories_burned
            }
            self.controller.workout_data.append(workout_entry)
            self.controller.workout_data.sort(key=lambda x: x['date'], reverse=True)
            self.refresh_workout_history()
            self.controller.progress_tab.update_charts()
            self.controller.analytics_tab.update_analytics()
            self.controller.save_data()

            # Clear input fields for next entry
            self.exercise_var.set('')
            self.duration_var.set('')
            messagebox.showinfo("Success", "Workout logged successfully! 💪")
            
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers")
    
    def refresh_workout_history(self):
        # Clear existing data
        for item in self.workout_tree.get_children():
            self.workout_tree.delete(item)
        
        # Add data to treeview
        for workout in self.controller.workout_data:
            self.workout_tree.insert('', 'end', iid=workout['id'], values=(
                workout['date'],
                workout['exercise'],
                workout['duration'],
                workout['weight'],
                workout['calories'],
            ))
    
    def delete_workout_entry(self):
        selected_items = self.workout_tree.selection()
        if not selected_items:
            messagebox.showwarning("Warning", "Please select an entry to delete.")
            return

        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete the selected entry/entries?"):
            for item_id in selected_items:
                self.controller.workout_data[:] = [d for d in self.controller.workout_data if d.get('id') != int(item_id)]
                self.workout_tree.delete(item_id)
            
            self.controller.save_data()
            self.controller.progress_tab.update_charts()
            self.controller.analytics_tab.update_analytics()
            messagebox.showinfo("Success", "Entry deleted successfully.")

    def edit_workout_entry(self):
        selected_items = self.workout_tree.selection()
        if not selected_items:
            messagebox.showwarning("Warning", "Please select a workout to edit.")
            return
        if len(selected_items) > 1:
            messagebox.showwarning("Warning", "Please select only one workout to edit.")
            return

        item_id = int(selected_items[0])
        workout = next((w for w in self.controller.workout_data if w.get('id') == item_id), None)

        if workout:
            self.exercise_var.set(workout['exercise'])
            self.duration_var.set(str(workout['duration']))
            self.weight_var.set(str(workout['weight']))
            self.workout_date_var.set(workout['date'])
            
            self.controller.workout_data = [w for w in self.controller.workout_data if w.get('id') != item_id]
            
            self.refresh_workout_history()
            self.controller.save_data()
            
            messagebox.showinfo("Edit", "Workout details loaded for editing. Log again after making changes.")