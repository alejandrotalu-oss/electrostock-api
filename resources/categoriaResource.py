
import json

from flask import request
from flask_restful import Resource
from pydantic import ValidationError
from sqlalchemy.exc import IntegrityError

from db import db
from models.categoria import Categoria
from schemas.categoria import CategoriaCreate, CategoriaResponse


MAX_POSTGRES_INTEGER = 2_147_483_647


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


class CategoriaDetailResource(Resource):
    def get(self, id):
        if not 1 <= id <= MAX_POSTGRES_INTEGER:
            return {
                "msg": "El ID debe estar entre 1 y 2147483647"
            }, 400

        categoria = db.session.get(Categoria, id)

        if categoria is None:
            return {
                "msg": "La categoría no existe"
            }, 404

        return CategoriaResponse.model_validate(
            categoria, from_attributes=True
        ).model_dump(mode="json"), 200
