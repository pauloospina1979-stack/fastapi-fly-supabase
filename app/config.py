import os

# Lee variables de entorno (Fly.io las inyectará como secrets)
SUPABASE_DB_URL = os.getenv("DATABASE_URL", "")
APP_NAME = os.getenv("APP_NAME", "fastapi-fly-supabase")
ENV = os.getenv("ENV", "production")
