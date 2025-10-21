from google import genai
import os

# --- Set API key ---
os.environ["GOOGLE_API_KEY"] = "YOUR_VALID_API_KEY"

# --- Initialize Gemini client ---
client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])

# Function to get AI response
def get_gemini_response(prompt):
    response = client.models.generate_content(
        model="models/gemini-flash-latest",  # use any valid model from your list
        contents=prompt
    )
    return response.text
