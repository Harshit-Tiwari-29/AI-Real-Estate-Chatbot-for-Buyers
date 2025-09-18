# Create a .env file in your root directory and add your keys there
# Example .env file:
# OPENAI_API_KEY="sk-..."
# NEWS_API_KEY="your_news_api_key"
# GOOGLE_MAPS_API_KEY="your_google_maps_api_key"

import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
NEWS_API_KEY = os.getenv("NEWS_API_KEY")
GOOGLE_MAPS_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")