#tp 6_EstructurasComplejas.py 
#todo en un  solo archivo .py (puede funcionar pero es horrible)


precios_frutas = {'Banana': 1200, 'Anana': 2500, 'Melon': 3000, 'Uva': 
1450}

#agregrar frutas
precios_frutas ['Naranja'] = 1200
precios_frutas ['Manzana'] = 1500
precios_frutas ['Pera'] = 2300

#actualiazar precios
precios_frutas ['Banana'] = 1330
precios_frutas ['Manzana'] = 1700
precios_frutas ['Melon']= 2800

#mostrar el diccionario
print(precios_frutas)

#mostrar listado de frutas 
"""filta unicamente las keys del diccionario y las mustra en una lista ()"""
frutas = list(precios_frutas.keys())
print(frutas)

#4)  programa que permita almacenar y consultar números telefónicos.

# El programa debe permitir al usuario agregar nuevos números telefónicos asociados a un nombre,
"""solicitar al usuario el nombre y el numero telefonico, y almacenarlos en un diccionario."""


# Crear diccionario vacío
agenda = {}

# Cargar 5 contactos
for i in range(5):
    nombre = input(f"Ingresa el nombre del contacto {i+1}: ") 
    #falta hacer filtros para que no permita numeros, nombres vacios , repetidos, etc
     
    numero = input(f"Ingresa el numero de {nombre}: ")
    #falta validar que el numero sea numerico y tenga una cantidad adecuada de digitos

    agenda[nombre] = numero  # Guardar en el diccionario

print("\n Agenda cargada correctamente.\n")

# Consultar un contacto
consulta = input("Ingresa el nombre del contacto que queres buscar: ")

# Verificar si existe
if consulta in agenda:
    print(f"El numero de {consulta} es: {agenda[consulta]}")
else:
    print(f"No se encontro ningun contacto llamado {consulta}.")


#---------------------------------------------------------
##5) Programa que solicite al usuario ingresar una frase 

def analizar_frase():
    """Solicita una frase e imprime las palabras unicas y la cantidad de repeticiones"""

    # Pedir frase al usuario
    frase = input("Ingresar una frase: ").lower()#se convierte a minusculas para evitar duplicados por mayusculas pordria convertirse tambien a mayusculas tambien  
    #falta validar que la frase no este vacia, que las palabras sean correctas, etc etc etc


    # Separar la frase en palabras (lista)
    palabras = frase.split()


    # Crear un conjunto (set) con palabras unicas
    palabras_unicas = set(palabras) #filtra las palabras repetidas automaticamente

    # Crear un diccionario con el conteo de palabras
    contador_palabras = {}
    for palabra in palabras:
        if palabra in contador_palabras:
            contador_palabras[palabra] += 1
        else:
            contador_palabras[palabra] = 1

    # Mostrar resultados
    print("\n Palabras unicas:")
    print(palabras_unicas)

    print("\n Cantidad de veces que aparece cada palabra:")
    print(contador_palabras)

    
    #llamar a la funcion
analizar_frase()

#---------------------------------------------------------
#6) Permití ingresar los nombres de 3 alumnos, y para cada uno una tupla de 3 notas.Luego, mostrá el promedio de cada alumno.

def promedios_alumnos():
    """Permite ingresar 3 alumnos, cada uno con una tupla de 3 notas, y muestra su promedio."""
    
    alumnos = {}  # Diccionario: clave = nombre, valor = tupla de notas

    # Cargar los datos de los alumnos
    for i in range(3): # limitante de solicitudes
        nombre = input(f"Ingresar el nombre del alumno {i+1}: ")
        #falta validar para que no se ingrese vacio y caracteres validos


        # Ingresar tres notas
        notas = []
        for j in range(3): #limitante de cantidad de notas
            nota = float(input(f"Ingresar la nota {j+1} de {nombre}: "))
            notas.append(nota)
        #falta validar que se ingresen solo numeros y valores validos
        
        # Convertir la lista de notas en tupla y guardarla
        alumnos[nombre] = tuple(notas)

    # Mostrar promedios
    print("\n Promedios de los alumnos:\n")
    for nombre, notas in alumnos.items():
        promedio = sum(notas) / len(notas)
        print(f"{nombre}: {promedio:.2f}")

#llamar a la funcion
promedios_alumnos()

# 7 ) Dado dos sets de números, representando dos listas de estudiantes que aprobaron Parcial 1 y Parcial 2:

