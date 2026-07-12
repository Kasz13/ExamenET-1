def leer_opcion():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de prendas por rango de precio")
    print("3. Actualizar precio de prenda")
    print("4. Agregar prenda")
    print("5. Eliminar prenda")
    print("6. Salir")
    print("=====================================")
    try:
        elegir = int(input("Ingrese opción: "))
        if 1 <= elegir <= 6:
            return elegir
        else:
            print("Debe seleccionar una opción válida")
            return 0
    except ValueError:
        print("Debe seleccionar una opción válida")
        return 0

def unidades_categoria(prendas, bodega, categoria):
    total = 0
    encontrado = False
    for cod, datos in prendas.items():
        if datos[1].lower() == categoria.lower():
            encontrado = True
            if cod in bodega:
                total += bodega[cod][1]
    print(f"El total de unidades disponibles es: {total}")

def busqueda_precio(bodega, prendas, p_min, p_max):
    resultados = []
    for cod, datos in bodega.items():
        if p_min <= datos[0] <= p_max and datos[1] > 0:
            nombre_prenda = prendas[cod][0]
            resultados.append(f"{nombre_prenda}--{cod}")
    if len(resultados) > 0:
        resultados.sort()
        print(f"Las prendas encontradas son: {resultados}")
    else:
        print("No hay prendas en ese rango de precios.")

def buscar_codigo(bodega, codigo):
    for cod in bodega.keys():
        if cod.lower() == codigo.lower():
            return True
    return False

def obtener_codigo_real(bodega, codigo):
    for cod in bodega.keys():
        if cod.lower() == codigo.lower():
            return cod
    return codigo

def actualizar_precio(bodega, codigo, nuevo_precio):
    if buscar_codigo(bodega, codigo):
        cod_real = obtener_codigo_real(bodega, codigo)
        bodega[cod_real][0] = nuevo_precio
        return True
    return False

def val_cod(codigo, prendas):
    if codigo.strip() == "":
        return False
    for cod in prendas.keys():
        if cod.lower() == codigo.lower():
            return False
    return True

def val_nom(nombre):
    return nombre.strip() != ""

def val_cat(categoria):
    return categoria.strip() != ""

def val_tal(talla):
    return talla.strip() != ""

def val_col(color):
    return color.strip() != ""

def val_mat(material):
    return material.strip() != ""

def val_uni(es_unisex):
    return es_unisex.lower() in ['s', 'n']

def val_pre(precio):
    try:
        v = int(precio)
        return v > 0
    except ValueError:
        return False

def val_und(unidades):
    try:
        v = int(unidades)
        return v >= 0
    except ValueError:
        return False

def agregar_prenda(prendas, bodega, codigo, nombre, categoria, talla, color, material, es_unisex, precio, unidades):
    if val_cod(codigo, prendas):
        val_unisex = True if es_unisex.lower() == 's' else False
        prendas[codigo] = [nombre, categoria, talla, color, material, val_unisex]
        bodega[codigo] = [int(precio), int(unidades)]
        return True
    return False

def eliminar_prenda(prendas, bodega, codigo):
    if buscar_codigo(bodega, codigo):
        cod_real = obtener_codigo_real(bodega, codigo)
        prendas.pop(cod_real)
        bodega.pop(cod_real)
        return True
    return False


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

seguir = True

while seguir:
    opcion = leer_opcion()
    
    match opcion:
        case 1:
            categoria = input("Ingrese categoría a consultar: ")
            unidades_categoria(prendas, bodega, categoria)
            
        case 2:
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                    if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                        break
                    else:
                        print("Debe ingresar valores enteros válidos")
                except ValueError:
                    print("Debe ingresar valores enteros")
            busqueda_precio(bodega, prendas, p_min, p_max)
            
        case 3:
            procesar = True
            while procesar:
                codigo = input("Ingrese código de la prenda: ")
                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: "))
                    if nuevo_precio > 0:
                        if actualizar_precio(bodega, codigo, nuevo_precio):
                            print("Precio actualizado")
                        else:
                            print("El código no existe")
                    else:
                        print("El precio debe ser mayor a cero")
                except ValueError:
                    print("Debe ingresar un valor entero")
                
                resp = input("¿Desea actualizar otro precio (s/n)?: ")
                if resp.lower() == 'n':
                    procesar = False
                    
        case 4:
            codigo = input("Ingrese código de la prenda: ")
            nombre = input("Ingrese nombre: ")
            categoria = input("Ingrese categoría: ")
            talla = input("Ingrese talla: ")
            color = input("Ingrese color: ")
            material = input("Ingrese material: ")
            es_unisex = input("¿Es unisex? (s/n): ")
            precio = input("Ingrese precio: ")
            unidades = input("Ingrese unidades: ")
            
            if (val_cod(codigo, prendas) and val_nom(nombre) and val_cat(categoria) and 
                val_tal(talla) and val_col(color) and val_mat(material) and 
                val_uni(es_unisex) and val_pre(precio) and val_und(unidades)):
                
                agregar_prenda(prendas, bodega, codigo, nombre, categoria, talla, color, material, es_unisex, precio, unidades)
                print("Prenda agregada")
            else:
                if not val_cod(codigo, prendas):
                    print("Error: Código vacío o ya existente")
                elif not val_nom(nombre):
                    print("Error: Nombre inválido")
                elif not val_cat(categoria):
                    print("Error: Categoría inválida")
                elif not val_tal(talla):
                    print("Error: Talla inválida")
                elif not val_col(color):
                    print("Error: Color inválido")
                elif not val_mat(material):
                    print("Error: Material inválido")
                elif not val_uni(es_unisex):
                    print("Error: Unisex debe ser s o n")
                elif not val_pre(precio):
                    print("Error: Precio inválido")
                elif not val_und(unidades):
                    print("Error: Unidades inválidas")
                    
        case 5:
            codigo = input("Ingrese código de la prenda a eliminar: ")
            if eliminar_prenda(prendas, bodega, codigo):
                print("Prenda eliminada")
            else:
                print("El código no existe")
                
        case 6:
            print("Programa finalizado.")
            seguir = False