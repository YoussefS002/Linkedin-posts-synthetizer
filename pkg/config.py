import os
from pkg.data import DATA_SOURCE
from pathlib import Path

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
LINKEDIN_POSTS_FILE = Path(DATA_SOURCE, "linkedin_posts.json")