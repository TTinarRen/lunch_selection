import os
import json
import random
from pathlib import Path
from dotenv import load_dotenv
import google.generativeai as genai
from datetime import datetime
import time

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

MODEL_ID = "gemini-2.5-flash"
PROMPT_FILE = Path("prompts/instruction.txt")
OUTPUT_DIR = Path("models/models_output")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

LOCATIONS = ["San Francisco", "Mountain View", "Palo Alto", "Sunnyvale", "Oakland"]
BUDGETS = ["$10", "$12", "$15", "$18", "$20"]
MOODS = ["light", "comforting", "spicy", "refreshing", "high energy"]
PREFERENCES = ["vegetarian", "high protein", "no pork", "low carb", "vegan"]

def load_prompt_template():
    with open(PROMPT_FILE, "r", encoding="utf-8") as f:
        return f.read()

def fill_prompt(template, context):
    for key, value in context.items():
        template = template.replace(f"${key}", value)
    return template

def run_gemini(prompt):
    model = genai.GenerativeModel(MODEL_ID)
    response = model.generate_content(prompt)
    return response.text.strip()

def save_output(context, result_text):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_data = {
        "model": MODEL_ID,
        "prompt_file": PROMPT_FILE.name,
        "context": context,
        "timestamp": timestamp,
        "result": result_text
    }
    file_name = f"bulk_{timestamp}_{context['location'].replace(' ', '')}.json"
    with open(OUTPUT_DIR / file_name, "w", encoding="utf-8") as f:
        json.dump(output_data, f, indent=2, ensure_ascii=False)
    print(f"✅ Saved: {file_name}")

def generate_context():
    return {
        "location": random.choice(LOCATIONS),
        "budget": random.choice(BUDGETS),
        "mood": random.choice(MOODS),
        "preference": random.choice(PREFERENCES)
    }

if __name__ == "__main__":
    template = load_prompt_template()
    n = int(input("🔁 How many samples to generate?: "))

    for _ in range(n):
        context = generate_context()
        prompt = fill_prompt(template, context)
        result = run_gemini(prompt)
        save_output(context, result)
        time.sleep(12)
