import os
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class Config:
    SECRET_KEY     = os.getenv("SECRET_KEY",     "chalet-mobile-secret-2025")
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "chalet-mobile-jwt-2025")

    DB_USER     = os.getenv("DB_USER",     "root")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "")
    DB_HOST     = os.getenv("DB_HOST",     "127.0.0.1")
    DB_PORT     = int(os.getenv("DB_PORT", "3306"))
    DB_NAME     = os.getenv("DB_NAME",     "chalet_mobile_db")

    # ── MySQL / MariaDB est la source de vérité ──
    # Plus de bascule SQLite. Si MySQL est injoignable on échoue immédiatement
    # (fail-fast) pour éviter de travailler sur une base fantôme.
    DB_ENGINE = "mysql"
    SQLALCHEMY_DATABASE_URI = (
        f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}?charset=utf8mb4"
    )

    # Vérification de connectivité au démarrage (fail-fast, pas de fallback).
    try:
        import pymysql
        _c = pymysql.connect(
            host=DB_HOST, user=DB_USER, password=DB_PASSWORD,
            port=DB_PORT, database=DB_NAME, connect_timeout=4
        )
        _c.close()
    except Exception as _e:
        raise RuntimeError(
            f"[DB] MySQL injoignable sur {DB_HOST}:{DB_PORT}/{DB_NAME}. "
            f"Démarrez MySQL dans XAMPP et vérifiez backend/.env. Détail: {_e}"
        )

    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JSON_AS_ASCII = False
    JWT_ACCESS_TOKEN_EXPIRES = False
