from sqlalchemy import Column,Integer,String
from db import base

class Subjects(base):
    __tablename__="Subjects_table"

    id=Column(Integer,primary_key=True)
    roll=Column(Integer,unique=True)
    math_score=Column(Integer)
    english_score=Column(Integer)
    history_score=Column(Integer)
    