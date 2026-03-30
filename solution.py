from math import *
def pregunta_1(valorPresente: float, tasa: float, periodo: float) -> float:
    """
    Parametros:
        valorPresente(float):  Es el monto inicial de la inversion
        tasa(float): es el interes que se va a pagar por cada periodo
        periodo(float): es la cantidad de anyos de la inversion
    Retorna:
        float: es el valor futuro de la inversion
    """
    valorFuturo=valorPresente*((1+tasa)**periodo)
    return round(valorFuturo,2)


def pregunta_2(a: float, b: float, c: float) -> float:
    """
    Parametros:
        a (float): Semieje en el eje x.
        b (float): Semieje en el eje y.
        c (float): Semieje en el eje z.
    Retorna:
        float: Volumen del elipsoide
    """
    V=4/3*(pi)*(a)*(b)*(c)
    return round(V,3)

def pregunta_3(temp: int) -> str:
    """
    Parametros:
        temp (int): Temperatura en grados Celsius.
    Retorna:
        str :  Descripcion del clima
    """
    if temp<0:
        return "Congelado"
    elif 0<temp and temp<=10:
        return "Muy frio"
    elif 10<temp and temp<=20:
        return "Frio"
    elif 20<temp and temp<=30:
        return "Templado"
    elif 30<temp:
        return "Caluroso"

def pregunta_4(jugador1: str, jugador2: str) -> str:
    """
    Parametros:
        jugador1 (str): eleccion del jugador 1
        jugador2 (str): eleccion del jugador 2
    Retorna:
        str: resultado del juego
    """
    if jugador1=="piedra" and jugador2=="tijera":
        return"Jugador1"
    elif jugador1=="tijera" and jugador2=="papel":
        return "Jugador1"
    elif jugador1=="papel" and jugador2=="piedra":
        return "Jugador1"
    elif jugador2=="piedra" and jugador1=="tijera":
        return"Jugador2"
    elif jugador2=="tijera" and jugador1=="papel":
        return "Jugador2"
    elif jugador2=="papel" and jugador1=="piedra":
        return "Jugador2"
    if jugador1=="piedra" and jugador2=="piedra":
        return"Empate"
    elif jugador1=="tijera" and jugador2=="tijera":
        return "Empate"
    elif jugador1=="papel" and jugador2=="papel":
        return "Empate"
