
import json

from flask import request
from flask_restful import Resource
from pydantic import ValidationError
from sqlalchemy.exc import IntegrityError

from db import db
from models.categoria import Categoria
from schemas.categoria import CategoriaCreate, CategoriaResponse


class CategoriaResource(Resource):
    def get(self):
        categorias = Categoria.query.all()

        return [
            CategoriaResponse.model_validate(
                categoria, from_attributes=True
            ).model_dump(mode="json")
            for categoria in categorias
        ], 200

    def post(self):
        try:
            data = CategoriaCreate.model_validate(
                request.get_json()
            )
        except ValidationError as e:
            return {
                "msg": "Datos inválidos",
                "errores": json.loads(e.json())
            }, 400

        if Categoria.query.filter_by(nombre=data.nombre).first():
            return {
                "msg": "La categoría ya existe"
            }, 409

        categoria = Categoria(
            nombre=data.nombre,
            descripcion=data.descripcion
        )

        try:
            db.session.add(categoria)
            db.session.commit()
        except IntegrityError:
            db.session.rollback()

            return {
                "msg": "Conflicto de integridad en la base de datos"
            }, 409

        return CategoriaResponse.model_validate(
            categoria, from_attributes=True
        ).model_dump(mode="json"), 201
