import os 
from dotenv import load_env
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker , declarative_base

load_env()
DATABASE = os.getenv("URL")
engine = create_engine(DATABASE)
