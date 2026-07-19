from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "mysql+pymysql://root:Tanvi15%40@localhost/studentdb"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()
#🎤 Interview Question

#Q. What is SQLAlchemy?

#Answer:SQLAlchemy is a Python ORM (Object Relational Mapper) that allows us to interact with databases using Python classes and objects instead of writing raw SQL queries.