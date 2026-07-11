"""
utils/calculators.py
--------------------
Health & fitness calculation utilities.
"""

import math


# ─────────────────────────── BMI ──────────────────────────────────────────────

def calculate_bmi(weight_kg: float, height_cm: float) -> dict:
    """
    Calculate BMI and return category.

    Returns:
        dict with keys: bmi, category, description, color
    """
    if height_cm <= 0 or weight_kg <= 0:
        return {"bmi": 0, "category": "Invalid", "description": "Invalid input", "color": "secondary"}

    height_m = height_cm / 100
    bmi = round(weight_kg / (height_m ** 2), 1)

    if bmi < 18.5:
        category, description, color = "Underweight", "You are underweight. Consider consulting a nutritionist.", "info"
    elif bmi < 25.0:
        category, description, color = "Normal", "Great! You have a healthy weight. Keep it up! 🎉", "success"
    elif bmi < 30.0:
        category, description, color = "Overweight", "You are slightly overweight. A balanced diet and exercise can help.", "warning"
    else:
        category, description, color = "Obese", "Please consult a healthcare professional for a personalised plan.", "danger"

    return {"bmi": bmi, "category": category, "description": description, "color": color}


# ─────────────────────────── BMR ──────────────────────────────────────────────

def calculate_bmr(weight_kg: float, height_cm: float, age: int, gender: str) -> float:
    """
    Mifflin-St Jeor BMR formula.

    Returns:
        BMR in kcal/day (rounded to nearest integer).
    """
    if gender.lower() in ("male", "m"):
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age + 5
    else:
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age - 161

    return round(bmr)


# ─────────────────────────── TDEE ─────────────────────────────────────────────

ACTIVITY_MULTIPLIERS = {
    "sedentary":        {"label": "Sedentary (little/no exercise)",         "multiplier": 1.2},
    "light":            {"label": "Lightly Active (1–3 days/week)",          "multiplier": 1.375},
    "moderate":         {"label": "Moderately Active (3–5 days/week)",       "multiplier": 1.55},
    "active":           {"label": "Very Active (6–7 days/week)",              "multiplier": 1.725},
    "very_active":      {"label": "Extra Active (physical job + hard exercise)", "multiplier": 1.9},
}


def calculate_tdee(bmr: float, activity_level: str = "moderate") -> dict:
    """
    Calculate TDEE based on BMR and activity level.

    Returns:
        dict with tdee, weight_loss, weight_gain, activity_label
    """
    info = ACTIVITY_MULTIPLIERS.get(activity_level, ACTIVITY_MULTIPLIERS["moderate"])
    tdee = round(bmr * info["multiplier"])
    return {
        "tdee": tdee,
        "weight_loss": tdee - 500,
        "aggressive_loss": tdee - 750,
        "weight_gain": tdee + 300,
        "muscle_gain": tdee + 500,
        "activity_label": info["label"],
    }


# ─────────────────────────── WATER ────────────────────────────────────────────

def calculate_water_intake(weight_kg: float, activity_level: str = "moderate",
                            climate: str = "temperate") -> dict:
    """
    Calculate daily water intake recommendation.

    Returns:
        dict with litres, ml, glasses (250 ml each)
    """
    base_ml = weight_kg * 35   # 35 ml per kg body weight

    activity_add = {
        "sedentary": 0,
        "light": 250,
        "moderate": 500,
        "active": 750,
        "very_active": 1000,
    }.get(activity_level, 500)

    climate_add = {
        "cold": -200,
        "temperate": 0,
        "hot": 400,
        "very_hot": 700,
    }.get(climate, 0)

    total_ml = round(base_ml + activity_add + climate_add)
    total_litres = round(total_ml / 1000, 1)
    glasses = math.ceil(total_ml / 250)

    return {"ml": total_ml, "litres": total_litres, "glasses": glasses}


# ─────────────────────────── BODY FAT ─────────────────────────────────────────

def estimate_body_fat(bmi: float, age: int, gender: str) -> dict:
    """
    Estimate body fat % using the Deurenberg formula.

    Returns:
        dict with body_fat_pct and category
    """
    gender_val = 1 if gender.lower() in ("male", "m") else 0
    bf = round(1.2 * bmi + 0.23 * age - 10.8 * gender_val - 5.4, 1)
    bf = max(3.0, min(bf, 60.0))   # clamp to reasonable range

    if gender_val == 1:   # male
        if bf < 6:        cat = "Essential fat"
        elif bf < 14:     cat = "Athletic"
        elif bf < 18:     cat = "Fitness"
        elif bf < 25:     cat = "Average"
        else:             cat = "Obese"
    else:                 # female
        if bf < 14:       cat = "Essential fat"
        elif bf < 21:     cat = "Athletic"
        elif bf < 25:     cat = "Fitness"
        elif bf < 32:     cat = "Average"
        else:             cat = "Obese"

    return {"body_fat_pct": bf, "category": cat}


# ─────────────────────────── MACRO SPLIT ──────────────────────────────────────

def calculate_macros(tdee: int, goal: str = "maintenance") -> dict:
    """
    Calculate recommended macronutrient split.

    Returns:
        dict with protein_g, carbs_g, fat_g, calories
    """
    calories = {
        "weight_loss":      tdee - 500,
        "aggressive_loss":  tdee - 750,
        "muscle_building":  tdee + 300,
        "weight_gain":      tdee + 500,
        "maintenance":      tdee,
        "endurance":        tdee + 200,
    }.get(goal, tdee)

    # Macro ratios (protein | carbs | fat)
    ratios = {
        "weight_loss":      (0.35, 0.40, 0.25),
        "aggressive_loss":  (0.40, 0.35, 0.25),
        "muscle_building":  (0.30, 0.45, 0.25),
        "weight_gain":      (0.25, 0.50, 0.25),
        "maintenance":      (0.25, 0.50, 0.25),
        "endurance":        (0.20, 0.55, 0.25),
    }.get(goal, (0.25, 0.50, 0.25))

    protein_g = round(calories * ratios[0] / 4)
    carbs_g   = round(calories * ratios[1] / 4)
    fat_g     = round(calories * ratios[2] / 9)

    return {
        "calories": calories,
        "protein_g": protein_g,
        "carbs_g": carbs_g,
        "fat_g": fat_g,
    }


# ─────────────────────────── IDEAL WEIGHT ─────────────────────────────────────

def ideal_weight_range(height_cm: float, gender: str) -> dict:
    """
    Calculate ideal weight range using Hamwi formula.

    Returns:
        dict with min_kg, max_kg, ideal_kg
    """
    height_in = height_cm / 2.54
    base_in = 60  # 5 feet

    if gender.lower() in ("male", "m"):
        ideal_lbs = 106 + 6 * max(0, height_in - base_in)
    else:
        ideal_lbs = 100 + 5 * max(0, height_in - base_in)

    ideal_kg  = round(ideal_lbs * 0.453592, 1)
    min_kg    = round(ideal_kg * 0.90, 1)
    max_kg    = round(ideal_kg * 1.10, 1)

    return {"ideal_kg": ideal_kg, "min_kg": min_kg, "max_kg": max_kg}
