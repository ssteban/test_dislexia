from enum import Enum
from typing import Annotated
from pydantic import BaseModel, Field


class RespuestasEnum(str, Enum):
    NADA = "NADA"
    POCO = "POCO"
    MUCHO = "MUCHO"
    BASTANTE = "BASTANTE"



class FromDislexia(BaseModel):
    nombre: str
    edad: Annotated[int, Field(ge=6, le=18)]
    genero: str
    respuestas: Annotated[list[RespuestasEnum], Field(min_length=10, max_length=10)]

