
import io
from pathlib import Path

from flask import request
from flask_restful import Resource
from flask_jwt_extended import jwt_required
from PIL import Image, UnidentifiedImageError

from cloudinary.exceptions import Error as CloudinaryError

from utils.cloudinary_service import (
    subir_imagen,
    FORMATOS_PERMITIDOS
)


MAX_IMAGEN_BYTES = 5 * 1024 * 1024
MAX_IMAGEN_PIXELES = 20_000_000

FORMATOS_BINARIOS = {
    "jpg": "JPEG",
    "jpeg": "JPEG",
    "png": "PNG",
    "webp": "WEBP"
}


class ImagenResource(Resource):

    @jwt_required()
    def post(self):

        # Limite total de la solicitud multipart.
        request.max_content_length = 6 * 1024 * 1024

        if request.mimetype != "multipart/form-data":
            return {
                "msg": "El Content-Type debe ser multipart/form-data"
            }, 415

        if "imagen" not in request.files:
            return {
                "msg": "Debe proporcionar una imagen"
            }, 400

        archivo = request.files["imagen"]

        if not archivo.filename:
            return {
                "msg": "Debe seleccionar un archivo"
            }, 400

        extension = (
            Path(archivo.filename)
            .suffix.lower().lstrip(".")
        )

        if extension not in FORMATOS_PERMITIDOS:
            return {
                "msg": "Formato de imagen no permitido"
            }, 400

        contenido = archivo.stream.read(
            MAX_IMAGEN_BYTES + 1
        )

        if not contenido:
            return {
                "msg": "El archivo está vacío"
            }, 400

        if len(contenido) > MAX_IMAGEN_BYTES:
            return {
                "msg": "La imagen no debe superar los 5 MiB"
            }, 413

        try:
            with Image.open(io.BytesIO(contenido)) as imagen:

                if imagen.format != FORMATOS_BINARIOS[extension]:
                    return {
                        "msg": "El contenido no coincide con la extensión"
                    }, 400

                if imagen.width * imagen.height > MAX_IMAGEN_PIXELES:
                    return {
                        "msg": "La resolución de la imagen es demasiado grande"
                    }, 400

                imagen.verify()

            with Image.open(io.BytesIO(contenido)) as imagen:
                imagen.load()

        except (
            UnidentifiedImageError,
            OSError,
            ValueError,
            SyntaxError,
            Image.DecompressionBombError
        ):
            return {
                "msg": "El archivo no contiene una imagen válida"
            }, 400

        try:
            resultado = subir_imagen(
                io.BytesIO(contenido)
            )

        except CloudinaryError:
            return {
                "msg": "No se pudo almacenar la imagen"
            }, 502

        return resultado, 201
