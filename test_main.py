# test_main.py - Pruebas Unitarias para CRUD de Productos

import pytest
from main import crear_producto, consultar_producto, actualizar_producto, eliminar_producto, productos_db, _reset_db # Importa _reset_db

# Función de setup para asegurar que la base de datos esté limpia antes de cada prueba
@pytest.fixture(autouse=True)
def limpiar_db():
    # Llama a la nueva función de reseteo
    _reset_db()
    # 'yield' permite que la prueba se ejecute
    yield
    # Opcional: limpiar de nuevo al finalizar, aunque autouse es suficiente para reiniciar antes.
    # _reset_db()
def test_crear_producto_exitoso():
    resultado = crear_producto("Teclado", "Mecánico", 75.00, 20)
    assert "Producto creado: ID 1" in resultado
    assert len(productos_db) == 1
    assert productos_db[0]['nombre'] == "Teclado"

def test_crear_producto_error_precio_invalido():
    resultado = crear_producto("Mouse", "Óptico", "invalido", 10)
    assert "Error: Precio o cantidad inválidos" in resultado
    assert len(productos_db) == 0

def test_crear_producto_error_cantidad_negativa():
    resultado = crear_producto("Monitor", "LED", 200.00, -5)
    assert "Error: Precio debe ser positivo y cantidad no negativa" in resultado
    assert len(productos_db) == 0


# --- Pruebas de CONSULTAR (Leer) (Casos Éxito y Error) ---

def test_consultar_producto_existente():
    crear_producto("Webcam", "HD", 50.00, 15)
    resultado = consultar_producto(1)
    assert "Consultado:" in resultado
    assert "Webcam" in resultado

def test_consultar_producto_no_existente():
    resultado = consultar_producto(99)
    assert "no encontrado" in resultado
    
def test_consultar_producto_id_invalido():
    resultado = consultar_producto("a")
    assert "Error: ID debe ser un número entero" in resultado


# --- Pruebas de ACTUALIZAR (Casos Éxito y Error) ---

def test_actualizar_producto_exitoso():
    crear_producto("Router", "WiFi 6", 150.00, 5)
    resultado = actualizar_producto(1, precio=120.00, cantidad=8)
    assert "Producto actualizado: ID 1" in resultado
    
    consulta = consultar_producto(1)
    assert '120.0' in consulta
    assert '8' in consulta

def test_actualizar_producto_no_existente():
    resultado = actualizar_producto(99, nombre="Nuevo Nombre")
    assert "no encontrado" in resultado

def test_actualizar_producto_error_precio_negativo():
    crear_producto("Disco Duro", "SSD 1TB", 100.00, 10)
    resultado = actualizar_producto(1, precio=-50.00)
    assert "Error: El precio debe ser positivo" in resultado
    
    # Verificar que no se haya modificado
    consulta = consultar_producto(1)
    assert '100.0' in consulta


# --- Pruebas de ELIMINAR (Casos Éxito y Error) ---

def test_eliminar_producto_existente():
    crear_producto("Impresora", "Laser", 300.00, 3)
    resultado = eliminar_producto(1)
    assert "Producto eliminado: ID 1 - Impresora" in resultado
    
    consulta = consultar_producto(1)
    assert "no encontrado" in consulta

def test_eliminar_producto_no_existente():
    resultado = eliminar_producto(99)
    assert "no encontrado" in resultado

def test_eliminar_producto_id_invalido():
    resultado = eliminar_producto("xyz")
    assert "Error: ID debe ser un número entero" in resultado