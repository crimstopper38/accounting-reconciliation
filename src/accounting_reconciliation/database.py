import os
import logging
import pyodbc
from dotenv import load_dotenv

load_dotenv()

def get_connection():

    print("Database connection starting")
    logging.info("Database connection starting")
    SERVER = os.getenv('DB_SERVER')
    DATABASE = os.getenv('DB_NAME')
    DB_USERNAME = os.getenv('DB_USER')
    DB_PASSWORD = os.getenv('DB_PASSWORD')

    connection_string = (
        "DRIVER={ODBC Driver 18 for SQL Server};"
        f"SERVER={SERVER};"
        f"DATABASE={DATABASE};"
        f"UID={DB_USERNAME};"
        f"PWD={DB_PASSWORD};"
        "Encrypt=yes;"
        "TrustServerCertificate=yes;"
    )

    print("Database connection established")
    return pyodbc.connect(connection_string)

logging.info("Database connection established")