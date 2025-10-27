# Modern color scheme
COLORS = {
    'primary': '#2E86AB',
    'secondary': '#A23B72',
    'accent': '#F18F01',
    'success': '#28A745',
    'danger': '#DC3545',
    'warning': '#FFC107',
    'light': '#F8F9FA',
    'dark': '#343A40',
    'background': '#FFFFFF',
    'card_bg': '#F0F8FF'
}

DATA_FILE = 'fitness_data.json'

# Enhanced Exercise database (calories burned per minute per kg)
EXERCISE_DB = {
    'Running': {'calories': 0.12, 'category': 'Cardio', 'intensity': 'High'},
    'Jogging': {'calories': 0.09, 'category': 'Cardio', 'intensity': 'Medium'},
    'Walking': {'calories': 0.06, 'category': 'Cardio', 'intensity': 'Low'},
    'Cycling': {'calories': 0.08, 'category': 'Cardio', 'intensity': 'Medium'},
    'Swimming': {'calories': 0.10, 'category': 'Cardio', 'intensity': 'High'},
    'Weight Training': {'calories': 0.07, 'category': 'Strength', 'intensity': 'Medium'},
    'Yoga': {'calories': 0.04, 'category': 'Flexibility', 'intensity': 'Low'},
    'Pilates': {'calories': 0.05, 'category': 'Flexibility', 'intensity': 'Low'},
    'HIIT': {'calories': 0.14, 'category': 'Cardio', 'intensity': 'High'},
    'Dancing': {'calories': 0.08, 'category': 'Cardio', 'intensity': 'Medium'},
    'Boxing': {'calories': 0.11, 'category': 'Cardio', 'intensity': 'High'},
    'Rowing': {'calories': 0.09, 'category': 'Cardio', 'intensity': 'High'},
    'Elliptical': {'calories': 0.08, 'category': 'Cardio', 'intensity': 'Medium'},
    'Stair Climbing': {'calories': 0.10, 'category': 'Cardio', 'intensity': 'High'},
    'Jump Rope': {'calories': 0.12, 'category': 'Cardio', 'intensity': 'High'},
    'Hiking': {'calories': 0.07, 'category': 'Cardio', 'intensity': 'Medium'},
    'Kickboxing': {'calories': 0.13, 'category': 'Cardio', 'intensity': 'High'},
    'Zumba': {'calories': 0.08, 'category': 'Cardio', 'intensity': 'Medium'},
    'CrossFit': {'calories': 0.15, 'category': 'Strength', 'intensity': 'High'},
    'Tai Chi': {'calories': 0.03, 'category': 'Flexibility', 'intensity': 'Low'}
}

# Enhanced Food database (calories per 100g)
FOOD_DB = {
    # Fruits
    'Apple': {'calories': 52, 'category': 'Fruit', 'protein': 0.3, 'carbs': 14, 'fat': 0.2},
    'Banana': {'calories': 89, 'category': 'Fruit', 'protein': 1.1, 'carbs': 23, 'fat': 0.3},
    'Orange': {'calories': 47, 'category': 'Fruit', 'protein': 0.9, 'carbs': 12, 'fat': 0.1},
    'Strawberries': {'calories': 32, 'category': 'Fruit', 'protein': 0.7, 'carbs': 8, 'fat': 0.3},
    'Blueberries': {'calories': 57, 'category': 'Fruit', 'protein': 0.7, 'carbs': 14, 'fat': 0.3},
    'Grapes': {'calories': 69, 'category': 'Fruit', 'protein': 0.7, 'carbs': 18, 'fat': 0.2},
    
    # Vegetables
    'Broccoli': {'calories': 34, 'category': 'Vegetable', 'protein': 2.8, 'carbs': 7, 'fat': 0.4},
    'Carrot': {'calories': 41, 'category': 'Vegetable', 'protein': 0.9, 'carbs': 10, 'fat': 0.2},
    'Spinach': {'calories': 23, 'category': 'Vegetable', 'protein': 2.9, 'carbs': 4, 'fat': 0.4},
    'Potato': {'calories': 77, 'category': 'Vegetable', 'protein': 2, 'carbs': 17, 'fat': 0.1},
    'Sweet Potato': {'calories': 86, 'category': 'Vegetable', 'protein': 1.6, 'carbs': 20, 'fat': 0.1},
    
    # Proteins
    'Chicken Breast': {'calories': 165, 'category': 'Protein', 'protein': 31, 'carbs': 0, 'fat': 3.6},
    'Salmon': {'calories': 208, 'category': 'Protein', 'protein': 20, 'carbs': 0, 'fat': 13},
    'Egg': {'calories': 155, 'category': 'Protein', 'protein': 13, 'carbs': 1.1, 'fat': 11},
    'Tuna': {'calories': 132, 'category': 'Protein', 'protein': 29, 'carbs': 0, 'fat': 1},
    'Lean Beef': {'calories': 250, 'category': 'Protein', 'protein': 26, 'carbs': 0, 'fat': 15},
    'Tofu': {'calories': 76, 'category': 'Protein', 'protein': 8, 'carbs': 2, 'fat': 4},
    'Turkey Breast': {'calories': 135, 'category': 'Protein', 'protein': 30, 'carbs': 0, 'fat': 1},
    
    # Carbs
    'Rice (cooked)': {'calories': 130, 'category': 'Carb', 'protein': 2.7, 'carbs': 28, 'fat': 0.3},
    'Pasta (cooked)': {'calories': 131, 'category': 'Carb', 'protein': 5, 'carbs': 25, 'fat': 1},
    'Bread': {'calories': 265, 'category': 'Carb', 'protein': 9, 'carbs': 49, 'fat': 3},
    'Oatmeal': {'calories': 68, 'category': 'Carb', 'protein': 2.4, 'carbs': 12, 'fat': 1.4},
    'Quinoa': {'calories': 120, 'category': 'Carb', 'protein': 4.4, 'carbs': 21, 'fat': 1.9},
    
    # Dairy
    'Milk': {'calories': 42, 'category': 'Dairy', 'protein': 3.4, 'carbs': 5, 'fat': 1},
    'Yogurt': {'calories': 59, 'category': 'Dairy', 'protein': 3.5, 'carbs': 4.7, 'fat': 3.3},
    'Cheese': {'calories': 402, 'category': 'Dairy', 'protein': 25, 'carbs': 1.3, 'fat': 33},
    'Greek Yogurt': {'calories': 59, 'category': 'Dairy', 'protein': 10, 'carbs': 4, 'fat': 0.4},
    
    # Nuts & Seeds
    'Almonds': {'calories': 579, 'category': 'Nuts', 'protein': 21, 'carbs': 22, 'fat': 50},
    'Walnuts': {'calories': 654, 'category': 'Nuts', 'protein': 15, 'carbs': 14, 'fat': 65},
    'Peanut Butter': {'calories': 588, 'category': 'Nuts', 'protein': 25, 'carbs': 20, 'fat': 50},
    
    # Beverages
    'Coffee': {'calories': 1, 'category': 'Beverage', 'protein': 0.1, 'carbs': 0, 'fat': 0},
    'Green Tea': {'calories': 1, 'category': 'Beverage', 'protein': 0.2, 'carbs': 0, 'fat': 0},
    'Protein Shake': {'calories': 120, 'category': 'Beverage', 'protein': 24, 'carbs': 3, 'fat': 1}
}