def analizar_aprobados():
    """Analiza dos sets de estudiantes y muestra distintos resultados segun los parciales aprobados."""

    #se puso asi porque decia "dado dos sets" pero habria que pedirlos al usuario para que sea mas dinamico
    # o mejor aun se podria hacer con los valores y con los nombres de alumnos ya ingresados en el punto 6
    # Crear conjuntos con los alumnos que aprobaron cada parcial
    parcial1 = {"Ana", "Luis", "Marta", "Pedro", "Sofia"} #sin orden
    parcial2 = {"Marta", "Pedro", "Juan", "Lucia", "Sofia"}

    #  Estudiantes que aprobaron ambos parciales 
    ambos = parcial1 & parcial2 #es decir los que figuren en ambos set

    #  Estudiantes que aprobaron solo uno 
    #que figuren solo en uno de slos sets
    solo_uno = parcial1 ^ parcial2

    #  Estudiantes que aprobaron al menos uno (hay que unir ambos parciales)
    al_menos_uno = parcial1 | parcial2

    # Mostrar resultados
    print(" Estudiantes que aprobaron ambos parciales:")
    print(ambos)

    print("\n Estudiantes que aprobaron solo uno de los dos:")
    print(solo_uno)

    print("\n Estudiantes que aprobaron al menos un parcial (sin repetir):")
    print(al_menos_uno)


    #llamar a la funcion
analizar_aprobados()

#---------------------------------------------------------
#8) Armar un diccionario donde las claves sean nombres de productos y los valores su stock.


def consultar_stock(stock):
    producto = input("Ingresar el nombre del producto a consultar: ").strip().capitalize()
    if producto in stock:
        print(f"{producto} tiene {stock[producto]} unidades.")
    else:
        print(f"{producto} no esta en el inventario.")

def agregar_unidades(stock):
    producto = input("Producto al que quiere agregar unidades: ").strip().capitalize()
    if producto in stock:
        while True:
            try:
                cant = int(input("Cantidad a agregar (numero entero): "))
                if cant < 0:
                    print("Ingresar un numero positivo.")
                    continue
                break
            except ValueError:
                print("Entrada invalida. Ingresa un numero entero.")
        stock[producto] += cant
        print(f"Se agregaron {cant} unidades. Nuevo stock de {producto}: {stock[producto]}")
    else:
        print(f"{producto} no existe en el inventario.")

def agregar_producto_nuevo(stock):
    producto = input("Nombre del nuevo producto: ").strip().capitalize()
    if producto in stock:
        print(f"{producto} ya existe. Stock actual: {stock[producto]}")
        return
    while True:
        try:
            cantidad_inicial = int(input(f"Ingresa la cantidad inicial para {producto}: "))
            if cantidad_inicial < 0:
                print("Ingresar un numero positivo.")
                continue
            break
        except ValueError:
            print("Entrada invalida. Ingresar un numero entero.")
    stock[producto] = cantidad_inicial
    print(f"Producto {producto} agregado con {cantidad_inicial} unidades.")


def menu_stock():
    stock = {
        "Manzanas": 50,
        "Bananas": 30,
        "Peras": 20
    }

    while True:
        print("\n--- Menu de Stock ---")
        print("1. Mostrar stock")
        print("2. Consultar producto")
        print("3. Agregar unidades a producto existente")
        print("4. Agregar nuevo producto")
        print("5. Salir")
        opcion = input("Elegir una opcion: ").strip()

        if opcion == "1":
            print("\nStock actual:")
            for producto, cantidad in stock.items():
                print(f"{producto}: {cantidad}")
        elif opcion == "2":
            consultar_stock(stock)
        elif opcion == "3":
            agregar_unidades(stock)
        elif opcion == "4":
            agregar_producto_nuevo(stock)
        elif opcion == "5":
            print("Saliendo...")
            break
        else:
            print("Opcion invalida. Intentar de nuevo.")

#llamar a las funciones mediante menu 

menu_stock()

#---------------------------------------------------------
#9) Creae una agenda donde las claves sean tuplas de (dia, hora) y los valores sean eventos.

#cada tupla es inmutable por lo que sirve como clave en un diccionario
agenda = {
    ("Lunes", "10:00"): "Reunion de trabajo",
    ("Martes", "14:00"): "Clases de Python",
    ("Viernes", "18:00"): "Gimnasio"
}

print(agenda)


dia = input("Ingresar el dia: ").capitalize()
hora = input("Ingresar la hora (HH:MM): ")
#validar entradas para dia
#validar entrada para hora y dar formato correcto

if (dia, hora) in agenda:
    print(f"Ya hay un evento: {agenda[(dia, hora)]}")
else:
    print("No hay eventos en ese horario.")

print("\nAgenda completa:")
for (dia, hora), evento in agenda.items():
    print(f"{dia} a las {hora}: {evento}")


    #---------------------------------------------------------
#10) Dado un diccionario que mapea nombres de países con sus capitales, construí un nuevo diccionario donde:Las capitales sean las claves.Los países sean los valores.

paises = {
    "Argentina": "Buenos Aires",
    "Chile": "Santiago",
    "Uruguay": "Montevideo",
    "Paraguay": "Asuncion",
    "Brasil": "Brasilia"
}

capitales = {capital: pais for pais, capital in paises.items()}

print("Diccionario original:")
print(paises)

print("\nDiccionario invertido:")
print(capitales)
