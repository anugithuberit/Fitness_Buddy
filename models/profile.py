"""
models/profile.py
-----------------
In-memory / session-based user profile model.
"""

from dataclasses import dataclass, field, asdict
from typing import Optional, List


@dataclass
class FitnessProfile:
    """Represents a single user's fitness profile."""
    id: str = ""
    name: str = ""
    age: int = 25
    gender: str = "male"               # male | female | other
    weight_kg: float = 70.0
    height_cm: float = 170.0
    fitness_goal: str = "maintenance"  # weight_loss | weight_gain | muscle_building | maintenance | endurance
    fitness_level: str = "beginner"    # beginner | intermediate | advanced
    workout_type: str = "home workout" # home workout | gym | yoga | cardio | mixed
    days_per_week: int = 4
    dietary_preference: str = "vegetarian"  # vegetarian | non-vegetarian | vegan
    allergies: str = "none"
    target_weight_kg: Optional[float] = None
    daily_steps_goal: int = 8000
    water_goal_litres: float = 2.5
    sleep_goal_hours: float = 8.0
    avatar: str = "default"

    # Computed properties (populated by utils/calculators.py)
    bmi: Optional[float] = None
    bmr: Optional[float] = None
    tdee: Optional[float] = None

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "FitnessProfile":
        valid_fields = {f.name for f in cls.__dataclass_fields__.values()}
        filtered = {k: v for k, v in data.items() if k in valid_fields}
        return cls(**filtered)


@dataclass
class FamilyMember(FitnessProfile):
    """Family member inherits FitnessProfile with a relationship tag."""
    relationship: str = "self"   # self | spouse | child | parent | sibling | other
    is_primary: bool = False
