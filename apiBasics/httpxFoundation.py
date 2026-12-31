import httpx
import os
import time

from dotenv import load_dotenv


client = httpx.Client(timeout=120.0)
# response = client.get("https://jsonplaceholder.typicode.com/posts")
# print(response.json())
# print(response.status_code)

load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")


response = client.post("https://generativelanguage.googleapis.com/v1beta/interactions",json={
            "model": "gemini-3.5-flash-lite",
            "input": "Tell me a short story about a time-traveling lighthouse."
          },headers={"x-goog-api-key": f"{GOOGLE_API_KEY}"})
       
print(response.json())