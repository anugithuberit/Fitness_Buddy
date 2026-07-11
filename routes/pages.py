"""
routes/pages.py
---------------
HTML page routes (non-API views).
"""

from flask import Blueprint, render_template, session, redirect, url_for
from utils.helpers import get_greeting, today_iso, get_progress_summary
from models.habit import DEFAULT_HABITS

pages_bp = Blueprint("pages", __name__)


def _get_profile():
    return session.get("profile", {})


def _get_habits():
    return session.get("habits", list(DEFAULT_HABITS))


def _get_progress():
    return session.get("progress", [])


@pages_bp.route("/")
def home():
    profile = _get_profile()
    greeting = get_greeting()
    return render_template("home.html", profile=profile, greeting=greeting)


@pages_bp.route("/dashboard")
def dashboard():
    profile = _get_profile()
    if not profile:
        return redirect(url_for("pages.home"))

    progress  = _get_progress()
    habits    = _get_habits()
    summary   = get_progress_summary(progress[-7:]) if progress else {}
    today     = today_iso()
    greeting  = get_greeting()

    # Today's progress entry
    today_entry = next((e for e in progress if e.get("date") == today), {})

    return render_template(
        "dashboard.html",
        profile=profile,
        habits=habits,
        summary=summary,
        today_entry=today_entry,
        greeting=greeting,
        today=today,
    )


@pages_bp.route("/chat")
def chat():
    profile = _get_profile()
    chat_history = session.get("chat_history", [])
    return render_template("chat.html", profile=profile, chat_history=chat_history)


@pages_bp.route("/workout")
def workout():
    profile = _get_profile()
    saved_plan = session.get("workout_plan", "")
    return render_template("workout.html", profile=profile, saved_plan=saved_plan)


@pages_bp.route("/meal")
def meal():
    profile = _get_profile()
    saved_plan = session.get("meal_plan", "")
    return render_template("meal.html", profile=profile, saved_plan=saved_plan)


@pages_bp.route("/calculators")
def calculators():
    profile = _get_profile()
    calc_results = session.get("calc_results", {})
    return render_template("calculators.html", profile=profile, calc_results=calc_results)


@pages_bp.route("/progress")
def progress():
    profile  = _get_profile()
    entries  = _get_progress()
    summary  = get_progress_summary(entries[-7:]) if entries else {}
    return render_template("progress.html", profile=profile, entries=entries, summary=summary)


@pages_bp.route("/habits")
def habits():
    profile = _get_profile()
    habits  = _get_habits()
    today   = today_iso()
    return render_template("habits.html", profile=profile, habits=habits, today=today)


@pages_bp.route("/family")
def family():
    family_members = session.get("family", [])
    return render_template("family.html", family_members=family_members)


@pages_bp.route("/settings")
def settings():
    profile = _get_profile()
    return render_template("settings.html", profile=profile)


@pages_bp.route("/about")
def about():
    return render_template("about.html")
