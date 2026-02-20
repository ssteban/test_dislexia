from models.models import RespuestasEnum


PUNTOS = {
    RespuestasEnum.NADA: 0,
    RespuestasEnum.POCO: 1,
    RespuestasEnum.MUCHO: 2,
    RespuestasEnum.BASTANTE: 3,
}


def iniciar_test(edad: int, respuestas: list[RespuestasEnum]) -> str:
    metrica = validar_edad(edad)
    puntos = calcular_puntos(respuestas)

    if metrica == "N1":
        if puntos <= 13:
            return "NO PROBABLE"
        elif puntos <= 21:
            return "POSIBLE"
        else:
            return "PROBABLE"

    elif metrica == "N2":
        if puntos <= 10:
            return "NO PROBABLE"
        elif puntos <= 18:
            return "POSIBLE"
        else:
            return "PROBABLE"

    elif metrica == "N3":
        if puntos <= 7:
            return "NO PROBABLE"
        elif puntos <= 15:
            return "POSIBLE"
        else:
            return "PROBABLE"


def validar_edad(edad: int) -> str:
    if 6 <= edad <= 8:
        return "N1"
    elif 9 <= edad <= 12:
        return "N2"
    elif 13 <= edad <= 18:
        return "N3"
    return "ERROR"


def calcular_puntos(respuestas: list[RespuestasEnum]) -> int:
    return sum(PUNTOS[r] for r in respuestas)
