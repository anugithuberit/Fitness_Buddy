"""
routes/api.py
-------------
REST API endpoints for all AI-powered features.
"""

import logging
from flask import Blueprint, request, jsonify, session
from datetime import datetime

import watsonx_ai as ai
from utils.validators import (
    validate_profile_data,
    validate_chat_message,
    validate_progress_entry,
    validate_habit_data,
)
from utils.calculators import (
    calculate_bmi,
    calculate_bmr,
    calculate_tdee,
    calculate_water_intake,
    estimate_body_fat,
    calculate_macros,
    ideal_weight_range,
)
from utils.helpers import generate_id, today_iso, get_progress_summary
from models.habit import DEFAULT_HABITS

logger = logging.getLogger(__name__)
api_bp = Blueprint("api", __name__, url_prefix="/api")


def _ok(data: dict, status: int = 200):
    return jsonify({"status": "success", **data}), status


def _err(message: str, status: int = 400):
    return jsonify({"status": "error", "message": message}), status


# ─────────────────────────── Profile ──────────────────────────────────────────

@api_bp.route("/profile", methods=["POST"])
def save_profile():
    data = request.get_json(force=True) or {}
    valid, msg = validate_profile_data(data)
    if not valid:
        return _err(msg)

    profile = {
        "id":                  generate_id("u"),
        "name":                data.get("name", "").strip(),
        "age":                 int(data.get("age", 25)),
        "gender":              data.get("gender", "male").lower(),
        "weight_kg":           float(data.get("weight_kg", 70)),
        "height_cm":           float(data.get("height_cm", 170)),
        "fitness_goal":        data.get("fitness_goal", "maintenance"),
        "fitness_level":       data.get("fitness_level", "beginner"),
        "workout_type":        data.get("workout_type", "home workout"),
        "days_per_week":       int(data.get("days_per_week", 4)),
        "dietary_preference":  data.get("dietary_preference", "vegetarian"),
        "allergies":           data.get("allergies", "none"),
        "target_weight_kg":    data.get("target_weight_kg"),
        "daily_steps_goal":    int(data.get("daily_steps_goal", 8000)),
        "water_goal_litres":   float(data.get("water_goal_litres", 2.5)),
        "sleep_goal_hours":    float(data.get("sleep_goal_hours", 8.0)),
    }

    # Auto-calculate health metrics
    bmi_data  = calculate_bmi(profile["weight_kg"], profile["height_cm"])
    bmr_val   = calculate_bmr(profile["weight_kg"], profile["height_cm"], profile["age"], profile["gender"])
    tdee_data = calculate_tdee(bmr_val, data.get("activity_level", "moderate"))
    bf_data   = estimate_body_fat(bmi_data["bmi"], profile["age"], profile["gender"])

    profile["bmi"]          = bmi_data["bmi"]
    profile["bmi_category"] = bmi_data["category"]
    profile["bmr"]          = bmr_val
    profile["tdee"]         = tdee_data["tdee"]
    profile["body_fat_pct"] = bf_data["body_fat_pct"]

    session["profile"] = profile
    if not session.get("habits"):
        session["habits"] = list(DEFAULT_HABITS)

    return _ok({"profile": profile, "bmi": bmi_data, "tdee": tdee_data})


@api_bp.route("/profile", methods=["GET"])
def get_profile():
    profile = session.get("profile")
    if not profile:
        return _err("No profile found.", 404)
    return _ok({"profile": profile})


# ─────────────────────────── Chat ─────────────────────────────────────────────

@api_bp.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(force=True) or {}
    valid, msg = validate_chat_message(data)
    if not valid:
        return _err(msg)

    user_message = data["message"].strip()
    profile = session.get("profile", {})

    # Build context from profile
    context = ""
    if profile:
        context = (
            f"User Profile: {profile.get('name')}, Age: {profile.get('age')}, "
            f"Gender: {profile.get('gender')}, Weight: {profile.get('weight_kg')} kg, "
            f"Height: {profile.get('height_cm')} cm, "
            f"Goal: {profile.get('fitness_goal')}, Level: {profile.get('fitness_level')}, "
            f"Diet: {profile.get('dietary_preference')}."
        )

    response_text = ai.generate_response(user_message, context=context or None)

    # Persist chat history (last 20 messages)
    history = session.get("chat_history", [])
    history.append({"role": "user",      "content": user_message,  "ts": today_iso()})
    history.append({"role": "assistant", "content": response_text, "ts": today_iso()})
    session["chat_history"] = history[-40:]

    return _ok({"response": response_text})


