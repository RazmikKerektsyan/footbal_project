from sqlalchemy import create_engine

BD_URL = "postgresql+psycopg2://postgres:2500@localhost:5432/lesson37_hw"
engine = create_engine(BD_URL)

