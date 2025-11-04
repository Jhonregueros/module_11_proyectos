# test_frecuencia_palabras.py
# Archivo de pruebas para la función contar_frecuencia_palabras.

import pytest

try:
    # TODO cambia 'solution_m11_ex1' por 'student_code_m11_ex1' si estás usando el código del estudiante.
    # from solution_m11_ex1 import contar_frecuencia_palabras
    from student_code_m11_ex1 import contar_frecuencia_palabras
except ImportError:
    pytest.fail(
        "No se pudo importar la función 'contar_frecuencia_palabras' del archivo 'student_code_m11_ex1.py'.")


def test_texto_simple():
    """Prueba un texto simple."""
    texto = "la casa es la casa"
    esperado = {"la": 2, "casa": 2, "es": 1}
    assert contar_frecuencia_palabras(texto) == esperado


def test_ignora_mayusculas():
    """Prueba que la función no distingue entre mayúsculas y minúsculas."""
    texto = "La casa es LA casa"
    esperado = {"la": 2, "casa": 2, "es": 1}
    assert contar_frecuencia_palabras(texto) == esperado


def test_ignora_puntuacion():
    """Prueba que la función ignora puntos y comas."""
    texto = "Hola, mundo. Hola de nuevo."
    esperado = {"hola": 2, "mundo": 1, "de": 1, "nuevo": 1}
    assert contar_frecuencia_palabras(texto) == esperado


def test_texto_vacio():
    """Prueba con una cadena vacía."""
    assert contar_frecuencia_palabras("") == {}


def test_palabras_unicas():
    """Prueba un texto donde todas las palabras son únicas."""
    texto = "el veloz murcielago hindu"
    esperado = {"el": 1, "veloz": 1, "murcielago": 1, "hindu": 1}
    assert contar_frecuencia_palabras(texto) == esperado


# make this module executable
if __name__ == "__main__":
    # If the tests pass, print a success message
    if pytest.main([__file__]) == 0:
        print("✅ Pruebas pasadas para el ejercicio de variables.")
    # If the tests fail, print an error message
    else:
        print("❌ Error en el código")
        print("Este módulo no se puede ejecutar directamente. Usa pytest para correr las pruebas.")
