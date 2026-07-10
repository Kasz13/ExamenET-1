seguir = True 
prendas = {
    'S001': ['Polera Basica', 'polera', 'M', 'negro', 'algodon', True],
    'S002': ['Jeans Slim', 'pantalon', 'L', 'azul', 'denim', False],
    'S003': ['Chaqueta Urban', 'chaqueta', 'M', 'gris', 'poliester', True],
    'S004': ['Vestido Sol', 'vestido', 'S', 'rojo', 'lino', False],
    'S005': ['Poleron Cozy', 'poleron', 'XL', 'verde', 'algodon', True],
    'S006': ['Camisa Formal', 'camisa', 'M', 'blanco', 'algodon', False]
}

bodega = {
    'S001': [7990, 12],
    'S002': [19990, 0],
    'S003': [29990, 3],
    'S004': [24990, 6],
    'S005': [17990, 8],
    'S006': [14990, 2],
}

def leer_opcion():
    print(f"========== MENÚ PRINCIPAL ========== \n1. Unidades por categoría \n2. Búsqueda de prendas por rango de precio \n3. Actualizar precio de prenda \n4. Agregar prenda \n5. Eliminar prenda \n6. Salir \n=====================================")
    try:
        elegir = int(input("Ingrese una opcion (1-6): "))
    except ValueError:
        print("Entrada Incorrecta")
        return elegir

def unidadescat(prendas):
    cate=input("Ingrese el nombre de la prenda: ").isalpha()
    if cate in prendas:
        catego=("El cdigo de la prenda es:", bodega[2])
    print("Error: La categoria no existe")

def unidades_categoria(categoria):
    print(unidadescat)

def precios(bodega):
    try:
        p_min=int(input("Ingrese el primer precio: "))
        p_max=int(input("Ingrese el segundo precio: "))
    except ValueError:
        print("Debe ingresar valores enteros")

def busqueda_precio(p_min, p_max):  
    print(p_min, p_max)

def act_precio(bodega):
    codigo=int(input("Indique el codigo de la prenda: "))
    if codigo in bodega:
        presio=int(input("Indique el precio a actualizar: "))
        bodega[2]==presio
    else:
        return False

def agr_prenda():
    copdigo = int(input("Ingrese el codigo de la prenda: ").strip())
    nombre = input("Ingrese el nombre: ").strip()
    categoria=input("Ingrese la categoria: ")
    talla=input("Ingrese la talla: ")
    color=input("Ingrese el color: ")
    material=input("Ingrese el material de la prenda: ")
    unisex=input("Es unisex?(s/n)\n")
    if unisex == "s":
        True
    False
    
    precio=int(input("Indique el precio: "))
    if precio < 0:
        print("El numero debe ser mayor a cero: ")
    unidades=int(input("Ingrese la cantidad de unidades: "))
    if unidades < 0:
        print("El numero debe ser mayor a 0")

def eliminar_prenda(codigo):
        codigo=int(input("Indique el codigo de la prenda: "))
        if codigo in bodega:
            codigo.pop in bodega
            True
        False

while seguir:
    leer_opcion()
    match leer_opcion:
        case 1:
            unidades_categoria()
        case 2:
            busqueda_precio()
        case 3:
            act_precio()
        case 4:
            agr_prenda()
        case 5:
            eliminar_prenda()
        case "6":
            print("Cerrando programa...")
            seguir = False
        case _:
            print("Entrada Invalida")