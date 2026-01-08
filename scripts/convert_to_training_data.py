import json
from pathlib import Path

INPUT_DIR = Path("models/models_output")
OUTPUT_FILE = Path("data/training_data.jsonl")
OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

def convert_to_training_format(json_obj):
    if "context" not in json_obj:
        return None

    user_prompt = json_obj["context"]
    prompt_text = f"""You are a lunch assistant helping someone in {user_prompt["location"]}.

They want:
- A meal under {user_prompt["budget"]}
- Mood: {user_prompt["mood"]}
- Preference: {user_prompt["preference"]}

Please suggest a specific dish and explain why it's a good choice.
"""
    return {
        "messages": [
            {"role": "user", "content": prompt_text},
            {"role": "assistant", "content": json_obj["result"]}
        ]
    }

def main():
    all_data = []
    for file in INPUT_DIR.glob("*.json"):
        with open(file, "r", encoding="utf-8") as f:
            obj = json.load(f)
            converted = convert_to_training_format(obj)
            if converted:
                all_data.append(converted)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        for entry in all_data:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")

    print(f"✅ Exported {len(all_data)} valid records to: {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
