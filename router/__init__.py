from flask_restful import Api
from resources import UserResource, CategoriaResource, ProveedorResource, ProductoResource


def register_routes(api: Api):
    api.add_resource(UserResource, "/api/users")
    api.add_resource(CategoriaResource, "/api/categorias")
    api.add_resource(ProveedorResource, "/api/proveedores")
    api.add_resource(ProductoResource, "/api/productos")