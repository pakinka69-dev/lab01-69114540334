"""ค่าตั้งค่าของ textkit: อ่านจาก environment variable (ไฟล์ .env ในเครื่อง)"""
import os

from dotenv import load_dotenv

load_dotenv()  # อ่านไฟล์ .env (ถ้ามี) แล้วตั้งเป็น environment variable

APP_NAME = os.getenv("APP_NAME", "textkit")
API_KEY = os.getenv("API_KEY", "")
MAX_WORDS = int(os.getenv("MAX_WORDS", "5"))
STUDENT_ID = os.getenv("STUDENT_ID", "")