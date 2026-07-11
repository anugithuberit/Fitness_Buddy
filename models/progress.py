"""
models/progress.py
------------------
Progress log entries stored in Flask session.
"""

from dataclasses import dataclass, field, asdict
from datetime import date


@dataclass
class ProgressEntry:
    """A single progress log entry."""
    id: str = ""
    date: str = ""
    weight_kg: float = 0.0
    body_fat_pct: float = 0.0
    chest_cm: float = 0.0
    waist_cm: float = 0.0
    hips_cm: float = 0.0
    bicep_cm: float = 0.0
    thigh_cm: float = 0.0
    steps: int = 0
    calories_burned: int = 0
    calories_consumed: int = 0
    water_litres: float = 0.0
    sleep_hours: float = 0.0
    workout_done: bool = False
    mood: str = "neutral"   # great | good | neutral | tired | bad
    notes: str = ""

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "ProgressEntry":
        valid_fields = {f.name for f in cls.__dataclass_fields__.values()}
        filtered = {k: v for k, v in data.items() if k in valid_fields}
        return cls(**filtered)
