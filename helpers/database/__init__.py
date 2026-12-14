from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase

from helpers.application import app
from helpers.enviroment import enviroment

DATABASE_NAME = enviroment.get("DB_NAME", "censoescolar")
DATABASE_HOST = enviroment.get("DB_HOST", "localhost")
DATABASE_PORT = enviroment.get("DB_PORT", "5435")
DATABASE_USER = enviroment.get("DB_USER", "postgres")
DATABASE_PASSWORD = enviroment.get("DB_PASSWORD", "123456")

DATABASE_URI = enviroment.get(
    "SQLALCHEMY_DATABASE_URI",
    f"postgresql+psycopg2://{DATABASE_USER}:{DATABASE_PASSWORD}@{DATABASE_HOST}:{DATABASE_PORT}/{DATABASE_NAME}"
)

app.config["SQLALCHEMY_DATABASE_URI"] = DATABASE_URI
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False


class Base(DeclarativeBase):
    pass


db = SQLAlchemy(model_class=Base)
db.init_app(app)
