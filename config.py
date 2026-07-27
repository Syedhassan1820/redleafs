import os
from dotenv import load_dotenv

load_dotenv()

APPLICATION_TOKEN = os.getenv("APPLICATION_TOKEN")
DOMAIN_PREFIX = os.getenv("DOMAIN_PREFIX")

BASE_URL = f"https://{DOMAIN_PREFIX}.retail.lightspeed.app/api/2026-07"

HEADERS = {
    "Authorization": f"Bearer {APPLICATION_TOKEN}",
    "Accept": "application/json",
    "Content-Type": "application/json"
}