# Fitness & Diet Tracker Pro

A comprehensive desktop application for tracking workouts, diet, and fitness progress built with Python and Tkinter.

## Features

- **Workout Logging**: Track exercises with calorie calculations
- **Diet Tracking**: Log meals with nutritional information
- **Progress Charts**: Visualize calorie balance and weight trends
- **Analytics**: View exercise distributions and summary statistics
- **Daily Summaries**: Generate comprehensive daily reports
- **Data Persistence**: Automatic saving and loading of your data

fitness-tracker/
├── main.py                 # Application entry point
├── requirements.txt        # Python dependencies
├── fitness_data.json       # Auto-generated data storage
├── gui/                    # User interface components
│   ├── __init__.py
│   ├── main_window.py     # Main application window
│   ├── workout_tab.py     # Workout logging interface
│   ├── diet_tab.py        # Meal logging interface
│   ├── progress_tab.py    # Charts and progress tracking
│   ├── logs_tab.py        # Daily summaries and logs
│   └── analytics_tab.py   # Analytics and insights
├── utils/                  # Utility functions
│   ├── __init__.py
│   ├── constants.py       # Color scheme, exercise & food databases
│   └── helpers.py         # Data management utilities
└── data/                   # Data models
    ├── __init__.py
    └── models.py          # Data class definitions


    🎯 Usage Guide
First Time Setup
Launch the application: python main.py

Set your current weight in the Progress tab

Start logging workouts and meals

Logging Workouts
Go to Workout Log tab

Select exercise category and specific exercise

Enter duration (minutes) and your weight

Click "Calculate Calories" to see estimate

Click "Log Workout" to save

Tracking Meals
Go to Diet Log tab

Select food category and specific food item

Enter quantity in grams

View calculated calories and nutrition info

Click "Log Meal" to save

Monitoring Progress
Progress Charts: View calorie balance and weight trends

Analytics: See exercise and food category distributions

Daily Logs: Generate comprehensive daily summaries

💾 Data Management
Automatic Saving
All data automatically saves to fitness_data.json

Data persists between application sessions

No internet connection required

Data Export
Generate daily summaries in Logs tab

Export to timestamped text files: fitness_log_YYYYMMDD.txt

Full control over your data

Backup Recommendations
Regularly backup your fitness_data.json file

Export important logs to external storage

The application creates all necessary files automatically

🎨 Customization
Adding New Exercises
Edit utils/constants.py:

python
'Your Exercise': {
    'calories': 0.10,  # calories burned per minute per kg
    'category': 'Cardio',
    'intensity': 'Medium'
}
Adding New Foods
python
'Your Food': {
    'calories': 100,    # calories per 100g
    'category': 'Protein',
    'protein': 20.0,    # grams per 100g
    'carbs': 5.0,       # grams per 100g
    'fat': 2.0          # grams per 100g
}
Modifying Colors
Update the color scheme in utils/constants.py:

python
COLORS = {
    'primary': '#2E86AB',
    'secondary': '#A23B72',
    'accent': '#F18F01',
    # ... customize as needed
}
🔧 Troubleshooting
Common Issues
Application Won't Start

Verify Python version (3.8+ required)

Check all dependencies are installed: pip list

Ensure you're running from the correct directory

Charts Not Displaying

Update matplotlib: pip install --upgrade matplotlib

Check system display requirements

Verify backend compatibility

Data Not Saving

Check file permissions in the application directory

Ensure fitness_data.json isn't open in another program

Verify sufficient disk space

Import Errors

Run from project root directory

Ensure all __init__.py files are present

Check Python path includes project directory

Performance Tips
Close other memory-intensive applications

Regular application restarts for long sessions

Keep data files organized and backed up

🤝 Contributing
We welcome contributions! Please feel free to submit issues, feature requests, or pull requests.

Development Setup
Fork the repository

Create a feature branch: git checkout -b feature/amazing-feature

Commit changes: git commit -m 'Add amazing feature'

Push to branch: git push origin feature/amazing-feature

Open a Pull Request

Areas for Contribution
New exercise and food database entries

Additional chart types and visualizations

Export functionality enhancements

UI/UX improvements

Performance optimizations

📄 License
This project is licensed under the MIT License - see the LICENSE file for details.

🙏 Acknowledgments
Built with amazing open-source libraries:

NumPy for numerical computations

Pandas for data manipulation

Matplotlib for beautiful visualizations

Tkinter for the GUI framework
