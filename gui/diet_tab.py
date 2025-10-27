import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
from datetime import date
from utils.constants import COLORS, FOOD_DB
from utils.helpers import validate_date

class DietTab:
    def __init__(self, parent, controller):
        self.controller = controller
        self.frame = ttk.Frame(parent, style='Custom.TFrame')
        self.setup_diet_tab()
        
    def setup_diet_tab(self):
        # Similar modern layout as workout tab
        main_frame = ttk.Frame(self.frame, style='Custom.TFrame')
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Left side - Input form
        left_frame = ttk.Frame(main_frame, style='Custom.TFrame')
        left_frame.pack(side='left', fill='both', padx=(0, 10))
        
        # Meal input card
        input_card = ttk.LabelFrame(left_frame, text="🍽️ Log Meal", padding=15, style='Card.TFrame')
        input_card.pack(fill='x', pady=(0, 10))
        
        # Food selection with category filtering
        ttk.Label(input_card, text="Food Category:", style='Header.TLabel').grid(row=0, column=0, sticky='w', pady=8)
        self.food_category_var = tk.StringVar(value='All')
        categories = ['All', 'Fruit', 'Vegetable', 'Protein', 'Carb', 'Dairy', 'Nuts', 'Beverage']
        category_combo = ttk.Combobox(input_card, textvariable=self.food_category_var, values=categories, state='readonly', width=15)
        category_combo.grid(row=0, column=1, padx=5, pady=8)
        category_combo.bind('<<ComboboxSelected>>', self.filter_foods)
        
        ttk.Label(input_card, text="Food Item:", style='Header.TLabel').grid(row=1, column=0, sticky='w', pady=8)
        self.food_var = tk.StringVar()
        self.food_combo = ttk.Combobox(input_card, textvariable=self.food_var, width=20)
        self.food_combo.grid(row=1, column=1, padx=5, pady=8)
        self.filter_foods()
        
        # Quantity
        ttk.Label(input_card, text="Quantity (g):", style='Header.TLabel').grid(row=2, column=0, sticky='w', pady=8)
        self.quantity_var = tk.StringVar()
        ttk.Entry(input_card, textvariable=self.quantity_var, width=15).grid(row=2, column=1, padx=5, pady=8)
        
        # Date
        ttk.Label(input_card, text="Date:", style='Header.TLabel').grid(row=3, column=0, sticky='w', pady=8)
        self.meal_date_var = tk.StringVar(value=date.today().strftime('%Y-%m-%d'))
        ttk.Entry(input_card, textvariable=self.meal_date_var, width=15).grid(row=3, column=1, padx=5, pady=8)
        
        # Buttons
        button_frame = ttk.Frame(input_card, style='Custom.TFrame')
        button_frame.grid(row=4, column=0, columnspan=2, pady=15)
        
        ttk.Button(button_frame, text="Calculate Calories", 
                  command=self.calculate_food_calories, style='Accent.TButton').pack(side='left', padx=5)
        ttk.Button(button_frame, text="Log Meal", 
                  command=self.log_meal, style='Success.TButton').pack(side='left', padx=5)
        
        # Results display
        self.food_calories_result = ttk.Label(input_card, text="Calories: 0", 
                                            font=('Arial', 12, 'bold'), foreground=COLORS['primary'])
        self.food_calories_result.grid(row=5, column=0, columnspan=2, pady=10)
        
        # Nutrition info display
        self.nutrition_info = ttk.Label(input_card, text="", foreground=COLORS['secondary'], font=('Arial', 9))
        self.nutrition_info.grid(row=6, column=0, columnspan=2, pady=5)
        self.food_combo.bind('<<ComboboxSelected>>', self.show_nutrition_info)
        
        # Right side - History
        right_frame = ttk.Frame(main_frame, style='Custom.TFrame')
        right_frame.pack(side='right', fill='both', expand=True)
        
        # Meal history card
        history_card = ttk.LabelFrame(right_frame, text="📋 Meal History", padding=15, style='Card.TFrame')
        history_card.pack(fill='both', expand=True)
        
        # Treeview with scrollbar
        tree_frame = ttk.Frame(history_card, style='Custom.TFrame')
        tree_frame.pack(fill='both', expand=True)
        
        columns = ('Date', 'Food', 'Quantity', 'Calories')
        self.meal_tree = ttk.Treeview(tree_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.meal_tree.heading(col, text=col)
            self.meal_tree.column(col, width=120)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(tree_frame, orient='vertical', command=self.meal_tree.yview)
        self.meal_tree.configure(yscrollcommand=scrollbar.set)
        self.meal_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Edit/Delete buttons
        history_button_frame = ttk.Frame(history_card, style='Custom.TFrame')
        history_button_frame.pack(fill='x', pady=10)

        ttk.Button(history_button_frame, text="✏️ Edit Selected",
                  command=self.edit_meal_entry).pack(side='left', padx=5)
        ttk.Button(history_button_frame, text="🗑️ Delete Selected",
                  command=self.delete_meal_entry, style='Danger.TButton').pack(side='left', padx=5)
        ttk.Button(history_button_frame, text="🔄 Refresh",
                  command=self.refresh_meal_history).pack(side='right', padx=5)

        # Refresh meal history
        self.refresh_meal_history()
    
    def filter_foods(self, event=None):
        category = self.food_category_var.get()
        if category == 'All':
            foods = list(FOOD_DB.keys())
        else:
            foods = [food for food, info in FOOD_DB.items() if info['category'] == category]
        
        self.food_combo['values'] = sorted(foods)
    
    def show_nutrition_info(self, event=None):
        food = self.food_var.get()
        if food in FOOD_DB:
            info = FOOD_DB[food]
            self.nutrition_info.config(
                text=f"P: {info['protein']}g | C: {info['carbs']}g | F: {info['fat']}g"
            )
    
    def calculate_food_calories(self):
        try:
            food = self.food_var.get()
            quantity = float(self.quantity_var.get())
            
            if food not in FOOD_DB:
                messagebox.showerror("Error", "Please select a valid food item")
                return
            
            # Calculate calories using numpy
            calories_per_100g = FOOD_DB[food]['calories']
            total_calories = np.round((calories_per_100g / 100) * quantity, 2)
            
            self.food_calories_result.config(text=f"🍽️ Calories: {total_calories}")
            
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid quantity")
    
    def log_meal(self):
        try:
            food = self.food_var.get()
            quantity = float(self.quantity_var.get())
            date_str = self.meal_date_var.get()

            if not validate_date(date_str):
                return

            if not food or food not in FOOD_DB:
                messagebox.showerror("Error", "Please select a valid food item")
                return
            
            # Calculate calories
            calories_per_100g = FOOD_DB[food]['calories']
            total_calories = np.round((calories_per_100g / 100) * quantity, 2)

            self.controller.meal_id_counter += 1
            # Add to meal data
            meal_entry = {
                'id': self.controller.meal_id_counter,
                'date': date_str,
                'food': food,
                'quantity': quantity,
                'calories': total_calories
            }
            self.controller.meal_data.append(meal_entry)
            self.controller.meal_data.sort(key=lambda x: x['date'], reverse=True)
            self.refresh_meal_history()
            self.controller.analytics_tab.update_analytics()
            self.controller.save_data()

            # Clear input fields
            self.food_var.set('')
            self.quantity_var.set('')
            messagebox.showinfo("Success", "Meal logged successfully! 🍎")
            
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers")
    
    def refresh_meal_history(self):
        # Clear existing data
        for item in self.meal_tree.get_children():
            self.meal_tree.delete(item)
        
        # Add data to treeview
        for meal in self.controller.meal_data:
            self.meal_tree.insert('', 'end', iid=meal['id'], values=(
                meal['date'],
                meal['food'],
                meal['quantity'],
                meal['calories']
            ))
    
    def delete_meal_entry(self):
        selected_items = self.meal_tree.selection()
        if not selected_items:
            messagebox.showwarning("Warning", "Please select an entry to delete.")
            return

        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete the selected entry/entries?"):
            for item_id in selected_items:
                self.controller.meal_data[:] = [d for d in self.controller.meal_data if d.get('id') != int(item_id)]
                self.meal_tree.delete(item_id)
            
            self.controller.save_data()
            self.controller.analytics_tab.update_analytics()
            messagebox.showinfo("Success", "Entry deleted successfully.")

    def edit_meal_entry(self):
        selected_items = self.meal_tree.selection()
        if not selected_items:
            messagebox.showwarning("Warning", "Please select a meal to edit.")
            return
        if len(selected_items) > 1:
            messagebox.showwarning("Warning", "Please select only one meal to edit.")
            return

        item_id = int(selected_items[0])
        meal = next((m for m in self.controller.meal_data if m.get('id') == item_id), None)

        if meal:
            self.food_var.set(meal['food'])
            self.quantity_var.set(str(meal['quantity']))
            self.meal_date_var.set(meal['date'])
            
            self.controller.meal_data = [m for m in self.controller.meal_data if m.get('id') != item_id]
            
            self.refresh_meal_history()
            self.controller.save_data()
            
            messagebox.showinfo("Edit", "Meal details loaded for editing. Log again after making changes.")