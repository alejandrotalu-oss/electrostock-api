
import uuid

import cloudinary.uploader


CARPETA_IMAGENES = "electrostock/productos"

FORMATOS_PERMITIDOS = ("jpg", "jpeg", "png", "webp")


def subir_imagen(archivo):
    """Sube una imagen de producto a Cloudinary."""

    public_id = (
        f"{CARPETA_IMAGENES}/{uuid.uuid4().hex}"
    )

    resultado = cloudinary.uploader.upload(
        archivo,
        public_id=public_id,
        resource_type="image",
        allowed_formats=list(FORMATOS_PERMITIDOS),
        overwrite=False,
        unique_filename=False
    )

    return {
        "public_id": resultado["public_id"],
        "imagen_url": resultado["secure_url"],
        "formato": resultado["format"],
        "ancho": resultado["width"],
        "alto": resultado["height"],
        "bytes": resultado["bytes"]
    }


def eliminar_imagen(public_id):
    """Elimina una imagen administrada por ElectroStock."""

    prefijo = f"{CARPETA_IMAGENES}/"

    if not isinstance(public_id, str):
        raise ValueError("Public ID inválido")

    if not public_id.startswith(prefijo):
        raise ValueError(
            "La imagen no pertenece a ElectroStock"
        )

    identificador = public_id[len(prefijo):]

    if (
        len(identificador) != 32
        or any(
            caracter not in "0123456789abcdef"
            for caracter in identificador
        )
    ):
        raise ValueError("Public ID inválido")

    resultado = cloudinary.uploader.destroy(
        public_id,
        resource_type="image",
        invalidate=True
    )

    return resultado.get("result") == "ok"
