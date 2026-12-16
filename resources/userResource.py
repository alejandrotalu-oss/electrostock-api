
import json

from flask import request
from flask_restful import Resource
from pydantic import ValidationError
from sqlalchemy.exc import IntegrityError

from db import db
from models.user import UserModel
from schemas.user import UserCreate, UserResponse


MAX_POSTGRES_INTEGER = 2_147_483_647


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


class UserDetailResource(Resource):
    def get(self, id):
        if not 1 <= id <= MAX_POSTGRES_INTEGER:
            return {
                "msg": "El ID debe estar entre 1 y 2147483647"
            }, 400

        user = db.session.get(UserModel, id)

        if user is None:
            return {
                "msg": "El usuario no existe"
            }, 404

        return UserResponse.model_validate(
            user, from_attributes=True
        ).model_dump(mode="json"), 200
