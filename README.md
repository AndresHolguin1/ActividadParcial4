# Proyecto CRUD básico en Python

Este proyecto contiene un ejemplo sencillo de funciones para agregar, eliminar, modificar y consultar elementos en un diccionario, junto con pruebas automatizadas usando pytest.

## Requisitos
- Python 3.7 o superior
- pip



## Creación y activación de entorno virtual (Windows)

1. Abre una terminal en la carpeta del proyecto.

2. Ejecuta el siguiente comando para crear el entorno virtual:

```
python -m venv .venv
```


3. Activa el entorno virtual con:

```
.venv\Scripts\activate
```

## Instalación de dependencias

Con el entorno virtual activado, instala las dependencias:

```
pip install -r requirements.txt
```

## Estructura de archivos
- `main.py`: Funciones CRUD básicas.
- `test_main.py`: Pruebas unitarias con pytest.

## Ejecución de pruebas

Para ejecutar los tests, usa el siguiente comando en la terminal:

```
pytest --maxfail=1 --disable-warnings -v
```

## Uso de las funciones

Puedes importar y usar las funciones en tu propio código, por ejemplo:

```python
from main import agregar, eliminar, modificar, consultar

print(agregar('clave', 'valor'))
print(consultar('clave'))
print(modificar('clave', 'nuevo_valor'))
print(eliminar('clave'))
```

---

