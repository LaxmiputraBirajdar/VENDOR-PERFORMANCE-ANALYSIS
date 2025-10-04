import pandas as pd
import os
from  sqlalchemy import create_engine
import logging
import time


logging.basicConfig(
    filename="logs/ingestion_db.log",
    level = logging.DEBUG,
    format="%(asctime)s - %(levelname)s = %(message)s",
    filemode="a"
)


engine = create_engine('sqlite:///inventory.db' )

# create_engine is a function from SQLAlchemy (Python’s popular SQL toolkit/ORM).

# It creates a connection object (Engine) that acts as the interface between Python and a database.


# SQLAlchemy checks if the file inventory.db exists.

# If yes → it connects to it.

# If no → it creates a new SQLite database file.

# The engine object is now your connection factory.

# You can use it to run SQL queries.

# You can use higher-level ORM features (mapping Python classes to DB tables).



def ingest_db(df, table_name, engine):
    '''Function will ingest data into data table'''
    df.to_sql(table_name, con=engine, if_exists='replace', index=False)



#     Function ingest_db

# Takes a DataFrame (df), a table_name, and a database engine.

# df.to_sql(...) is a pandas method that writes the DataFrame into a SQL database.

# Parameters:

# table_name: The name of the table to create/replace.

# con=engine: Uses the SQLAlchemy engine you created earlier (sqlite:///inventory.db).

# if_exists='replace': If the table already exists, drop it and recreate it.

# index=False: Don’t store the pandas index column in the SQL table.


def laod_raw_data():
    ''' this is will load raw data and ingest into db'''
    start = time.time()
    for file in os.listdir('data'):
        if '.csv' in file:
            print(file)
            df = pd.read_csv('data/'+file)
            logging.info(f'Ingesting {file} in db')
            ingest_db(df, file[:-4], engine)
    end = time.time()
    total_time = (end-start)/60
    logging.info('Ingesion Complete')
    logging.info(f'Total time Taken: {total_time} minutes')




#         for file in os.listdir('data'): → Loops through all files in the data/ folder.

# if '.csv' in file: → Only process CSV files.

# print(file) → Print the filename.

# df = pd.read_csv('data/'+file) → Read CSV into a DataFrame.

# print(df.shape) → Print its dimensions (rows × columns).

# ingest_db(df, file[:-4], engine) → Calls your function to push data into SQLite.

# 👉 Notice file[:-4] → removes the last 4 characters (.csv) from the filename to use as the table name.

# If file = "sales.csv", then file[:-4] = "sales".

# So the database table will be named sales.
        


if __name__ == '__main__':
    laod_raw_data()