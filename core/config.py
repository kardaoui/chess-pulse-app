from dotenv import load_dotenv
import os

load_dotenv()

PIPELINE_API_URL = os.getenv("PIPELINE_API_URL", "http://localhost:8000")