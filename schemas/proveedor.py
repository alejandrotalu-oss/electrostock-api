from pydantic import BaseModel, ConfigDict, EmailStr, Field


class ProveedorCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    nombre: str = Field(
        min_length=1, max_length=150
    )
    ruc: str = Field(
        pattern=r"^[0-9]{11}$"
    )
    telefono: str | None = Field(
        default=None, min_length=1, max_length=20
    )
    email: EmailStr | None = Field(
        default=None, max_length=120
    )
    direccion: str | None = Field(
        default=None, min_length=1, max_length=255
    )


class ProveedorUpdate(ProveedorCreate):
    model_config = ConfigDict(
        extra="forbid"
    )


class ProveedorResponse(BaseModel):
    id: int
    nombre: str
    ruc: str
    telefono: str | None = None
    email: str | None = None
    direccion: str | None = None
