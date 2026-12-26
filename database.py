
import os
import psycopg

def get_connection():
    return psycopg.connect(
        dbname="placement_db",
        user="postgres",
        password=os.environ["DB_PASSWORD"],
        host="localhost",
        port="5432"
    )
