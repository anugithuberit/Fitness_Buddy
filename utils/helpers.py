"""
utils/helpers.py
----------------
Miscellaneous helper functions used across routes and templates.
"""

import uuid
import logging
from datetime import date, datetime, timedelta
from typing import Any, Dict, List, Optional


logger = logging.getLogger(__name__)


def generate_id(prefix: str = "") -> str:
    """Generate a short unique ID."""
    uid = str(uuid.uuid4())[:8]
    return f"{prefix}{uid}" if prefix else uid


def today_iso() -> str:
    """Return today's date as ISO string."""
    return date.today().isoformat()


def now_iso() -> str:
    """Return current datetime as ISO string."""
    return datetime.now().isoformat(timespec="seconds")


def get_greeting() -> str:
    """Return a time-based greeting."""
    hour = datetime.now().hour
    if hour < 12:
        return "Good Morning"
    elif hour < 17:
        return "Good Afternoon"
    else:
        return "Good Evening"


def format_date_display(iso_date: str) -> str:
    """Convert ISO date string to human-readable format."""
    try:
        d = date.fromisoformat(iso_date)
        return d.strftime("%d %b %Y")
    except (ValueError, TypeError):
        return iso_date


def last_n_days(n: int = 7) -> List[str]:
    """Return list of ISO date strings for the last N days (newest first)."""
    today = date.today()
    return [(today - timedelta(days=i)).isoformat() for i in range(n)]


def calculate_streak(completed_dates: List[str]) -> int:
    """Calculate the current consecutive-day streak."""
    if not completed_dates:
        return 0

    dates = sorted(set(completed_dates), reverse=True)
    today = date.today()
    streak = 0

    for i, d_str in enumerate(dates):
        try:
            d = date.fromisoformat(d_str)
        except ValueError:
            continue
        expected = today - timedelta(days=i)
        if d == expected:
            streak += 1
        else:
            break

    return streak


def safe_float(value: Any, default: float = 0.0) -> float:
    """Safely convert a value to float."""
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def safe_int(value: Any, default: int = 0) -> int:
    """Safely convert a value to int."""
    try:
        return int(float(value))
    except (TypeError, ValueError):
        return default


def get_bmi_color(bmi: float) -> str:
    """Return Bootstrap color class for a BMI value."""
    if bmi < 18.5:   return "info"
    if bmi < 25.0:   return "success"
    if bmi < 30.0:   return "warning"
    return "danger"


def get_progress_summary(entries: List[Dict]) -> Dict:
    """Compute a weekly summary dict from progress entries."""
    if not entries:
        return {
            "avg_weight": 0, "total_steps": 0, "avg_water": 0,
            "avg_sleep": 0, "workouts_done": 0, "avg_calories": 0,
        }

    weights   = [e["weight_kg"]        for e in entries if e.get("weight_kg")]
    steps_    = [e["steps"]            for e in entries if e.get("steps")]
    water_    = [e["water_litres"]     for e in entries if e.get("water_litres")]
    sleep_    = [e["sleep_hours"]      for e in entries if e.get("sleep_hours")]
    cals_     = [e["calories_consumed"] for e in entries if e.get("calories_consumed")]
    workouts  = sum(1 for e in entries if e.get("workout_done"))

    def avg(lst):
        return round(sum(lst) / len(lst), 1) if lst else 0

    return {
        "avg_weight":    avg(weights),
        "total_steps":   sum(steps_),
        "avg_water":     avg(water_),
        "avg_sleep":     avg(sleep_),
        "workouts_done": workouts,
        "avg_calories":  safe_int(avg(cals_)),
    }
