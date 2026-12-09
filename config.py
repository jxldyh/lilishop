"""项目统一配置。优先从环境变量读取账号密码，避免将真实密码写入代码仓库。"""
import os

BASE_URL = os.getenv(
    "LILISHOP_BASE_URL",
    "https://admin-b2b2c.pickmall.cn"
).rstrip("/")

LOGIN_URL = f"{BASE_URL}/login"
HOME_URL_PART = "/home"

USERNAME = os.getenv("LILISHOP_USERNAME", "admin")
PASSWORD = os.getenv("LILISHOP_PASSWORD", "123456")

TIMEOUT = int(os.getenv("UI_TIMEOUT", "15"))
SLIDER_TIMEOUT = int(os.getenv("SLIDER_TIMEOUT", "180"))
