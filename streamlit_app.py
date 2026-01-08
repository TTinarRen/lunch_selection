import os
import json
import streamlit as st
import googlemaps
import google.generativeai as genai
from dotenv import load_dotenv
from datetime import datetime

# Load API keys
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
gmaps = googlemaps.Client(key=os.getenv("GOOGLE_PLACES_API_KEY"))

# Page UI
st.set_page_config(page_title="Lunch Recommender", layout="centered")
st.title("🥡 Gemini Lunch Recommender")
st.caption("Enter your address, and we’ll verify + give 5 local dish & restaurant recommendations.")

# Location input + verification
raw_location = st.text_input("📍 Where are you ordering lunch from?", "Mountain View, CA")

# Verify address with Google
verified_location = None
if raw_location:
    try:
        results = gmaps.find_place(input=raw_location, input_type="textquery", fields=["formatted_address"])
        if results.get("candidates"):
            verified_location = results["candidates"][0]["formatted_address"]
            st.success(f"✅ Location recognized: {verified_location}")
        else:
            st.warning("⚠️ Could not verify this address. Please recheck spelling or try a nearby city.")
    except Exception as e:
        st.error(f"Google API error: {str(e)}")

# Other form fields
with st.form("lunch_form"):
    budget = st.text_input("💵 What's your budget?", "$15")
    mood = st.text_input("😋 What's your current mood/craving?", "spicy")
    preference = st.text_input("🍽️ Dietary preferences or restrictions?", "no pork")
    submitted = st.form_submit_button("🍱 Generate 5 Recommendations")

# Prompt logic
def build_prompt(context):
    return f"""
You're a lunch recommendation assistant for food delivery in the US.

Based on the following info:
- Location: {context["location"]}
- Budget: {context["budget"]}
- Mood: {context["mood"]}
- Preference: {context["preference"]}

Suggest 5 specific dish + restaurant combos available via lunch delivery. Each recommendation should include:
1. Dish name
2. Restaurant name (local or chain)
3. Brief reason why it's a good fit (based on budget, mood, and preferences)

Format:
1. 🍔 Dish - Restaurant: Reason
2. 🍜 ...
"""

def run_gemini(prompt):
    model = genai.GenerativeModel("gemini-2.5-flash")
    response = model.generate_content(prompt)
    return response.text.strip()

# Generate recommendation only if location verified
if submitted:
    if not verified_location:
        st.warning("⚠️ Please enter a valid location before generating recommendations.")
    else:
        context = {
            "location": verified_location,
            "budget": budget,
            "mood": mood,
            "preference": preference
        }

        with st.spinner("Cooking up 5 delicious lunch ideas..."):
            prompt = build_prompt(context)
            result = run_gemini(prompt)

            st.markdown("### 🍽️ 5 Lunch Recommendations")
            st.markdown(result)

            # Save
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output = {
                "model": "gemini-2.5-flash",
                "prompt": prompt,
                "context": context,
                "timestamp": timestamp,
                "result": result
            }

            file_name = f"lunch_{timestamp}.json"
            json_bytes = json.dumps(output, indent=2, ensure_ascii=False).encode("utf-8")
            st.download_button("📥 Download Result as JSON", json_bytes, file_name, "application/json")
