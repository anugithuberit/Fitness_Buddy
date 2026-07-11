"""
utils/validators.py
-------------------
Input validation helpers for API routes.
"""

from typing import Tuple


def validate_profile_data(data: dict) -> Tuple[bool, str]:
    """Validate profile form data. Returns (is_valid, error_message)."""
    name = data.get("name", "").strip()
    if not name or len(name) < 2:
        return False, "Name must be at least 2 characters."
    if len(name) > 60:
        return False, "Name must be 60 characters or fewer."

    try:
        age = int(data.get("age", 0))
        if not 5 <= age <= 120:
            return False, "Age must be between 5 and 120."
    except (TypeError, ValueError):
        return False, "Age must be a valid number."

    try:
        weight = float(data.get("weight_kg", 0))
        if not 20 <= weight <= 500:
            return False, "Weight must be between 20 and 500 kg."
    except (TypeError, ValueError):
        return False, "Weight must be a valid number."

    try:
        height = float(data.get("height_cm", 0))
        if not 50 <= height <= 280:
            return False, "Height must be between 50 and 280 cm."
    except (TypeError, ValueError):
        return False, "Height must be a valid number."

    valid_genders = {"male", "female", "other"}
    if data.get("gender", "").lower() not in valid_genders:
        return False, "Gender must be male, female, or other."

    return True, ""


def validate_chat_message(data: dict) -> Tuple[bool, str]:
    """Validate chat message data."""
    message = data.get("message", "").strip()
    if not message:
        return False, "Message cannot be empty."
    if len(message) > 2000:
        return False, "Message is too long (max 2000 characters)."
    return True, ""


def validate_progress_entry(data: dict) -> Tuple[bool, str]:
    """Validate progress log entry."""
    try:
        weight = float(data.get("weight_kg", 0))
        if weight and not 20 <= weight <= 500:
            return False, "Weight must be between 20 and 500 kg."
    except (TypeError, ValueError):
        return False, "Weight must be a valid number."

    try:
        steps = int(data.get("steps", 0))
        if steps < 0 or steps > 100000:
            return False, "Steps must be between 0 and 100,000."
    except (TypeError, ValueError):
        return False, "Steps must be a valid integer."

    return True, ""


def validate_habit_data(data: dict) -> Tuple[bool, str]:
    """Validate habit creation data."""
    name = data.get("name", "").strip()
    if not name or len(name) < 2:
        return False, "Habit name must be at least 2 characters."
    if len(name) > 80:
        return False, "Habit name must be 80 characters or fewer."

    try:
        target = int(data.get("target_per_week", 7))
        if not 1 <= target <= 7:
            return False, "Target must be between 1 and 7 days per week."
    except (TypeError, ValueError):
        return False, "Target per week must be a valid integer."

    return True, ""
