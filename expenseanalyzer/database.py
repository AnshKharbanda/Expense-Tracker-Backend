from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
from dotenv import load_dotenv
import os

# loading environment variables
load_dotenv()

db_user=os.getenv('db_user')
db_password=os.getenv('db_password')
db_host=os.getenv('db_host')
db_port=os.getenv('db_port')
db_name=os.getenv('db_name')

db_url=f'postgresql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}'


# engine and session

engine=create_engine(db_url)

sessionlocal=sessionmaker(bind=engine,autocommit=False,autoflush=False)

# base class
Base=declarative_base()

def get_db():
    db=sessionlocal()
    
    try:
        yield db
        
    finally:
        db.close()