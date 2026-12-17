# Acá se importan todos los resources para que el router los use.
# Cada vez que crees un resource nuevo, importalo acá.
from .userResource import UserResource, UserDetailResource
from .categoriaResource import CategoriaResource, CategoriaDetailResource
from .proveedorResource import ProveedorResource, ProveedorDetailResource
from .productoResource import ProductoResource, ProductoDetailResource
from .imagenResource import ImagenResource