from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional

class ValidarCliente(BaseModel):
    nombre: str = Field(..., min_length=2, strip_whitespace=True, example="Ivan") #type:ignore
    apellido: str = Field(..., min_length=2, strip_whitespace=True, example="Gomez") #type:ignore
    dni: int = Field(..., gt=0, strict=True, example=40000000) #type:ignore
    email: EmailStr = Field(..., example="ivangomez@example.com") #type:ignore

    @field_validator("nombre", "apellido")
    def validar_nombres(cls, value: str) -> str:
        normalized = value.strip()
        if not normalized:
            raise ValueError("El nombre y apellido no pueden quedar vacíos")
        return normalized.title()

class ClienteNuevo(ValidarCliente):
    id: int

class ClienteVisibleServidor(BaseModel):
    id: int
    nombre: str
    email: EmailStr

class ClienteUpdate(BaseModel):
    nombre: Optional[str] = None
    apellido: Optional[str] = None
    dni: Optional[int] = Field(None, gt=0, strict=True)
    email: Optional[EmailStr] = None

