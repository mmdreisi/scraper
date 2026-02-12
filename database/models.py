import os
from sqlalchemy import create_engine, Column, String, Integer
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

Base = declarative_base()

class Template(Base):
    __tablename__ = 'templates'
    id = Column(Integer, primary_key=True)
    template_name = Column(String)
    demo_name = Column(String)
    demo_url = Column(String)
    template_url = Column(String)
    image_path = Column(String)

def init_db():
    os.makedirs('data', exist_ok=True)
    engine = create_engine('sqlite:///data/templates.db')
    Base.metadata.create_all(engine)
