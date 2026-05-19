from google import genai
import os 
from dotenv import load_dotenv

load_dotenv()

# initialize client 
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="what is the weather in mumbai"
)
print(response.text)

