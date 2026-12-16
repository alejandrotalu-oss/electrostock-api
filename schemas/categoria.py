from pydantic import BaseModel, ConfigDict, Field


class CategoriaCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    nombre: str = Field(
        min_length=1,
        max_length=100
    )

    descripcion: str | None = Field(
        default=None,
        min_length=1,
        max_length=255
    )


class CategoriaUpdate(CategoriaCreate):
    model_config = ConfigDict(
        extra="forbid"
    )


class CategoriaResponse(BaseModel):
    id: int
    nombre: str
    descripcion: str | None = None