@api_bp.route("/chat/clear", methods=["POST"])
def clear_chat():
    session["chat_history"] = []
    return _ok({"message": "Chat history cleared."})


# ─────────────────────────── Workout Plan ─────────────────────────────────────

@api_bp.route("/workout-plan", methods=["POST"])
def workout_plan():
    data    = request.get_json(force=True) or {}
    profile = {**session.get("profile", {}), **data}

    if not profile.get("name"):
        return _err("Please complete your profile first.")

    plan = ai.generate_workout_plan(profile)
    session["workout_plan"] = plan

    return _ok({"plan": plan})


# ─────────────────────────── Meal Plan ────────────────────────────────────────

@api_bp.route("/meal-plan", methods=["POST"])
def meal_plan():
    data    = request.get_json(force=True) or {}
    profile = {**session.get("profile", {}), **data}

    if not profile.get("name"):
        return _err("Please complete your profile first.")

    plan = ai.generate_meal_plan(profile)
    session["meal_plan"] = plan

    return _ok({"plan": plan})


# ─────────────────────────── Calculators ──────────────────────────────────────

@api_bp.route("/bmi", methods=["POST"])
def bmi():
    data   = request.get_json(force=True) or {}
    weight = float(data.get("weight_kg", 0))
    height = float(data.get("height_cm", 0))
    age    = int(data.get("age", 25))
    gender = data.get("gender", "male")

    if not weight or not height:
        return _err("Weight and height are required.")

    bmi_data = calculate_bmi(weight, height)
    bf_data  = estimate_body_fat(bmi_data["bmi"], age, gender)
    iw_data  = ideal_weight_range(height, gender)

    result = {**bmi_data, **bf_data, **iw_data}
    calc_results = session.get("calc_results", {})
    calc_results["bmi"] = result
    session["calc_results"] = calc_results

    return _ok(result)


@api_bp.route("/bmr", methods=["POST"])
def bmr():
    data   = request.get_json(force=True) or {}
    weight = float(data.get("weight_kg", 0))
    height = float(data.get("height_cm", 0))
    age    = int(data.get("age", 25))
    gender = data.get("gender", "male")

    if not weight or not height:
        return _err("Weight and height are required.")

    bmr_val = calculate_bmr(weight, height, age, gender)
    result  = {"bmr": bmr_val, "weight_kg": weight, "height_cm": height, "age": age, "gender": gender}

    calc_results = session.get("calc_results", {})
    calc_results["bmr"] = result
    session["calc_results"] = calc_results

    return _ok(result)


@api_bp.route("/tdee", methods=["POST"])
def tdee():
    data           = request.get_json(force=True) or {}
    weight         = float(data.get("weight_kg", 0))
    height         = float(data.get("height_cm", 0))
    age            = int(data.get("age", 25))
    gender         = data.get("gender", "male")
    activity_level = data.get("activity_level", "moderate")
    goal           = data.get("goal", "maintenance")

    if not weight or not height:
        return _err("Weight and height are required.")

    bmr_val  = calculate_bmr(weight, height, age, gender)
    tdee_out = calculate_tdee(bmr_val, activity_level)
    macros   = calculate_macros(tdee_out["tdee"], goal)

    result = {**tdee_out, "bmr": bmr_val, "macros": macros}

    calc_results = session.get("calc_results", {})
    calc_results["tdee"] = result
    session["calc_results"] = calc_results

    return _ok(result)


