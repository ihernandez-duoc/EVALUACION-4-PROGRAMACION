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
def mostrar_menu():
    #solo imprime el menú con las 6 opciones, no retorna nada
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar paciente")
    print("2. Buscar paciente")
    print("3. Eliminar paciente")
    print("4. Actualizar estado")
    print("5. Mostrar pacientes")
    print("6. Salir")
   


def leer_opción():
    while True:
        texto = input("Seleccione una opción (1-6): ").strip()
        if texto.isdigit() and 1 <= int(texto) <= 6:
            return int(texto)
        print("Opción inválida. Debe ingresar un número entre 1 y 6.")
#Repite hasta que el usuario ingrese un número del 1 al 6. 
#isdigit comprueba que sean solo dígitos, así no se cae con letras.
#Cuando es válido, return entrega el número y sale del ciclo.

def agregar_paciente(pacientes):
    nombre = input("Nombre del paciente: ")
    texto_edad = input("Edad: ")
    texto_temperatura = input("Temperatura: ")
    #a continuación, se validan los datos ingresados como texto. Si alguno no es válido, se muestra un mensaje de error y no se registra al paciente.
    datos_validos = True
    if not validar_nombre(nombre):
            print("Error: el nombre no puede estar vacío ni ser solo espacios.")
            datos_validos = False
            
    if not validar_edad(texto_edad):
            print("Error: la edad debe ser un número entero mayor que cero.")
            datos_validos = False
    if not validar_temperatura(texto_temperatura):
            print("Error: la temperatura debe ser un número entre 35.0 y 42.0.")
            datos_validos = False
    ##Parte validando que todo está bien. Cada validación que falla muestra su mensaje  y cambia datos_validos a False.
    if not datos_validos:
            print("No se registró al paciente.")
            return
        #Si algo falló, avisa y sale de la función sin agregar nada.
    
    paciente = {
            "nombre": nombre.strip(),
            "edad": int(texto_edad),
            "temperatura": float(texto_temperatura.replace(",", ".")),
            "atendido": False,
        }
    pacientes.append(paciente)
    print("Paciente registrado correctamente.")
    #Si todo es válido, crea el diccionario con los tipos correctos y atendido en False. Luego lo agrega a la lista con append.