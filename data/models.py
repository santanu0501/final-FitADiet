# Data models for the application
from dataclasses import dataclass
from typing import Optional
from datetime import date

@dataclass
class WorkoutEntry:
    id: int
    date: str
    exercise: str
    duration: float
    weight: float
    calories: float

@dataclass
class MealEntry:
    id: int
    date: str
    food: str
    quantity: float
    calories: float

@dataclass
class WeightEntry:
    id: int
    date: str
    weight: float