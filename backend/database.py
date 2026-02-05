from sqlalchemy import create_engine

DB_URL = "mysql+pymysql://root:Aaryan06@localhost:3306/pdf_data"

engine = create_engine(
    DB_URL,
    future=True,
    pool_pre_ping=True
)
