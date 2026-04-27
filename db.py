import psycopg2

def get_connection():
    return psycopg2.connect(
        dbname="dpo_db",
        user="postgres",
        password="password",
        host="localhost"
    )