from sqlalchemy import Column, Integer,String
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class ClassModel(Base):
    __tablename__ = "inventories"
    id = Column(Integer,primary_key=True,autoincrement=True)
    warehouse_code = Column(String(50), unique= True, nullable= False)
    location = Column(String(100), nullable= False)