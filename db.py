from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base




DATABASE_URL="postgresql+psycopg2://myfinalproject_lywx_user:UFdDKzKdJ9Mkk0jbMu6fWKpYFQcqlYwV@dpg-dc441f6c6qcc73cejnj0-a.ohio-postgres.render.com/myfinalproject_lywx"

engine=create_engine(DATABASE_URL)
session_local=sessionmaker(autocommit=False,autoflush=False,bind=engine)
base=declarative_base()