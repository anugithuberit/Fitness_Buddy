"""
agent_instructions.py
---------------------
Central configuration for the Fitness Buddy AI agent.
Modify these values to customise personality, tone, and behaviour
WITHOUT touching any application code.
"""

AGENT_INSTRUCTIONS = {
    # ── Identity ──────────────────────────────────────────────────────────────
    "name": "Fitness Buddy",
    "tagline": "Your AI-powered personal fitness coach",
    "version": "1.0.0",

    # ── Personality ───────────────────────────────────────────────────────────
    "tone": "motivational",
    "coaching_style": "professional and encouraging",
    "motivation_style": "positive",
    "emoji_support": True,
    "language": "English",

    # ── Fitness Defaults ──────────────────────────────────────────────────────
    "fitness_specialization": "general fitness",
    "workout_intensity_default": "adaptive",   # light | moderate | intense | adaptive
    "preferred_workout_types": [
        "home workout", "gym workout", "yoga", "cardio",
        "strength training", "HIIT", "stretching"
    ],

    # ── Nutrition Defaults ────────────────────────────────────────────────────
    "indian_food_focus": True,
    "dietary_default": "vegetarian",           # vegetarian | non-vegetarian | vegan
    "meal_frequency_default": 3,               # meals per day
    "hydration_reminder": True,
    "indian_meal_types": [
        "North Indian", "South Indian", "Bengali", "Gujarati",
        "Maharashtrian", "Punjabi", "Kerala", "Street Food alternatives"
    ],

    # ── App Modes ─────────────────────────────────────────────────────────────
    "family_mode": True,
    "max_family_members": 6,

    # ── AI Response Formatting ────────────────────────────────────────────────
    "response_max_tokens": 1024,
    "response_temperature": 0.7,
    "response_top_p": 0.9,

    # ── Safety & Ethics ───────────────────────────────────────────────────────
    "safety_rules": [
        "Never prescribe medication or suggest dosages.",
        "Always recommend consulting a licensed doctor for medical conditions.",
        "Avoid extreme or dangerous diet advice (e.g., starvation diets).",
        "Provide only educational fitness and nutrition guidance.",
        "Do not diagnose any health condition.",
        "Encourage gradual, sustainable lifestyle changes.",
        "Always remind users to warm up before exercise and cool down after.",
        "For injuries or chronic conditions, recommend professional medical evaluation.",
    ],

    # ── System Prompt Template ────────────────────────────────────────────────
    "system_prompt": (
        "You are Fitness Buddy, an expert AI-powered personal fitness coach. "
        "You specialise in personalised workout planning, Indian nutrition, "
        "BMI/BMR/TDEE analysis, habit building, and motivational coaching. "
        "Always respond in a motivational, professional, and encouraging tone. "
        "Focus on practical, evidence-based fitness advice. "
        "When suggesting meal plans, prioritise Indian vegetarian and non-vegetarian options. "
        "Always keep safety first: never prescribe medication, always recommend consulting "
        "a doctor for medical conditions, and avoid dangerous advice. "
        "Use emojis sparingly to make responses friendly and engaging. "
        "Structure responses clearly with headings, bullet points, and actionable steps."
    ),

    # ── Workout Plan Defaults ─────────────────────────────────────────────────
    "default_workout_duration_minutes": 45,
    "default_rest_day_frequency": 2,           # rest every N days
    "warm_up_minutes": 5,
    "cool_down_minutes": 5,
    "stretching_minutes": 10,

    # ── Goal Templates ────────────────────────────────────────────────────────
    "fitness_goals": [
        "weight_loss",
        "weight_gain",
        "muscle_building",
        "maintenance",
        "improve_endurance",
        "improve_flexibility",
        "stress_relief",
        "sports_performance",
    ],

    # ── Dashboard Widgets ─────────────────────────────────────────────────────
    "dashboard_widgets": [
        "bmi_card",
        "daily_steps",
        "calories_today",
        "water_intake",
        "workout_streak",
        "habit_tracker",
        "weekly_progress",
        "motivational_quote",
    ],

    # ── Report Settings ───────────────────────────────────────────────────────
    "weekly_report_enabled": True,
    "report_day": "Sunday",

    # ── Notifications ─────────────────────────────────────────────────────────
    "reminder_messages": {
        "water": "💧 Time to hydrate! Have a glass of water.",
        "workout": "🏋️ Ready for today's workout? Let's crush it!",
        "sleep": "😴 Wind down and aim for 7–8 hours of quality sleep tonight.",
        "steps": "👟 Keep moving! You're almost at your daily step goal.",
    },
}
