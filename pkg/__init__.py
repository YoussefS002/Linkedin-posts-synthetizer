from dotenv import load_dotenv
from pathlib import Path
if Path('.env.local').exists():
    load_dotenv(dotenv_path='.env.local')
else:
    load_dotenv(dotenv_path='.env')