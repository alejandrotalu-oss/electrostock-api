
from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    username: str = Field(min_length=1, max_length=80)
    email: EmailStr = Field(max_length=120)


class UserUpdate(UserCreate):
    model_config = ConfigDict(extra="forbid")

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
