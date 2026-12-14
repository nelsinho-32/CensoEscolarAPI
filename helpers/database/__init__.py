import psycopg2
from flask import g

from helpers.application import app
from helpers.enviroment import enviroment

DATABASE_NAME = enviroment.get("DB_NAME", "censoescolar")
DATABASE_HOST = enviroment.get("DB_HOST", "localhost")
DATABASE_PORT = enviroment.get("DB_PORT", "5435")
DATABASE_USER = enviroment.get("DB_USER", "postgres")
DATABASE_PASSWORD = enviroment.get("DB_PASSWORD", "123456")


def get_connection():
    conn = getattr(g, '_database', None)
    if conn is None or conn.closed:
        conn = g._database = psycopg2.connect(
            database=DATABASE_NAME,
            user=DATABASE_USER,
            password=DATABASE_PASSWORD,
            host=DATABASE_HOST,
            port=DATABASE_PORT
        )
    return conn


@app.teardown_appcontext
def close_connection(exception):
    conn = getattr(g, '_database', None)
    if conn is not None and not conn.closed:
        conn.close()
