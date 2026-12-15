
import json

from flask import request
from flask_restful import Resource
from pydantic import ValidationError
from sqlalchemy.exc import IntegrityError

from db import db
from models.user import UserModel
from schemas.user import UserCreate, UserResponse


class UserResource(Resource):
    def get(self):
        users = UserModel.query.all()

        return [
            UserResponse.model_validate(
                u, from_attributes=True
            ).model_dump(mode="json")
            for u in users
        ], 200

    def post(self):
        try:
            data = UserCreate.model_validate(
                request.get_json()
            )
        except ValidationError as e:
            return {
                "msg": "Datos inválidos",
                "errores": json.loads(e.json())
            }, 400

        if UserModel.query.filter_by(
            username=data.username
        ).first():
            return {
                "msg": "El nombre de usuario ya existe"
            }, 409

        if UserModel.query.filter_by(
            email=data.email
        ).first():
            return {
                "msg": "El correo ya existe"
            }, 409

        user = UserModel(
            username=data.username,
            email=data.email
        )

        try:
            db.session.add(user)
            db.session.commit()
        except IntegrityError:
            db.session.rollback()

            return {
                "msg": "Conflicto de integridad en la base de datos"
            }, 409

        return UserResponse.model_validate(
            user, from_attributes=True
        ).model_dump(mode="json"), 201
