"""
app.py
------
Fitness Buddy — Flask application factory and entry point.
"""

import os
import logging
from datetime import timedelta

from flask import Flask, render_template, session
from dotenv import load_dotenv

load_dotenv()


def create_app() -> Flask:
    """Application factory."""
    app = Flask(__name__)

    # ── Configuration ──────────────────────────────────────────────────────────
    app.secret_key = os.getenv("FLASK_SECRET_KEY", "dev-secret-key-change-in-production")
    app.config["SESSION_PERMANENT"]   = True
    app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(days=30)
    app.config["SESSION_TYPE"]        = "filesystem"
    app.config["JSON_SORT_KEYS"]      = False
    app.config["MAX_CONTENT_LENGTH"]  = 1 * 1024 * 1024  # 1 MB max upload

    # ── Logging ────────────────────────────────────────────────────────────────
    log_level = os.getenv("LOG_LEVEL", "INFO").upper()
    logging.basicConfig(
        level=getattr(logging, log_level, logging.INFO),
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )
    logger = logging.getLogger(__name__)
    logger.info("Starting Fitness Buddy application…")

    # ── Register Blueprints ────────────────────────────────────────────────────
    from routes.pages import pages_bp
    from routes.api   import api_bp

    app.register_blueprint(pages_bp)
    app.register_blueprint(api_bp)

    # ── Error Handlers ─────────────────────────────────────────────────────────
    @app.errorhandler(404)
    def not_found(e):
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def server_error(e):
        logger.error("500 error: %s", e)
        return render_template("errors/500.html"), 500

    # ── Context Processors ────────────────────────────────────────────────────
    @app.context_processor
    def inject_globals():
        from utils.helpers import get_greeting, today_iso
        return {
            "app_name":    "Fitness Buddy",
            "greeting":    get_greeting(),
            "today":       today_iso(),
            "profile":     session.get("profile", {}),
            "nav_items": [
                {"url": "pages.home",        "label": "Home",        "icon": "house"},
                {"url": "pages.dashboard",   "label": "Dashboard",   "icon": "grid"},
                {"url": "pages.chat",        "label": "AI Coach",    "icon": "robot"},
                {"url": "pages.workout",     "label": "Workout",     "icon": "lightning"},
                {"url": "pages.meal",        "label": "Meal Plan",   "icon": "cup-hot"},
                {"url": "pages.calculators", "label": "Calculators", "icon": "calculator"},
                {"url": "pages.progress",    "label": "Progress",    "icon": "graph-up"},
                {"url": "pages.habits",      "label": "Habits",      "icon": "check2-circle"},
                {"url": "pages.family",      "label": "Family",      "icon": "people"},
                {"url": "pages.settings",    "label": "Settings",    "icon": "gear"},
            ],
        }

    return app


# ── Entry Point ────────────────────────────────────────────────────────────────

app = create_app()

if __name__ == "__main__":
    port  = int(os.getenv("FLASK_PORT", 5000))
    debug = os.getenv("FLASK_DEBUG", "False").lower() == "true"
    app.run(host="0.0.0.0", port=port, debug=debug)
