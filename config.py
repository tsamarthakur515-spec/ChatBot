import os
from dotenv import load_dotenv

load_dotenv()

# Telegram API
API_ID = int(os.getenv("API_ID", 6435225))  
API_HASH = os.getenv("API_HASH", "4e984ea35f854762dcde906dce426c2d")

# Bot Token / String Session
BOT_TOKEN = os.getenv("9059781960:AAGLFwLkvCOrGLBuCYC5j0m86p9nPty8blQ", "")
STRING1 = os.getenv("STRING_SESSION", None)

# Database
MONGO_URL = os.getenv("MONGO_URL", "mongodb+srv://pusers:nycreation@nycreation.pd4klp1.mongodb.net/?retryWrites=true&w=majority&appName=NYCREATION")

# Owner / Admin
OWNER_ID = int(os.getenv("OWNER_ID", 8765123117))
OWNER_USERNAME = os.getenv("OWNER_USERNAME", "ll_Sexcy_James_ll")

# Support / Updates
SUPPORT_GRP = os.getenv("SUPPORT_GRP", "")
UPDATE_CHNL = os.getenv("UPDATE_CHNL", "lost_legacyy")