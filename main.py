from fastapi import FastAPI
from models.models import FromDislexia
from utils.test import iniciar_test

app = FastAPI()


@app.post("/verificar")
def verificar(data: FromDislexia):
    resultado = iniciar_test(data.edad, data.respuestas)
    return {"resultado": resultado}
