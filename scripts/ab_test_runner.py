import os
import json
from pathlib import Path
from dotenv import load_dotenv
import google.generativeai as genai
from datetime import datetime

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

MODEL_ID = "gemini-2.5-flash"
PROMPT_DIR = Path("prompts")
OUTPUT_DIR = Path("models/models_output")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

def load_prompt_templates():
    prompts = {}
    for file in PROMPT_DIR.glob("*.txt"):
        with open(file, "r", encoding="utf-8") as f:
            prompts[file.name] = f.read()
    return prompts

def fill_prompt(template, context):
    for key, value in context.items():
        template = template.replace(f"${key}", value)
    return template

def run_gemini(prompt):
    model = genai.GenerativeModel(MODEL_ID)
    response = model.generate_content(prompt)
    return response.text.strip()

def save_output(prompt_file, context, result_text):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_data = {
        "model": MODEL_ID,
        "prompt_file": prompt_file,
        "context": context,
        "timestamp": timestamp,
        "result": result_text
    }
    filename = f"{prompt_file.replace('.txt','')}_{timestamp}.json"
    with open(OUTPUT_DIR / filename, "w", encoding="utf-8") as f:
        json.dump(output_data, f, indent=2, ensure_ascii=False)
    print(f"✅ Saved: {filename}")

if __name__ == "__main__":
    context = {
        "location": input("📍 Your location (e.g., San Mateo): ").strip(),
        "budget": input("💵 Budget (e.g., $15): ").strip(),
        "mood": input("😋 Mood (e.g., comforting, light, spicy): ").strip(),
        "preference": input("🍽️ Preference (e.g., vegan, high protein, no pork): ").strip()
    }

    templates = load_prompt_templates()
    for prompt_file, template in templates.items():
        print(f"\n🔄 Running prompt: {prompt_file}")
        filled_prompt = fill_prompt(template, context)
        result = run_gemini(filled_prompt)
        print(result)
        save_output(prompt_file, context, result)
