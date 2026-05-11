from sqlalchemy import create_engine

engine = create_engine(
    "postgresql+psycopg2://postgres:admin123@localhost:5432/warehouse"
)

conn = engine.connect()

print("Database Connected!")