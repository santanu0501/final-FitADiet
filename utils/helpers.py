import json
import os
from datetime import datetime, date
from tkinter import messagebox
from utils.constants import DATA_FILE

def validate_date(date_str: str) -> bool:
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        messagebox.showerror("Error", "Invalid date format. Please use YYYY-MM-DD.")
        return False

def save_data(workout_data, meal_data, weight_data):
    data = {
        'workout_data': workout_data,
        'meal_data': meal_data,
        'weight_data': weight_data
    }
    
    try:
        with open(DATA_FILE, 'w') as f:
            json.dump(data, f, indent=2)
        return True
    except Exception as e:
        messagebox.showerror("Error", f"Failed to save data: {str(e)}")
        return False

def load_data():
    try:
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'r') as f:
                return json.load(f)
    except Exception as e:
        messagebox.showerror("Error", f"Failed to load data: {str(e)}")
    return {'workout_data': [], 'meal_data': [], 'weight_data': []}

def update_id_counters(workout_data, meal_data, weight_data):
    workout_id_counter = max([w.get('id', 0) for w in workout_data] or [0])
    meal_id_counter = max([m.get('id', 0) for m in meal_data] or [0])
    weight_id_counter = max([w.get('id', 0) for w in weight_data] or [0])
    return workout_id_counter, meal_id_counter, weight_id_counter

def get_latest_weight(weight_data):
    if not weight_data:
        return ""
    return str(weight_data[0]['weight'])