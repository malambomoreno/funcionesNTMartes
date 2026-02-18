# =====================================================
# CONCURSO - GENERADOR DE NOTAS ALEATORIAS
# =====================================================
# Este programa genera una lista de notas aleatorias
# usando la librería 'random' de Python

# Importamos la librería 'random' para generar números aleatorios
import random 

# Generamos un número aleatorio entre 1 y 5 (ambos inclusive)
numeroAleatorio = random.randint(1, 5) 

# Mostramos el número generado en pantalla
print(f"El numero generado fue: {numeroAleatorio}")

# Creamos una lista vacía llamada 'notas' para almacenar las notas
# La lista se crea fuera del ciclo para evitar sobrescribirla
notas = [] 

# Iniciamos un ciclo que se repetirá 10 veces (del 0 al 9)
for i in range(10):
    # Generamos una nota aleatoria entre 1 y 5
    nota = random.randint(1, 5)
    
    # Agregamos la nota a la lista usando el método 'append'
    # append() añade un elemento al final de la lista
    notas.append(nota)

# =====================================================
# PROBANDO LOS MÉTODOS DE LAS LISTAS (LIST METHODS)
# =====================================================

#Método insert(posicion, elemento): Inserta un elemento en la posición especificada.
#En este caso, insertamos el número 45 en el índice 2 de la lista.
notas.insert(2, 45)

#Método remove(elemento): Elimina la primera aparición del elemento especificado.
#Si el elemento no existe, genera un error.
#notas.remove(2)

#Método pop([indice]): Elimina y devuelve el elemento en la posición especificada.
#Si no se indica índice, elimina el último elemento.
#notas.pop(0)

#Imprimimos la lista completa para ver los cambios
#print(notas)

#Método sort([reverse=True]): Ordena los elementos de la lista.
#reverse=True indica orden descendente (mayor a menor).
#notas.sort(reverse=True)

#Método index(elemento): Devuelve el índice de la primera aparición del elemento.
#valor = notas.index(45)

#Imprimimos el valor del índice obtenido
#print(valor)




