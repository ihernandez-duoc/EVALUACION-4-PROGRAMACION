def validar_nombre(nombre):
    #la validación de nombre retorna True o False y no imprime nada.
    return nombre.strip() != ""
#strip quita los espacios de los bordes. Si después de quitarlos queda texto, el nombre es válido. Un nombre vacío o de solo espacios da False


def validar_edad(texto_edad):
    try:
        edad = int(texto_edad)
    except ValueError:
        return False
    return edad > 0
#Intenta convertir el texto a entero. Si no se puede , int lanza ValueError y retorna False. Si es que funciona, es válida solo si es mayor que 0.

def validar_temperatura(texto_temperatura):
    try:
        temperatura = float(texto_temperatura.replace(",", "."))
    except ValueError:
        return False
    return 35.0 <= temperatura <= 42.0
#en este caso, la función tiene el mismo propósito que el anterior def de la edad
#El replace permite escribir "36,5" con coma. Es válida solo si está entre 35.0 y 42.0, incluidos.