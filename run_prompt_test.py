import os
import time
import google.generativeai as genai

# Load Gemini API key
from dotenv import load_dotenv
load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Directory for prompt files
PROMPT_DIR = "prompt_tests"
OUTPUT_DIR = "prompt_tests/results"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def run_prompt_test(filename):
    path = os.path.join(PROMPT_DIR, filename)
    with open(path, "r", encoding="utf-8") as f:
        prompt = f.read()

    model = genai.GenerativeModel("gemini-2.0-flash")
    response = model.generate_content(prompt)

    output_path = os.path.join(OUTPUT_DIR, filename.replace(".txt", "_output.txt"))
    with open(output_path, "w", encoding="utf-8") as out:
        out.write(response.text)
    print(f"✅ {filename} → saved to {output_path}")

if __name__ == "__main__":
    files = [f for f in os.listdir(PROMPT_DIR) if f.endswith(".txt")]
    for file in files:
        run_prompt_test(file)
        time.sleep(1)  # avoid hitting rate limits
