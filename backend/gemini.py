import google.generativeai as genai
import os
from dotenv import load_dotenv
from PIL import Image

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

def analyze_image(image):

    prompt = """
    You are an agriculture expert.

    Analyze this crop leaf image.

    Give:
    1. Disease Name
    2. Confidence
    3. Symptoms
    4. Recommended Treatment

    If the plant is healthy, say Healthy Plant.
    """

    img = Image.open(image)

    response = model.generate_content([
        prompt,
        img
    ])

    return response.text