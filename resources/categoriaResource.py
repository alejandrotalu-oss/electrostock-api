import json

from flask import request
from flask_restful import Resource
from pydantic import ValidationError
from sqlalchemy.exc import IntegrityError
from werkzeug.exceptions import BadRequest, UnsupportedMediaType

from db import db
from models.categoria import Categoria
from models.producto import Producto
from schemas.categoria import (
    CategoriaCreate,
    CategoriaUpdate,
    CategoriaResponse
)


MAX_POSTGRES_INTEGER = 2_147_483_647


class CategoriaResource(Resource):
    def get(self):
        categorias = Categoria.query.all()

        return [
            CategoriaResponse.model_validate(
                categoria,
                from_attributes=True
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

        if Categoria.query.filter_by(
            nombre=data.nombre
        ).first():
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
            categoria,
            from_attributes=True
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
            categoria,
            from_attributes=True
        ).model_dump(mode="json"), 200

    def put(self, id):
        if not 1 <= id <= MAX_POSTGRES_INTEGER:
            return {
                "msg": "El ID debe estar entre 1 y 2147483647"
            }, 400

        categoria = db.session.get(Categoria, id)

        if categoria is None:
            return {
                "msg": "La categoría no existe"
            }, 404

        try:
            cuerpo = request.get_json()

        except UnsupportedMediaType:
            return {
                "msg": "El Content-Type debe ser application/json"
            }, 415

        except BadRequest:
            return {
                "msg": "JSON inválido"
            }, 400

        try:
            data = CategoriaUpdate.model_validate(cuerpo)

        except ValidationError as e:
            return {
                "msg": "Datos inválidos",
                "errores": json.loads(e.json())
            }, 400

        duplicado = Categoria.query.filter(
            Categoria.nombre == data.nombre,
            Categoria.id != id
        ).first()

        if duplicado is not None:
            return {
                "msg": "La categoría ya existe"
            }, 409

        try:
            categoria.nombre = data.nombre
            categoria.descripcion = data.descripcion

            db.session.commit()

        except IntegrityError as e:
            db.session.rollback()

            restriccion = getattr(
                getattr(e.orig, "diag", None),
                "constraint_name",
                None
            )

            if restriccion == "categorias_nombre_key":
                return {
                    "msg": "La categoría ya existe"
                }, 409

            return {
                "msg": "Conflicto de integridad en la base de datos"
            }, 409

        return CategoriaResponse.model_validate(
            categoria,
            from_attributes=True
        ).model_dump(mode="json"), 200

    def delete(self, id):
        if not 1 <= id <= MAX_POSTGRES_INTEGER:
            return {
                "msg": "El ID debe estar entre 1 y 2147483647"
            }, 400

        categoria = db.session.get(Categoria, id)

        if categoria is None:
            return {
                "msg": "La categoría no existe"
            }, 404

        producto_asociado = Producto.query.filter_by(
            categoria_id=id
        ).first()

        if producto_asociado is not None:
            return {
                "msg": "No se puede eliminar la categoría porque tiene productos asociados"
            }, 409

        try:
            db.session.delete(categoria)
            db.session.commit()

        except IntegrityError:
            db.session.rollback()

            return {
                "msg": "Conflicto de integridad en la base de datos"
            }, 409

        return {
            "msg": "La categoría se eliminó correctamente"
        }, 200
