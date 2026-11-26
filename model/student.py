from sqlalchemy import Column,Integer,String
from db import base

class Students(base):
    __tablename__="Std_table"

    id=Column(Integer,primary_key=True,index=True)
    name=Column(String(100))
    age=Column(Integer)
    email=Column(String(100))
    session=Column(String(20))
    roll=Column(Integer,unique=True)

