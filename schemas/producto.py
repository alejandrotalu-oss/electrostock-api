
from decimal import Decimal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    HttpUrl,
    TypeAdapter,
    field_validator,
)


MAX_POSTGRES_INTEGER = 2_147_483_647

http_url_adapter = TypeAdapter(HttpUrl)


class ProductoCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    nombre: str = Field(
        min_length=1, max_length=150
    )

    codigo: str = Field(
        min_length=1, max_length=50
    )

    descripcion: str | None = Field(
        default=None, min_length=1, max_length=500
    )

    precio: Decimal = Field(
        ge=0,
        max_digits=10,
        decimal_places=2,
        allow_inf_nan=False
    )

    stock: int = Field(
        default=0,
        ge=0,
        le=MAX_POSTGRES_INTEGER,
        strict=True
    )

    imagen_url: str | None = Field(
        default=None, min_length=1, max_length=500
    )

    categoria_id: int = Field(
        gt=0,
        le=MAX_POSTGRES_INTEGER,
        strict=True
    )

    proveedor_id: int = Field(
        gt=0,
        le=MAX_POSTGRES_INTEGER,
        strict=True
    )

    @field_validator("imagen_url")
    @classmethod
    def validar_imagen_url(
        cls, valor: str | None
    ) -> str | None:
        if valor is None:
            return None

        url_validada = http_url_adapter.validate_python(
            valor
        )

        url_normalizada = str(url_validada)

        if len(url_normalizada) > 500:
            raise ValueError(
                "La URL normalizada no debe superar "
                "los 500 caracteres"
            )

        return url_normalizada


class ProductoUpdate(ProductoCreate):

    model_config = ConfigDict(
        extra="forbid"
    )

    stock: int = Field(
        ge=0,
        le=MAX_POSTGRES_INTEGER,
        strict=True
    )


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
