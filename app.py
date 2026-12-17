
# Punto de entrada de la aplicación.
# Acá se configura Flask, la base de datos, las migraciones
# y se registran las rutas.
import os
import cloudinary
from dotenv import load_dotenv
from flask import Flask
from db import db
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
from datetime import timedelta

from utils.api import ElectroStockApi

load_dotenv()

app = Flask(__name__)

# Configuracion del servicio de almacenamiento de imagenes.
cloudinary.config(
    cloud_name=os.getenv("CLOUDINARY_CLOUD_NAME"),
    api_key=os.getenv("CLOUDINARY_API_KEY"),
    api_secret=os.getenv("CLOUDINARY_API_SECRET"),
    secure=True
)

# Configuracion de autenticacion JWT.
app.config["JWT_SECRET_KEY"] = os.environ["JWT_SECRET_KEY"]
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(hours=1)
app.config["JWT_TOKEN_LOCATION"] = ["headers"]

jwt = JWTManager(app)

app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
    "DATABASE_URL", "sqlite:///dev.db"
)

app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {
    "pool_pre_ping": True,
    "pool_recycle": 300
}

db.init_app(app)
migrate = Migrate(app, db)
api = ElectroStockApi(app)

# Importa todos los modelos para que Flask-Migrate los detecte,
# sin depender de que algún resource los importe.
import models  # noqa: F401

from router import register_routes

register_routes(api)

if __name__ == "__main__":
    app.run(
        debug=os.getenv("DEBUG", "True").lower() == "true"
    )
