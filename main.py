# main.py - CRUD de Productos

# ====================================================================
# CORRECCIÓN SONARQUBE: Definición de la constante para evitar duplicación (Principio DRY)
# ====================================================================
ERROR_ID_NO_ENTERO = "Error: ID debe ser un número entero."
# ====================================================================

# La lista de productos se almacena en memoria.
# Usamos una lista de diccionarios, donde cada diccionario es un producto.
productos_db = []
# Contador para generar IDs únicos automáticamente (simple)
next_id = 1

def _reset_db():
    """Función para reiniciar el estado global de la base de datos."""
    global productos_db
    global next_id
    productos_db.clear()
    next_id = 1
    return "Database reset"

def _obtener_indice_por_id(id_producto):
    """Función auxiliar para encontrar el índice de un producto por su ID."""
    for i, producto in enumerate(productos_db):
        if producto['id'] == id_producto:
            return i
    return -1

# --- Operaciones CRUD ---

def crear_producto(nombre, descripcion, precio, cantidad):
    """
    Crea un nuevo producto y lo agrega a la base de datos.
    El ID se genera automáticamente.
    """
    global next_id
    
    try:
        precio = float(precio)
        cantidad = int(cantidad)
    except (ValueError, TypeError):
        return "Error: Precio o cantidad inválidos."

    if precio <= 0 or cantidad < 0:
        return "Error: Precio debe ser positivo y cantidad no negativa."
    
    nuevo_producto = {
        'id': next_id,
        'nombre': nombre,
        'descripcion': descripcion,
        'precio': precio,
        'cantidad': cantidad
    }
    productos_db.append(nuevo_producto)
    next_id += 1
    return f"Producto creado: ID {nuevo_producto['id']} - {nombre}"

def consultar_producto(id_producto):
    """
    Consulta un producto por su ID.
    Retorna el diccionario del producto o un mensaje de error.
    """
    try:
        id_producto = int(id_producto)
    except ValueError:
        return ERROR_ID_NO_ENTERO  # <--- CORREGIDO
        
    for producto in productos_db:
        if producto['id'] == id_producto:
            return f"Consultado: {producto}"
    return f"Producto con ID {id_producto} no encontrado."

def actualizar_producto(id_producto, nombre=None, descripcion=None, precio=None, cantidad=None):
    """
    Actualiza la información de un producto existente por su ID.
    """
    try:
        id_producto = int(id_producto)
    except ValueError:
        return ERROR_ID_NO_ENTERO  # <--- CORREGIDO
        
    indice = _obtener_indice_por_id(id_producto)
    
    if indice == -1:
        return f"Producto con ID {id_producto} no encontrado."

    producto = productos_db[indice]
    
    if nombre is not None:
        producto['nombre'] = nombre
    if descripcion is not None:
        producto['descripcion'] = descripcion
    if precio is not None:
        try:
            nuevo_precio = float(precio)
            if nuevo_precio <= 0:
                return "Error: El precio debe ser positivo."
            producto['precio'] = nuevo_precio
        except (ValueError, TypeError):
            return "Error: Precio inválido."
            
    if cantidad is not None:
        try:
            nueva_cantidad = int(cantidad)
            if nueva_cantidad < 0:
                return "Error: La cantidad no puede ser negativa."
            producto['cantidad'] = nueva_cantidad
        except (ValueError, TypeError):
            return "Error: Cantidad inválida."

    return f"Producto actualizado: ID {id_producto}"

def eliminar_producto(id_producto):
    """
    Elimina un producto por su ID.
    """
    global productos_db
    
    try:
        id_producto = int(id_producto)
    except ValueError:
        return ERROR_ID_NO_ENTERO  # <--- CORREGIDO
        
    indice = _obtener_indice_por_id(id_producto)
    
    if indice != -1:
        nombre_eliminado = productos_db[indice]['nombre']
        del productos_db[indice]
        return f"Producto eliminado: ID {id_producto} - {nombre_eliminado}"
        
    return f"Producto con ID {id_producto} no encontrado."

if __name__ == "__main__":
    # Ejemplos de uso
    print("--- Demostración CRUD ---")
    
    # Crear
    print(crear_producto("Laptop A", "Potente laptop", 1200.50, 10))
    print(crear_producto("Monitor B", "Monitor 4K", 350.99, 5))
    
    # Consultar (Leer)
    print(consultar_producto(1))
    print(consultar_producto(3)) # No existe
    
    # Actualizar
    print(actualizar_producto(2, precio=300.00, cantidad=8))
    print(consultar_producto(2))
    print(actualizar_producto(99, precio=10.00)) # No existe
    
    # Eliminar
    print(eliminar_producto(1))
    print(consultar_producto(1))
    print(eliminar_producto(99)) # No existe