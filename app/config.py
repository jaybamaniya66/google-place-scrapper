import os 
from dotenv import load_dotenv

load_dotenv()

# Give the credentials to the google map in the .env file
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
BASE_URL = os.getenv("BASE_URL")