@api_bp.route("/water", methods=["POST"])
def water():
    data           = request.get_json(force=True) or {}
    weight         = float(data.get("weight_kg", 0))
    activity_level = data.get("activity_level", "moderate")
    climate        = data.get("climate", "temperate")

    if not weight:
        return _err("Weight is required.")

    result = calculate_water_intake(weight, activity_level, climate)

    calc_results = session.get("calc_results", {})
    calc_results["water"] = result
    session["calc_results"] = calc_results

    return _ok(result)


# ─────────────────────────── Habits ───────────────────────────────────────────

@api_bp.route("/habits", methods=["GET"])
def get_habits():
    habits = session.get("habits", list(DEFAULT_HABITS))
    return _ok({"habits": habits})


@api_bp.route("/habits", methods=["POST"])
def add_habit():
    data  = request.get_json(force=True) or {}
    valid, msg = validate_habit_data(data)
    if not valid:
        return _err(msg)

    habits = session.get("habits", list(DEFAULT_HABITS))
    new_habit = {
        "id":              generate_id("h"),
        "name":            data["name"].strip(),
        "icon":            data.get("icon", "check-circle"),
        "category":        data.get("category", "custom"),
        "target_per_week": int(data.get("target_per_week", 7)),
        "completed_dates": [],
        "streak":          0,
        "best_streak":     0,
        "color":           data.get("color", "#3b82d4"),
    }
    habits.append(new_habit)
    session["habits"] = habits
    return _ok({"habit": new_habit}, 201)


@api_bp.route("/habits/<habit_id>/toggle", methods=["POST"])
def toggle_habit(habit_id):
    habits = session.get("habits", [])
    today  = today_iso()

    for habit in habits:
        if habit["id"] == habit_id:
            if today in habit["completed_dates"]:
                habit["completed_dates"].remove(today)
            else:
                habit["completed_dates"].append(today)
            session["habits"] = habits
            return _ok({"habit": habit})

    return _err("Habit not found.", 404)


@api_bp.route("/habits/<habit_id>", methods=["DELETE"])
def delete_habit(habit_id):
    habits = session.get("habits", [])
    habits = [h for h in habits if h["id"] != habit_id]
    session["habits"] = habits
    return _ok({"message": "Habit deleted."})


# ─────────────────────────── Progress ─────────────────────────────────────────

@api_bp.route("/progress", methods=["GET"])
def get_progress():
    entries = session.get("progress", [])
    summary = get_progress_summary(entries[-7:]) if entries else {}
    return _ok({"entries": entries, "summary": summary})


@api_bp.route("/progress", methods=["POST"])
def add_progress():
    data  = request.get_json(force=True) or {}
    valid, msg = validate_progress_entry(data)
    if not valid:
        return _err(msg)

    entry = {
        "id":                generate_id("p"),
        "date":              data.get("date", today_iso()),
        "weight_kg":         float(data.get("weight_kg", 0)),
        "body_fat_pct":      float(data.get("body_fat_pct", 0)),
        "chest_cm":          float(data.get("chest_cm", 0)),
        "waist_cm":          float(data.get("waist_cm", 0)),
        "hips_cm":           float(data.get("hips_cm", 0)),
        "bicep_cm":          float(data.get("bicep_cm", 0)),
        "thigh_cm":          float(data.get("thigh_cm", 0)),
        "steps":             int(data.get("steps", 0)),
        "calories_burned":   int(data.get("calories_burned", 0)),
        "calories_consumed": int(data.get("calories_consumed", 0)),
        "water_litres":      float(data.get("water_litres", 0)),
        "sleep_hours":       float(data.get("sleep_hours", 0)),
        "workout_done":      bool(data.get("workout_done", False)),
        "mood":              data.get("mood", "neutral"),
        "notes":             data.get("notes", ""),
    }

    entries = session.get("progress", [])
    # Replace entry for same date if exists
    entries = [e for e in entries if e.get("date") != entry["date"]]
    entries.append(entry)
    entries.sort(key=lambda e: e["date"])
    session["progress"] = entries

    return _ok({"entry": entry}, 201)


# ─────────────────────────── Dashboard ────────────────────────────────────────

