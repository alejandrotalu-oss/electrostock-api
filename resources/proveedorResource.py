from flask import request
from flask_restful import Resource
from pydantic import ValidationError

from db import db
from models.proveedor import Proveedor
from schemas.proveedor import ProveedorCreate, ProveedorResponse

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
                "errores": e.errors()
            }, 400

        proveedor = Proveedor(
            **data.model_dump()
        )

        db.session.add(proveedor)
        db.session.commit()

        return ProveedorResponse.model_validate(
            proveedor, from_attributes=True
        ).model_dump(mode="json"), 201