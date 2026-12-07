"""登录自动化测试配置。"""
import os

LOGIN_URL = os.getenv("LILISHOP_LOGIN_URL", "https://admin-b2b2c.pickmall.cn")
USERNAME = os.getenv("LILISHOP_USERNAME", "admin")
PASSWORD = os.getenv("LILISHOP_PASSWORD", "123456")
WAIT_TIMEOUT = 15
