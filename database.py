from sqlalchemy import create_engine, text
from sqlalchemy_utils import database_exists, create_database
from model import Base
from sqlalchemy.orm import Session
import os
from dotenv import load_dotenv

load_dotenv()

DB_URL = os.getenv('DB_URL')

engine = create_engine(DB_URL)

if not database_exists(engine.url):
    create_database(engine.url)
    print("Database Created Succesfully...")
else:
    print("Database Already Exists...")

with Session(engine) as session:
    session.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
    session.commit()

Base.metadata.create_all(engine)





