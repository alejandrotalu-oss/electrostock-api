
from flask_restful import Api

from resources import (
    UserResource,
    UserDetailResource,
    CategoriaResource,
    CategoriaDetailResource,
    ProveedorResource,
    ProveedorDetailResource,
    ProductoResource,
    ProductoDetailResource,
    ImagenResource
)


def register_routes(api: Api):
    api.add_resource(UserResource, "/api/users")
    api.add_resource(
        UserDetailResource,
        "/api/users/<int:id>"
    )
    api.add_resource(CategoriaResource, "/api/categorias")
    api.add_resource(
        CategoriaDetailResource,
        "/api/categorias/<int:id>"
    )
    api.add_resource(ProveedorResource, "/api/proveedores")
    api.add_resource(
        ProveedorDetailResource,
        "/api/proveedores/<int:id>"
    )
    api.add_resource(ProductoResource, "/api/productos")
    api.add_resource(
        ProductoDetailResource,
        "/api/productos/<int:id>"
    )
    api.add_resource(ImagenResource, "/api/imagenes")
