"""
models/habit.py
---------------
Habit tracking model (stored in Flask session).
"""

from dataclasses import dataclass, field, asdict
from typing import List
from datetime import date


@dataclass
class Habit:
    """A single trackable habit."""
    id: str = ""
    name: str = ""
    icon: str = "check-circle"
    category: str = "fitness"   # fitness | nutrition | sleep | wellness | custom
    target_per_week: int = 7    # how many days per week
    completed_dates: List[str] = field(default_factory=list)  # ISO date strings
    streak: int = 0
    best_streak: int = 0
    color: str = "#3b82d4"

    def mark_done(self, for_date: str = None) -> None:
        today = for_date or date.today().isoformat()
        if today not in self.completed_dates:
            self.completed_dates.append(today)

    def is_done_today(self) -> bool:
        return date.today().isoformat() in self.completed_dates

    def completion_rate(self, days: int = 7) -> float:
        """Return completion % over the last N days."""
        if not days:
            return 0.0
        from datetime import timedelta
        today = date.today()
        recent = {(today - timedelta(days=i)).isoformat() for i in range(days)}
        done = len(recent & set(self.completed_dates))
        return round(done / days * 100, 1)

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "Habit":
        valid_fields = {f.name for f in cls.__dataclass_fields__.values()}
        filtered = {k: v for k, v in data.items() if k in valid_fields}
        return cls(**filtered)


# Default habits to seed a new profile
DEFAULT_HABITS = [
    {"id": "h1", "name": "Morning Workout",    "icon": "activity",       "category": "fitness",   "target_per_week": 5, "color": "#3b82d4"},
    {"id": "h2", "name": "Drink 2.5 L Water",  "icon": "droplet",        "category": "nutrition", "target_per_week": 7, "color": "#06b6d4"},
    {"id": "h3", "name": "Eat Healthy Meals",  "icon": "egg-fried",      "category": "nutrition", "target_per_week": 7, "color": "#22c55e"},
    {"id": "h4", "name": "8 Hours Sleep",       "icon": "moon-stars",     "category": "sleep",     "target_per_week": 7, "color": "#8b5cf6"},
    {"id": "h5", "name": "10,000 Steps",        "icon": "person-walking", "category": "fitness",   "target_per_week": 5, "color": "#f59e0b"},
    {"id": "h6", "name": "Evening Stretch",     "icon": "person-arms-up", "category": "wellness",  "target_per_week": 5, "color": "#ec4899"},
]
