
import json

from flask import request
from flask_restful import Resource
from pydantic import ValidationError
from sqlalchemy.exc import IntegrityError
from werkzeug.exceptions import BadRequest, UnsupportedMediaType

from db import db
from models.proveedor import Proveedor
from models.producto import Producto
from schemas.proveedor import (
    ProveedorCreate,
    ProveedorUpdate,
    ProveedorResponse
)

MAX_POSTGRES_INTEGER = 2_147_483_647


class ProveedorResource(Resource):
    def get(self):
        proveedores = Proveedor.query.all()

        return [
            ProveedorResponse.model_validate(
                proveedor, from_attributes=True
            ).model_dump(mode="json")
            for proveedor in proveedores
        ], 200

    def post(self):
        try:
            data = ProveedorCreate.model_validate(
                request.get_json()
            )
        except ValidationError as e:
            return {
                "msg": "Datos inválidos",
                "errores": json.loads(e.json())
            }, 400

        if Proveedor.query.filter_by(ruc=data.ruc).first():
            return {
                "msg": "El RUC del proveedor ya existe"
            }, 409

        proveedor = Proveedor(
            **data.model_dump()
        )

        try:
            db.session.add(proveedor)
            db.session.commit()
        except IntegrityError as e:
            db.session.rollback()

            if getattr(
                getattr(e.orig, "diag", None),
                "constraint_name", None
            ) == "proveedores_ruc_key":
                return {
                    "msg": "El RUC del proveedor ya existe"
                }, 409

            return {
                "msg": "Conflicto de integridad en la base de datos"
            }, 409

        return ProveedorResponse.model_validate(
            proveedor, from_attributes=True
        ).model_dump(mode="json"), 201


class ProveedorDetailResource(Resource):
    def get(self, id):
        if not 1 <= id <= MAX_POSTGRES_INTEGER:
            return {
                "msg": "El ID debe estar entre 1 y 2147483647"
            }, 400

        proveedor = db.session.get(Proveedor, id)

        if proveedor is None:
            return {
                "msg": "El proveedor no existe"
            }, 404

        return ProveedorResponse.model_validate(
            proveedor, from_attributes=True
        ).model_dump(mode="json"), 200

    def put(self, id):
        if not 1 <= id <= MAX_POSTGRES_INTEGER:
            return {
                "msg": "El ID debe estar entre 1 y 2147483647"
            }, 400

        proveedor = db.session.get(Proveedor, id)

        if proveedor is None:
            return {
                "msg": "El proveedor no existe"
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
            data = ProveedorUpdate.model_validate(cuerpo)

        except ValidationError as e:
            return {
                "msg": "Datos inválidos",
                "errores": json.loads(e.json())
            }, 400

        duplicado = Proveedor.query.filter(
            Proveedor.ruc == data.ruc,
            Proveedor.id != id
        ).first()

        if duplicado is not None:
            return {
                "msg": "El RUC del proveedor ya existe"
            }, 409

        try:
            proveedor.nombre = data.nombre
            proveedor.ruc = data.ruc
            proveedor.telefono = data.telefono
            proveedor.email = data.email
            proveedor.direccion = data.direccion

            db.session.commit()

        except IntegrityError as e:
            db.session.rollback()

            restriccion = getattr(
                getattr(e.orig, "diag", None),
                "constraint_name",
                None
            )

            if restriccion == "proveedores_ruc_key":
                return {
                    "msg": "El RUC del proveedor ya existe"
                }, 409

            return {
                "msg": "Conflicto de integridad en la base de datos"
            }, 409

        return ProveedorResponse.model_validate(
            proveedor,
            from_attributes=True
        ).model_dump(mode="json"), 200

    def delete(self, id):
        if not 1 <= id <= MAX_POSTGRES_INTEGER:
            return {
                "msg": "El ID debe estar entre 1 y 2147483647"
            }, 400

        proveedor = db.session.get(Proveedor, id)

        if proveedor is None:
            return {
                "msg": "El proveedor no existe"
            }, 404

        producto_asociado = Producto.query.filter_by(
            proveedor_id=id
        ).first()

        if producto_asociado is not None:
            return {
                "msg": "No se puede eliminar el proveedor porque tiene productos asociados"
            }, 409

        try:
            db.session.delete(proveedor)
            db.session.commit()

        except IntegrityError:
            db.session.rollback()

            return {
                "msg": "Conflicto de integridad en la base de datos"
            }, 409

        return {
            "msg": "El proveedor se eliminó correctamente"
        }, 200
