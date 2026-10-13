import os

DATABASE_MODE = os.getenv("DATABASE_MODE", "local")

if DATABASE_MODE == "local":
    DATABASE_URL = "sqlite:///bee_monitoring.db"

elif DATABASE_MODE == "supabase":
    DATABASE_URL = os.getenv("SUPABASE_DATABASE_URL")

else:
    raise ValueError(f"Unknown DATABASE_MODE: {DATABASE_MODE}")