import pandas as pd
import os
from sqlalchemy import create_engine
import logging
import time


logging.basicConfig(    # configures the root logger
    filename="logs/ingestion_db.log",  # Log will be writte in this Folder and file 
    level = logging.DEBUG,   #record all messages at DEBUG level and above. Lower severity messages (like DEBUG) will be emitted.
    format="%(asctime)s - %(levelname)s = %(message)s", #format each log record with timestamp, level name and message.
    filemode="a" # Open a file in append mode....Can change it to W to ovewrite it. 
)


engine = create_engine('sqlite:///inventory.db')   #returns a SQLAlchemy Engine object which manages DB-API connections and pooling.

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
    df.to_sql(table_name, con=engine, if_exists='replace', index=False)  # df.to_SQL: Uses SQLAlchemy engine to write a pandas DataFrame into SQLtable

#index=False : DO not Index as a column 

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
        





#         laod_raw_data (typo; should be load_raw_data) lists files in local data directory.

# os.listdir('data') returns all file/directory names; it does not include the directory path.

# if '.csv' in file: this conditional matches filenames containing .csv anywhere — so 'file.csv' and 'file.csv.bak' both match. Prefer file.endswith('.csv').

# print(file): prints to stdout. For consistency use logging.info instead of print.

# pd.read_csv('data/'+file): reads CSV with defaults:

# No encoding specified (may fail on non-UTF-8).

# No dtype or parse_dates specified (pandas guesses, which can be slow and inconsistent).

# Time measurement start = time.time() and (end-start)/60:

# time.time() gives wall-clock time (subject to system clock changes). For measuring durations prefer time.perf_counter() or time.monotonic() which are monotonic and higher precision.

# dividing by 60 gives minutes; friendly but be explicit in units.

# logging.info('Ingesion Complete'): typo in message.


if __name__ == '__main__':
    laod_raw_data()
    
# 🧠 So what is __name__ == '__main__'?

# Every Python file automatically gets a special built-in variable called __name__.

# If the file is run directly, Python sets __name__ = '__main__'

# If the file is imported into another file, __name__ becomes the module name (like 'main' or 'data_ingestion')

# Calls the function when the script is executed as a program.
 
# “Executed as a program” = You are directly running the Python file (e.g., python file_name.py).
# Not importing it somewhere else.