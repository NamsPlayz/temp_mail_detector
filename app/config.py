import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    TEMPMAIL_API_KEY = os.getenv("TEMPMAIL_API_KEY", None)
    TEMPMAIL_API_URL = os.getenv("TEMPMAIL_API_URL", "https://api.temp-mail.org/request")
