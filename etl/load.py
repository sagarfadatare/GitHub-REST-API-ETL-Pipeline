import pandas as pd
from sqlalchemy import create_engine
from config.config import cfg


# Function to create database connection
def get_engine():

    engine = create_engine(cfg.DB_URL)

    return engine


# Function to load dataframe into PostgreSQL
def load_data(df: pd.DataFrame):

    # Create database engine
    engine = get_engine()

    # Insert dataframe into PostgreSQL table
    df.to_sql(
        name="github_repos",   # table name
        con=engine,            # database connection
        if_exists="replace",   # replace old table
        index=False            # don't insert dataframe index
    )

    print("Data loaded successfully!")