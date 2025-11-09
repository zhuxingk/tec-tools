import os
from dotenv import load_dotenv
# 在 database.py 顶部添加
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


load_dotenv()


class Settings:
    # 数据库配置
    DATABASE_URL = os.getenv("DATABASE_URL", "mysql+pymysql://root:password@localhost:3306/tech_tools")

    # API配置
    API_HOST = os.getenv("API_HOST", "127.0.0.1")
    API_PORT = int(os.getenv("API_PORT", 8000))
    DEBUG = os.getenv("DEBUG", "True").lower() == "true"

    # Streamlit配置
    STREAMLIT_HOST = os.getenv("STREAMLIT_HOST", "127.0.0.1")
    STREAMLIT_PORT = int(os.getenv("STREAMLIT_PORT", 8501))

    # 安全配置
    SECRET_KEY = os.getenv("SECRET_KEY", "development-secret-key")
    ALGORITHM = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES = 30

    # 工具目录
    TOOLS_DIRECTORY = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools")
    STATIC_DIRECTORY = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "static")
settings = Settings()
