import os

from sqlalchemy import create_engine
from sqlalchemy.engine import URL


def get_engine():
    url = URL.create(
        drivername= "postgresql+psycopg2",
        username= os.getenv("DB_USER"),
        password= os.getenv("DB_PASSWORD"),
        host= os.getenv("DB_HOST"),
        port= int(os.getenv("DB_PORT", "5432")),
        database= os.getenv("DB_NAME")
    )

    return create_engine(url)

def load_to_db(df, table_name):
    engine = get_engine()

    df.to_sql(
        table_name,
        engine,
        if_exists="replace",
        index=False
    )

    print("Loading to DB")
    
