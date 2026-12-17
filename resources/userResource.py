
import json

from flask import request
from flask_restful import Resource
from pydantic import ValidationError
from sqlalchemy.exc import IntegrityError
from werkzeug.exceptions import BadRequest, UnsupportedMediaType

from db import db
from models.user import UserModel
from schemas.user import UserCreate, UserUpdate, UserResponse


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

    def put(self, id):
        if not 1 <= id <= MAX_POSTGRES_INTEGER:
            return {
                "msg": "El ID debe estar entre 1 y 2147483647"
            }, 400

        user = db.session.get(UserModel, id)

        if user is None:
            return {
                "msg": "El usuario no existe"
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
            data = UserUpdate.model_validate(cuerpo)

        except ValidationError as e:
            return {
                "msg": "Datos inválidos",
                "errores": json.loads(e.json())
            }, 400

        duplicado_username = UserModel.query.filter(
            UserModel.username == data.username,
            UserModel.id != id
        ).first()

        if duplicado_username is not None:
            return {
                "msg": "El nombre de usuario ya existe"
            }, 409

        duplicado_email = UserModel.query.filter(
            UserModel.email == data.email,
            UserModel.id != id
        ).first()

        if duplicado_email is not None:
            return {
                "msg": "El correo ya existe"
            }, 409

        try:
            user.username = data.username
            user.email = data.email

            db.session.commit()

        except IntegrityError as e:
            db.session.rollback()

            restriccion = getattr(
                getattr(e.orig, "diag", None),
                "constraint_name",
                None
            )

            if restriccion == "users_username_key":
                return {
                    "msg": "El nombre de usuario ya existe"
                }, 409

            if restriccion == "users_email_key":
                return {
                    "msg": "El correo ya existe"
                }, 409

            return {
                "msg": "Conflicto de integridad en la base de datos"
            }, 409

        return UserResponse.model_validate(
            user,
            from_attributes=True
        ).model_dump(mode="json"), 200

    def delete(self, id):
        if not 1 <= id <= MAX_POSTGRES_INTEGER:
            return {
                "msg": "El ID debe estar entre 1 y 2147483647"
            }, 400

        user = db.session.get(UserModel, id)

        if user is None:
            return {
                "msg": "El usuario no existe"
            }, 404

        try:
            db.session.delete(user)
            db.session.commit()

        except IntegrityError:
            db.session.rollback()

            return {
                "msg": "Conflicto de integridad en la base de datos"
            }, 409

        return {
            "msg": "El usuario se eliminó correctamente"
        }, 200
