import os
from google import genai


# Get Gemini API key from the .env file
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key is missing.")


# Create Gemini client
client = genai.Client(api_key=api_key)


def generate_ai_response(prompt):
    """
    Send a prompt to Gemini and return its response.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text