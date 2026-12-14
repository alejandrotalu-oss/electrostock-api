from decimal import Decimal
from pydantic import BaseModel, Field


class ProductoCreate(BaseModel):
    nombre: str = Field(min_length=1, max_length=150)
    codigo: str = Field(min_length=1, max_length=50)
    descripcion: str | None = Field(
        default=None, max_length=500
    )
    precio: Decimal = Field(
        ge=0, max_digits=10, decimal_places=2
    )
    stock: int = Field(default=0, ge=0)
    imagen_url: str | None = Field(
        default=None, max_length=500
    )
    categoria_id: int = Field(gt=0)
    proveedor_id: int = Field(gt=0)


class ProductoResponse(BaseModel):
    id: int
    nombre: str
    codigo: str
    descripcion: str | None = None
    precio: Decimal
    stock: int
    imagen_url: str | None = None
    categoria_id: int
    proveedor_id: int