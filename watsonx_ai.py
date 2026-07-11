"""
watsonx_ai.py
-------------
IBM watsonx.ai integration using the ibm-watsonx-ai SDK.
Provides a thin wrapper around the Granite model for all AI features.
"""

import os
import logging
import certifi
from typing import Optional

from dotenv import load_dotenv
from ibm_watsonx_ai import Credentials
from ibm_watsonx_ai.foundation_models import ModelInference
from ibm_watsonx_ai.metanames import GenTextParamsMetaNames as GenParams

from agent_instructions import AGENT_INSTRUCTIONS

load_dotenv()
logger = logging.getLogger(__name__)

# Fix SSL certificate resolution on Windows
os.environ.setdefault("REQUESTS_CA_BUNDLE", certifi.where())
os.environ.setdefault("SSL_CERT_FILE", certifi.where())


def _get_credentials() -> Credentials:
    """Build IBM Credentials from environment variables."""
    api_key = os.getenv("IBM_API_KEY")
    url = os.getenv("IBM_WATSONX_URL", "https://us-south.ml.cloud.ibm.com")
    if not api_key:
        raise EnvironmentError("IBM_API_KEY is not set in environment variables.")
    return Credentials(url=url, api_key=api_key)


def _get_model() -> ModelInference:
    """Instantiate the Granite ModelInference client."""
    project_id = os.getenv("IBM_PROJECT_ID")
    model_id = os.getenv("GRANITE_MODEL_ID", "ibm/granite-3-8b-instruct")
    if not project_id:
        raise EnvironmentError("IBM_PROJECT_ID is not set in environment variables.")

    params = {
        GenParams.DECODING_METHOD: "greedy",
        GenParams.MAX_NEW_TOKENS: AGENT_INSTRUCTIONS["response_max_tokens"],
        GenParams.TEMPERATURE: AGENT_INSTRUCTIONS["response_temperature"],
        GenParams.TOP_P: AGENT_INSTRUCTIONS["response_top_p"],
        GenParams.REPETITION_PENALTY: 1.1,
        GenParams.STOP_SEQUENCES: ["<|endoftext|>"],
    }

    return ModelInference(
        model_id=model_id,
        credentials=_get_credentials(),
        project_id=project_id,
        params=params,
    )


def _build_prompt(user_message: str, context: Optional[str] = None) -> str:
    """Wrap user message with system prompt and optional context."""
    system = AGENT_INSTRUCTIONS["system_prompt"]
    parts = [f"<|system|>\n{system}\n"]
    if context:
        parts.append(f"<|context|>\n{context}\n")
    parts.append(f"<|user|>\n{user_message}\n<|assistant|>\n")
    return "".join(parts)


def generate_response(user_message: str, context: Optional[str] = None) -> str:
    """
    Generate a general AI response for the chat interface.

    Args:
        user_message: The user's input text.
        context: Optional additional context (profile info, history, etc.).

    Returns:
        AI-generated text response.
    """
    try:
        model = _get_model()
        prompt = _build_prompt(user_message, context)
        result = model.generate_text(prompt=prompt)
        return result.strip() if result else "I'm sorry, I couldn't generate a response. Please try again."
    except Exception as exc:
        logger.error("watsonx generate_response error: %s", exc, exc_info=True)
        return f"⚠️ AI service temporarily unavailable. Please check your credentials and try again. ({type(exc).__name__}: {exc})"


def generate_workout_plan(profile: dict) -> str:
    """
    Generate a personalised workout plan based on user profile.

    Args:
        profile: Dict with keys: name, age, gender, weight_kg, height_cm,
                 fitness_goal, fitness_level, workout_type, days_per_week.

    Returns:
        Formatted workout plan as text.
    """
    prompt_text = f"""
Create a detailed, personalised {profile.get('days_per_week', 5)}-day/week workout plan for:

- Name: {profile.get('name', 'User')}
- Age: {profile.get('age', 25)} years
- Gender: {profile.get('gender', 'Not specified')}
- Weight: {profile.get('weight_kg', 70)} kg
- Height: {profile.get('height_cm', 170)} cm
- Fitness Goal: {profile.get('fitness_goal', 'General fitness')}
- Current Fitness Level: {profile.get('fitness_level', 'Beginner')}
- Preferred Workout Type: {profile.get('workout_type', 'Home workout')}

Please include:
1. Weekly schedule with specific days
2. Each exercise with sets, reps, and rest time
3. Warm-up and cool-down routines (5–10 minutes each)
4. Stretching recommendations
5. Progressive overload tips
6. Recovery advice and rest days
7. Safety reminders

Format the plan clearly with headings for each day.
"""
    return generate_response(prompt_text)


