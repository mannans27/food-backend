from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


# SQLALCHEMY_DATABASE_URL = "postgresql://postgres:Mannan%401458@localhost:5432/food"

SQLALCHEMY_DATABASE_URL = "postgresql://neondb_owner:npg_f6roWZqvmE2X@ep-noisy-paper-ah82w6yo-pooler.c-3.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"

# Database instance
engine  = create_engine(SQLALCHEMY_DATABASE_URL)


# Session instance
SessionLocal = sessionmaker(autoflush= False, autocommit = False, bind = engine)

# Database operation
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
def create_table():
    Base.metadata.create_all(bind = engine)
    
    