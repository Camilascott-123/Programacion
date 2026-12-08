"""Muestra el intérprete y si es un entorno virtual."""

import sys

print("Intérprete:", sys.executable)
print("¿Entorno virtual?", sys.prefix != sys.base_prefix)

# PRUEBA CON UN ENTORNO VIRTUAL DESDE EL TERMINAL

# 1. Crear una carpeta de prueba y entrar en ella:
# mkdir prueba_entorno
# cd prueba_entorno

# 2. Crear un nuevo entorno virtual:
# python -m venv .venv

# 3. Activar el entorno virtual (CMD):
# .venv\Scripts\activate.bat

# 4. Ejecutar el programa con el entorno activado:
# python ..\UT01_A04.py
# Resultado esperado: entorno virtual: True

# 5. Desactivar el entorno virtual:
# deactivate

# 6. Ejecutar de nuevo el programa:
# python ..\UT01_A04.py
# Resultado esperado: entorno virtual: False

# COMPARACIÓN:
# Con el entorno virtual activado, Python utiliza el entorno de prueba y la comprobación devuelve True.
# Después de desactivarlo, la comprobación devuelve False, siempre que no haya otro entorno virtual activo.
