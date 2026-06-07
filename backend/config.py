import os
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class Config:
    SECRET_KEY     = os.getenv("SECRET_KEY",     "chalet-mobile-secret-2025")
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "chalet-mobile-jwt-2025")

    DB_USER     = os.getenv("DB_USER",     "root")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "")
    DB_HOST     = os.getenv("DB_HOST",     "localhost")
    DB_PORT     = int(os.getenv("DB_PORT", "3306"))
    DB_NAME     = os.getenv("DB_NAME",     "chalet_mobile_db")

    # Tester MySQL — basculer sur SQLite si indisponible
    _mysql_ok = False
    try:
        import pymysql
        _c = pymysql.connect(
            host=DB_HOST, user=DB_USER, password=DB_PASSWORD,
            port=DB_PORT, connect_timeout=2
        )
        _c.close()
        _mysql_ok = True
    except Exception:
        pass

    if _mysql_ok:
        SQLALCHEMY_DATABASE_URI = (
            f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
        )
        DB_ENGINE = "mysql"
    else:
        _db_path = os.path.join(BASE_DIR, "chalet_mobile.db")
        SQLALCHEMY_DATABASE_URI = f"sqlite:///{_db_path}"
        DB_ENGINE = "sqlite"

    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JSON_AS_ASCII = False
    JWT_ACCESS_TOKEN_EXPIRES = False
