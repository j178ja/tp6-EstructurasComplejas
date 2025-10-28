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
#5) Programa que solicite al usuario ingresar una frase 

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
