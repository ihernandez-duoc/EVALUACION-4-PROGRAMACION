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
    def buscar_paciente(pacientes, nombre):
        for posición in range(len(pacientes)):
            if pacientes[posición]["nombre"] == nombre:
                return posición
    return -1
#Recorre las posiciones de la lista. Si el nombre coincide exactamente, retorna esa posición. Si termina el ciclo sin encontrarlo, retorna -1.

def eliminar_paciente(pacientes):
    nombre = input("Nombre del paciente a eliminar: ")
    posición = buscar_paciente(pacientes, nombre)
    if posición != -1:
        pacientes.pop(posición)
        print(f"Paciente '{nombre}' eliminado correctamente.")
    else:
        print(f"El paciente '{nombre}' no se encuentra registrado.")
#Pide el nombre y llama a la búsqueda, sin repetir su lógica. 
#Si la posición es válida, pop elimina ese elemento. Si no, muestra el mensaje exacto del enunciado: El paciente 'nombre' no se encuentra registrado.
def actualizar_estado(pacientes):
    for paciente in pacientes:
        if paciente["temperatura"] <= 37.0:
            paciente["atendido"] = True
        else:
            paciente["atendido"] = False
#Recorre todos los pacientes. Si la temperatura es 37.0 o menos, atendido pasa a True; si es mayor, queda en False.

def texto_estado(paciente):
    if paciente["atendido"]:
        return "ATENDIDO"
    return "REQUIERE ATENCIÓN"
#Función auxiliar. Retorna "ATENDIDO" si atendido es True y "REQUIERE ATENCIÓN" si no. 
#Así el texto del estado queda separado de la lógica de mostrar.
def mostrar_pacientes(pacientes):
    actualizar_estado(pacientes)
    print("\n=== LISTA DE PACIENTES ===\n")
    if len(pacientes) == 0:
        print("No hay pacientes registrados.")
        return
    for paciente in pacientes:
        print(f"Nombre: {paciente['nombre']}")
        print(f"Edad: {paciente['edad']}")
        print(f"Temperatura: {paciente['temperatura']}")
        print(f"Estado: {texto_estado(paciente)}")
        
#Primero actualiza los estados, como pide el enunciado. 
#Si la lista está vacía, avisa y sale.
#Si no, recorre la lista e imprime los datos de cada paciente con el formato pedido, y el separador al final.


def main():
    pacientes = []
    opción = 0
#Crea la lista vacía, que existe durante toda la ejecución. opción parte en 0 solo para que el ciclo arranque.
    while opción != 6:
        mostrar_menu()
        opción = leer_opción()
#El ciclo se repite hasta que el usuario elija 6. En cada vuelta muestra el menú y lee la opción.
        if opción == 1:
            agregar_paciente(pacientes)
        elif opción == 2:
            #Según la opción, llama a la función correspondiente y le pasa la lista como argumento.
            #En la opción 2, el programa principal pide el nombre, llama a buscar_paciente y decide qué hacer con el resultado.
            #Si la posición no es -1, muestra la posición y los datos de pacientes. si es -1, muestra "no se encuentra registrado".
            nombre = input("Nombre del paciente a buscar: ")
            posición = buscar_paciente(pacientes, nombre)
            if posición != -1:
                paciente = pacientes[posición]
                print(f"Paciente encontrado en la posición {posición}:")
                print(f"Nombre: {paciente['nombre']}")
                print(f"Edad: {paciente['edad']}")
                print(f"Temperatura: {paciente['temperatura']}")
                print(f"Atendido: {paciente['atendido']}")
            else:
                print(f"El paciente '{nombre}' no se encuentra registrado.")
        elif opción == 3:
            eliminar_paciente(pacientes)
            #La opción 3 llama a eliminar_paciente y no hace nada más. La función ya se encarga de pedir el nombre y mostrar los mensajes correspondientes.
        elif opción == 4:
            actualizar_estado(pacientes)
            print("Estados actualizados.")
            #La opción 4 llama a actualizar_estado y avisa que se actualizó. La opción 6 muestra la despedida, y como opción vale 6, el ciclo termina.
        elif opción == 5:
            mostrar_pacientes(pacientes)
            #La opción 5 llama a mostrar_pacientes y no hace nada más. La función ya se encarga de mostrar la lista o el mensaje de que está vacía.
        elif opción == 6:
            print("Gracias por usar el sistema. Vuelva Pronto")
            #La opción 6 muestra la despedida, y como opción vale 6, el ciclo termina.


main()
#Esta línea inicia el programa.sin esta línea, el programa no hace nada. Se llama a main() y se ejecuta todo lo que está dentro de esa función.