def generate_meal_plan(profile: dict) -> str:
    """
    Generate a personalised Indian meal plan.

    Args:
        profile: Dict with keys: name, age, gender, weight_kg, height_cm,
                 tdee, dietary_preference, fitness_goal, allergies.

    Returns:
        Formatted daily/weekly Indian meal plan as text.
    """
    prompt_text = f"""
Create a detailed daily Indian meal plan for:

- Name: {profile.get('name', 'User')}
- Dietary Preference: {profile.get('dietary_preference', 'Vegetarian')}
- Daily Calorie Target (TDEE): {profile.get('tdee', 2000)} kcal
- Fitness Goal: {profile.get('fitness_goal', 'Maintain weight')}
- Weight: {profile.get('weight_kg', 70)} kg
- Allergies / Restrictions: {profile.get('allergies', 'None')}

Please include:
1. Breakfast, Mid-Morning Snack, Lunch, Evening Snack, Dinner
2. Traditional Indian recipes for each meal
3. Approximate calories and macros (protein, carbs, fat) per meal
4. Total daily nutrition summary
5. Hydration recommendations
6. Grocery shopping tips
7. Meal prep suggestions

Use authentic Indian food names and include both vegetarian and the user's preference.
"""
    return generate_response(prompt_text)


def generate_motivational_quote(name: str = "Champion", goal: str = "fitness") -> str:
    """Generate a short motivational fitness quote."""
    prompt_text = (
        f"Generate one short, powerful motivational fitness quote for {name} "
        f"who is working towards {goal}. "
        "Make it personal, energetic, and inspiring. Include one relevant emoji. "
        "Keep it under 2 sentences."
    )
    return generate_response(prompt_text)


def generate_weekly_report(data: dict) -> str:
    """
    Generate a weekly fitness progress report.

    Args:
        data: Dict containing weekly_workouts, avg_calories, avg_water_litres,
              weight_change_kg, habits_completed, steps_total, notes.

    Returns:
        Formatted weekly report as text.
    """
    prompt_text = f"""
Generate a detailed weekly fitness progress report based on this data:

- Workouts completed: {data.get('weekly_workouts', 0)} / {data.get('target_workouts', 5)}
- Average daily calories: {data.get('avg_calories', 0)} kcal
- Average water intake: {data.get('avg_water_litres', 0)} L/day
- Weight change: {data.get('weight_change_kg', 0)} kg
- Habits completed: {data.get('habits_completed', 0)}%
- Total steps this week: {data.get('steps_total', 0)}
- Personal notes: {data.get('notes', 'None')}

Please provide:
1. Performance summary (what went well)
2. Areas for improvement
3. Specific recommendations for next week
4. Encouragement and motivation
5. One actionable goal for the coming week

Be positive, constructive, and motivating.
"""
    return generate_response(prompt_text)


def generate_exercise_recommendations(condition: str, equipment: str = "none") -> str:
    """Generate exercise recommendations based on condition and available equipment."""
    prompt_text = (
        f"Suggest 5–8 safe and effective exercises for someone with: {condition}. "
        f"Available equipment: {equipment}. "
        "For each exercise provide: name, how to perform it, sets/reps, benefits, and modifications. "
        "Include warm-up and safety precautions."
    )
    return generate_response(prompt_text)


def generate_recovery_plan(soreness_areas: str, intensity: str = "moderate") -> str:
    """Generate a recovery and stretching plan."""
    prompt_text = (
        f"Create a recovery plan for muscle soreness in: {soreness_areas}. "
        f"Previous workout intensity: {intensity}. "
        "Include: foam rolling techniques, stretching routine (hold times), "
        "heat/ice recommendations, nutrition for recovery, sleep tips, "
        "and when to return to training."
    )
    return generate_response(prompt_text)
