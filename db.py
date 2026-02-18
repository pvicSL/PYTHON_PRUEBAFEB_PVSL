from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Cadena de conexión: mysql+driver://usuario:password@host:puerto/nombre_bd
DATABASE_URL = "mysql+pymysql://root:ChuckNorris2025@localhost:3306/fastapi_incidentes"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()