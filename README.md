# Fitness Buddy 🏋️

**An AI-powered personal fitness and nutrition coach built on IBM Granite and IBM watsonx.ai.**

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.0-green.svg)](https://flask.palletsprojects.com)
[![IBM Granite](https://img.shields.io/badge/IBM%20Granite-AI-0043CE.svg)](https://www.ibm.com/granite)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple.svg)](https://getbootstrap.com)

---

## Features

| Feature | Description |
|---------|-------------|
| 🤖 **AI Coach Chat** | IBM Granite–powered conversational fitness coach |
| 🏋️ **Workout Planner** | Personalised workout plans (home, gym, yoga, cardio, HIIT) |
| 🥗 **Indian Meal Planner** | Authentic Indian vegetarian/non-vegetarian meal plans |
| 📊 **BMI Calculator** | BMI + body fat estimation + ideal weight range |
| 🔥 **BMR Calculator** | Mifflin-St Jeor basal metabolic rate |
| ⚡ **TDEE Calculator** | Total daily energy expenditure + macro split |
| 💧 **Water Calculator** | Daily hydration needs based on weight and climate |
| 📈 **Progress Tracker** | Log weight, steps, sleep, calories, mood |
| ✅ **Habit Tracker** | Daily habit check-ins with streaks |
| 👨‍👩‍👧 **Family Profiles** | Up to 6 family member profiles |
| 📋 **Weekly AI Reports** | AI-generated weekly progress summaries |
| 🌙 **Dark Mode** | Persistent light/dark theme toggle |

---

## Project Structure

```
fitness_buddy/
├── app.py                    # Flask application factory
├── watsonx_ai.py             # IBM watsonx.ai / Granite integration
├── agent_instructions.py     # AI agent configuration (no code changes needed)
├── requirements.txt
├── .env.example
├── Procfile                  # Gunicorn entry point
├── Dockerfile
├── manifest.yml              # IBM Cloud Foundry
├── routes/
│   ├── pages.py              # HTML page routes
│   └── api.py                # REST API endpoints
├── models/
│   ├── profile.py            # User profile dataclass
│   ├── habit.py              # Habit model + defaults
│   └── progress.py           # Progress entry model
├── utils/
│   ├── calculators.py        # BMI, BMR, TDEE, water, macros
│   ├── validators.py         # Input validation helpers
│   └── helpers.py            # General utilities
├── templates/
│   ├── base.html             # Base layout (navbar, footer, dark mode)
│   ├── home.html             # Landing page
│   ├── dashboard.html        # Daily fitness dashboard
│   ├── chat.html             # AI coach chat interface
│   ├── workout.html          # Workout plan generator
│   ├── meal.html             # Indian meal plan generator
│   ├── calculators.html      # All health calculators
│   ├── progress.html         # Progress tracker
│   ├── habits.html           # Habit tracker
│   ├── family.html           # Family profiles
│   ├── settings.html         # User settings
│   ├── about.html            # About page
│   ├── partials/
│   │   └── profile_modal.html
│   └── errors/
│       ├── 404.html
│       └── 500.html
└── static/
    ├── css/style.css
    └── js/app.js
```

---

## REST API Reference

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/profile` | Save/update user profile |
| `GET`  | `/api/profile` | Get current profile |
| `POST` | `/api/chat` | Send message to AI coach |
| `POST` | `/api/chat/clear` | Clear chat history |
| `POST` | `/api/workout-plan` | Generate workout plan |
| `POST` | `/api/meal-plan` | Generate Indian meal plan |
| `POST` | `/api/bmi` | Calculate BMI + body fat |
| `POST` | `/api/bmr` | Calculate BMR |
| `POST` | `/api/tdee` | Calculate TDEE + macros |
| `POST` | `/api/water` | Calculate water intake |
| `GET`  | `/api/habits` | Get all habits |
| `POST` | `/api/habits` | Add a habit |
| `POST` | `/api/habits/<id>/toggle` | Toggle habit for today |
| `DELETE` | `/api/habits/<id>` | Delete a habit |
| `GET`  | `/api/progress` | Get all progress entries |
| `POST` | `/api/progress` | Log today's progress |
| `GET`  | `/api/dashboard` | Dashboard summary data |
| `GET`  | `/api/family` | Get family members |
| `POST` | `/api/family` | Add family member |
| `DELETE` | `/api/family/<id>` | Remove family member |
| `GET`  | `/api/quote` | Get AI motivational quote |
| `GET`  | `/api/weekly-report` | Get AI weekly report |

---

## Quick Start (Local Development)

### 1. Clone the repository

```bash
git clone https://github.com/your-username/fitness-buddy.git
cd fitness-buddy
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
cp .env.example .env
```

Edit `.env` with your actual credentials:

```env
IBM_API_KEY=your_actual_ibm_cloud_api_key
IBM_PROJECT_ID=your_actual_watsonx_project_id
IBM_WATSONX_URL=https://us-south.ml.cloud.ibm.com
GRANITE_MODEL_ID=ibm/granite-13b-instruct-v2
FLASK_SECRET_KEY=your-random-secret-key-min-32-chars
```

### 5. Run the application

```bash
python app.py
```

Visit **http://localhost:5000** in your browser.

---

## Getting IBM Credentials

### IBM Cloud API Key
1. Log in to [IBM Cloud](https://cloud.ibm.com)
2. Go to **Manage → Access (IAM) → API keys**
3. Click **Create an IBM Cloud API key**
4. Copy the key value to `IBM_API_KEY`

### watsonx.ai Project ID
1. Open [IBM watsonx.ai](https://dataplatform.cloud.ibm.com/wx/)
2. Create a new project or open an existing one
3. Go to **Manage → General** tab
4. Copy the **Project ID** to `IBM_PROJECT_ID`

### Granite Model ID
- Default: `ibm/granite-13b-instruct-v2`
- Alternatives: `ibm/granite-7b-lab`, `ibm/granite-20b-multilingual`
- Verify available models in your watsonx.ai console

---

## Deployment

### Docker

```bash
# Build
docker build -t fitness-buddy .

# Run
docker run -p 5000:5000 \
  -e IBM_API_KEY=your_key \
  -e IBM_PROJECT_ID=your_project_id \
  -e IBM_WATSONX_URL=https://us-south.ml.cloud.ibm.com \
  -e GRANITE_MODEL_ID=ibm/granite-13b-instruct-v2 \
  -e FLASK_SECRET_KEY=your_secret \
  fitness-buddy
```

### IBM Cloud Code Engine

```bash
# Login
ibmcloud login --apikey YOUR_API_KEY
ibmcloud ce project create --name fitness-buddy-project
ibmcloud ce project select --name fitness-buddy-project

# Deploy from image
ibmcloud ce application create \
  --name fitness-buddy \
  --image us.icr.io/your-namespace/fitness-buddy:latest \
  --env IBM_API_KEY=your_key \
  --env IBM_PROJECT_ID=your_project \
  --env FLASK_SECRET_KEY=your_secret \
  --port 5000 \
  --min-scale 1
```

### IBM Cloud Foundry

```bash
# Login
ibmcloud login --apikey YOUR_API_KEY
ibmcloud target --cf

# Set environment variables
ibmcloud cf set-env fitness-buddy IBM_API_KEY your_key
ibmcloud cf set-env fitness-buddy IBM_PROJECT_ID your_project_id
ibmcloud cf set-env fitness-buddy FLASK_SECRET_KEY your_secret

# Push application
ibmcloud cf push
```

---

## Customising the AI Agent

Edit [`agent_instructions.py`](agent_instructions.py) to customise the AI's behaviour **without touching any code**:

```python
AGENT_INSTRUCTIONS = {
    "name":                      "Fitness Buddy",
    "tone":                      "motivational",
    "coaching_style":            "professional and encouraging",
    "indian_food_focus":         True,
    "dietary_default":           "vegetarian",
    "workout_intensity_default": "adaptive",
    "emoji_support":             True,
    "family_mode":               True,
    # ... see full file for all options
}
```
# 🚀 Live Demo

The Fitness Buddy application is deployed and accessible online.

🌐 **Live Application:**  
<img width="100" height="100" alt="qr-code (1)" src="https://github.com/user-attachments/assets/202e22de-a847-4405-a6ea-14e69e14fe9c" />


Live Link:
https://fitness-buddy-6iqq.onrender.com/
---

## GitHub Repository

https://github.com/anugithuberit/Fitness_Buddy

---

## Tech Stack

- Python Flask
- IBM watsonx.ai
- IBM Granite Foundation Model
- Bootstrap 5
- HTML5, CSS3, JavaScript
- Render (Deployment)

---

## Health Disclaimer

Fitness Buddy provides **educational fitness and nutritional information only**. It is not a substitute for professional medical advice, diagnosis, or treatment. Always consult a qualified healthcare professional before starting any exercise programme or making significant dietary changes.

---

## License

MIT License — see [LICENSE](LICENSE) for details.

---

*Powered by IBM Granite on watsonx.ai*
