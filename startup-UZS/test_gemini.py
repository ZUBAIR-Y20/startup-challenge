from google import genai
import os

# Set your API key
os.environ["GOOGLE_API_KEY"] = "AIzaSyDss27hjusAdW8xYS6jf_O8QBpQD_uQ83c"

# Initialize client
client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])

try:
    # Use a valid model from your list
    response = client.models.generate_content(
        model="models/gemini-flash-latest",  # replace with any model from your list
        contents="Write a one-line motivational quote."
    )
    print("✅ Gemini API Working Successfully!")
    print("🧠 Gemini says:", response.text)

except Exception as e:
    print(f"❌ Something went wrong: {e}")
