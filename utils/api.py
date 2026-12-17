
from flask_restful import Api
from flask_jwt_extended.exceptions import JWTExtendedException
from jwt.exceptions import PyJWTError


class ElectroStockApi(Api):
    """API REST con manejo compatible de excepciones JWT."""

    def error_router(self, original_handler, e):

        if isinstance(
            e,
            (JWTExtendedException, PyJWTError)
        ):
            return original_handler(e)

        return super().error_router(
            original_handler, e
        )