@api_bp.route("/dashboard", methods=["GET"])
def dashboard_data():
    profile  = session.get("profile", {})
    habits   = session.get("habits", list(DEFAULT_HABITS))
    progress = session.get("progress", [])
    today    = today_iso()

    today_entry  = next((e for e in progress if e.get("date") == today), {})
    week_entries = progress[-7:] if progress else []
    summary      = get_progress_summary(week_entries)

    today_habits  = [h for h in habits if today in h.get("completed_dates", [])]
    habit_pct     = round(len(today_habits) / max(len(habits), 1) * 100)

    return _ok({
        "profile":      profile,
        "today_entry":  today_entry,
        "summary":      summary,
        "habit_pct":    habit_pct,
        "habits_done":  len(today_habits),
        "habits_total": len(habits),
    })


# ─────────────────────────── Family ───────────────────────────────────────────

@api_bp.route("/family", methods=["GET"])
def get_family():
    family = session.get("family", [])
    return _ok({"family": family})


@api_bp.route("/family", methods=["POST"])
def add_family_member():
    data  = request.get_json(force=True) or {}
    valid, msg = validate_profile_data(data)
    if not valid:
        return _err(msg)

    family = session.get("family", [])
    if len(family) >= 6:
        return _err("Maximum 6 family members allowed.")

    member = {
        "id":                 generate_id("fm"),
        "name":               data.get("name", "").strip(),
        "age":                int(data.get("age", 25)),
        "gender":             data.get("gender", "male").lower(),
        "weight_kg":          float(data.get("weight_kg", 70)),
        "height_cm":          float(data.get("height_cm", 170)),
        "fitness_goal":       data.get("fitness_goal", "maintenance"),
        "fitness_level":      data.get("fitness_level", "beginner"),
        "dietary_preference": data.get("dietary_preference", "vegetarian"),
        "relationship":       data.get("relationship", "other"),
    }

    bmi_data = calculate_bmi(member["weight_kg"], member["height_cm"])
    member["bmi"]          = bmi_data["bmi"]
    member["bmi_category"] = bmi_data["category"]

    family.append(member)
    session["family"] = family

    return _ok({"member": member}, 201)


@api_bp.route("/family/<member_id>", methods=["DELETE"])
def delete_family_member(member_id):
    family = session.get("family", [])
    family = [m for m in family if m["id"] != member_id]
    session["family"] = family
    return _ok({"message": "Family member removed."})


# ─────────────────────────── Motivational Quote ────────────────────────────────

@api_bp.route("/quote", methods=["GET"])
def get_quote():
    profile = session.get("profile", {})
    name    = profile.get("name", "Champion")
    goal    = profile.get("fitness_goal", "fitness")
    quote   = ai.generate_motivational_quote(name, goal)
    return _ok({"quote": quote})


# ─────────────────────────── Weekly Report ─────────────────────────────────────

@api_bp.route("/weekly-report", methods=["GET"])
def weekly_report():
    progress = session.get("progress", [])
    summary  = get_progress_summary(progress[-7:]) if progress else {}

    report_data = {
        "weekly_workouts":   summary.get("workouts_done", 0),
        "target_workouts":   5,
        "avg_calories":      summary.get("avg_calories", 0),
        "avg_water_litres":  summary.get("avg_water", 0),
        "steps_total":       summary.get("total_steps", 0),
        "habits_completed":  0,
        "weight_change_kg":  0,
        "notes":             "",
    }

    entries = progress[-7:]
    if len(entries) >= 2:
        report_data["weight_change_kg"] = round(
            entries[-1].get("weight_kg", 0) - entries[0].get("weight_kg", 0), 1
        )

    habits   = session.get("habits", [])
    from utils.helpers import last_n_days
    recent   = set(last_n_days(7))
    done_all = sum(1 for h in habits for d in h.get("completed_dates", []) if d in recent)
    total    = max(len(habits) * 7, 1)
    report_data["habits_completed"] = round(done_all / total * 100)

    report = ai.generate_weekly_report(report_data)
    return _ok({"report": report})
