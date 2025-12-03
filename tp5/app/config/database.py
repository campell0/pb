from sqlalchemy.orm import declarative_base , sessionmaker
from sqlalchemy import create_engine

import os 

Base = declarative_base()

DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(DIR)
DB_PATH = os.path.join(BASE_DIR, "data", "mercado.db")

engine = create_engine(f"sqlite:///{DB_PATH}", echo=False)
Base.metadata.create_all(engine)
Session = sessionmaker(bind=engine)
session = Session()