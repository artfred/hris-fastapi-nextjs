# import os
import os
from dotenv import load_dotenv
import pytz

MANILA_TZ = pytz.timezone("Asia/Manila")

# DATABASE_URL = "sqlite:///./users.db"

SECRET_KEY = "redAnt55$$"
# ALGORITHM = "HS256"
# ACCESS_TOKEN_EXPIRE_MINUTES = 30



load_dotenv()  # Load environment variables from .env file

# Database Config
# DATABASE_URL = os.getenv("DATABASE_URL")

# JWT Config
# SECRET_KEY = os.getenv("redAnt55$$")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 1440

# Email Config
MAIL_USERNAME = os.getenv("MAIL_USERNAME")
MAIL_PASSWORD = os.getenv("MAIL_PASSWORD")
MAIL_FROM = os.getenv("MAIL_FROM")
MAIL_SERVER = os.getenv("MAIL_SERVER")
MAIL_PORT = int(os.getenv("MAIL_PORT", 587))

