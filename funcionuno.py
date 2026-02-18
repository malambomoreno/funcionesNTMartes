# Función para crear una lista de diccionarios
def crear_lista_de_diccionario(cantidadEstudiantes):
    estudiantes = []  # Lista vacía donde se guardarán los diccionarios
    
    for i in range(cantidadEstudiantes):  # Bucle que se repite 'cantidadEstudiantes' veces
        estudiante = {}  # Se crea un diccionario vacío para cada estudiante
        
        # Se piden los datos por teclado y se guardan en el diccionario
        estudiante["id"] = input("id: ")
        estudiante["documento"] = input("documento: ")
        estudiante["esBecado"] = input("Es Becado?: ")
        estudiante["nombre"] = input("nombres: ")
        
        # Se agrega el diccionario del estudiante a la lista
        estudiantes.append(estudiante)
    
    # ⚠️ Aquí hay un error: estás devolviendo solo el último estudiante en vez de la lista completa
    return estudiantes
        