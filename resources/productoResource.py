import json

from flask import request
from flask_restful import Resource
from pydantic import ValidationError
from sqlalchemy.exc import IntegrityError

from db import db
from models.producto import Producto
from models.categoria import Categoria
from models.proveedor import Proveedor
from schemas.producto import ProductoCreate, ProductoResponse

class ProductoResource(Resource):
    def get(self):
        productos = Producto.query.all()

        return [
            ProductoResponse.model_validate(
                producto, from_attributes=True
            ).model_dump(mode="json")
            for producto in productos
        ], 200

    def post(self):
        try:
            data = ProductoCreate.model_validate(
                request.get_json()
            )
        except ValidationError as e:
            return {
                "msg": "Datos inválidos",
                "errores": json.loads(e.json())
            }, 400

        producto_existente = Producto.query.filter_by(
            codigo=data.codigo
        ).first()

        if producto_existente:
            return {
                "msg": "El código del producto ya existe"
            }, 409

        categoria = db.session.get(
            Categoria, data.categoria_id
        )

        if not categoria:
            return {
                "msg": "La categoría no existe"
            }, 404

        proveedor = db.session.get(
            Proveedor, data.proveedor_id
        )

        if not proveedor:
            return {
                "msg": "El proveedor no existe"
            }, 404

        producto = Producto(
            **data.model_dump()
        )

        try:
            db.session.add(producto)
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            return {
                "msg": "Conflicto de integridad en la base de datos"
            }, 409

        return ProductoResponse.model_validate(
            producto, from_attributes=True
        ).model_dump(mode="json"), 201