albumes = []
ingreso = []
cantidad_genero = 0
def leer_opcion():
    print("=========Menú Principal=========")
    print("1. Copias por genero")
    print("2. Búsqueda de albumes por rango de precio")
    print("3. Actualizar precio de álbum")
    print("4. Agregar álbum")
    print("5. Eliminar álbum")
    print("6. Salir")
    print("================================")
    



def agregar_album():
    codigo = input("Ingrese el codigo del album: ").strip()
    titulo = input("Ingrese el titulo del album: ").strip()
    artista = input("Ingrese el nombre del artista: ").strip()
    genero = input("Ingrese el genero del album: ").strip()

    try:
        anio_lanzamiento = int(input("Ingrese el año de lanzamiento: "))

        while anio_lanzamiento <= 0:
            print("Año de lanzamiento no valido solo puede ser numeros enteros positivos")
            anio_lanzamiento = int(input("Ingrese el año de lanzamiento: "))
    except ValueError:
        print("error, año de lanzamiento no valido")


    sello_discografico = input("Ingrese el sello discografico: ").strip()
    
    es_nacional = input("Es nacional S/N: ").lower()
    if es_nacional == "s":
        valido = True
    elif es_nacional == "n":
        valido = False 
    try:
        precio = int(input("Ingrese el precio: "))
        while precio <= 0:
            print("El precio es inferior a 0, ingrese nuevamente")
            precio = int(input("Ingrese el precio: "))

    except ValueError:
        print("Error, precio no valido")

    try:    
        copias = int(input("Ingrese la cantidad de copias: "))
        while copias <= 0:
            print("La cantidad de copias es inferior o igual a 0 , ingrese nuevamente")
            copias = int(input("Ingrese la cantidad de copias: "))

    except ValueError:
        print("Error, copias no validos")


    print("Album agregado")
    ingreso= {
        "Codigo": codigo,
        "Titulo": titulo,
        "Artista": artista,
        "Genero": genero,
        "año lanzamiento":anio_lanzamiento,
        "Sello lanzamiento":sello_discografico,
        "es nacional":valido,
        "Precio":precio,
        "Copias":copias     
        }
    albumes.append(ingreso)
    
    return albumes,precio


def busqueda_album_precio():
    print("Ingreso a busqueda rango precio")

    precio_min = int(input("Ingrese el precio min: "))
    precio_max = int(input("Ingrese el precio max: "))
 

def eliminar_album():
    
    ingreso.remove
    return ingreso
    
    
while True:
    
    try:
        leer_opcion()
        opcion = int(input("ingrese una opcion: "))

        if opcion == 1:
            print("En proceso....")
        elif opcion == 2:
            busqueda_album_precio()
        elif opcion == 3:
            print(albumes)
        elif opcion == 4:
            agregar_album()
            
        elif opcion == 5:
            eliminar_album()
        elif opcion == 6:
            print("Programa finalizado")
            break


    except ValueError:
        print("Error , valor no valido ingrese nuevamente.")
    




    



    