# --------------------------------------------------------------------------
#          FUNCIÓN PARA CONTAR LA FRECUENCIA DE PALABRAS EN UN TEXTO
# --------------------------------------------------------------------------
# Descripción:
# El objetivo es crear una función que analice una cadena de texto y cuente
# cuántas veces aparece cada palabra. El análisis no debe distinguir entre
# mayúsculas y minúsculas y debe ignorar la puntuación básica.
#
# Instrucciones para el estudiante:
# 1. Completa la función `contar_frecuencia_palabras`.
# 2. Primero, "limpia" el texto: conviértelo todo a minúsculas usando `.lower()`.
# 3. Elimina la puntuación común (como puntos y comas) usando `.replace()`.
# 4. Divide el texto limpio en una lista de palabras usando `.split()`.
# 5. Inicializa un diccionario vacío para almacenar las frecuencias.
# 6. Itera sobre cada `palabra` en la lista de palabras.
# 7. Si la palabra ya es una clave en el diccionario, incrementa su valor.
#    Si no, añádela al diccionario con un valor de 1.
# 8. Devuelve el diccionario de frecuencias.
# --------------------------------------------------------------------------

def contar_frecuencia_palabras(texto):
    """
    Analiza un texto y cuenta la frecuencia de cada palabra.

    Args:
      texto (str): La cadena de texto a analizar.

    Returns:
      dict: Un diccionario con las palabras como claves y sus frecuencias como valores.
    """
    # TODO: Paso 1 y 2: Limpiar el texto (minúsculas y sin puntuación).
    
    texto_limpio =  texto.lower()
    for simbolo in [".", ",", ";", ":", "!", "?", "¿", "¡"]:
        texto_limpio = texto_limpio.replace(simbolo, "")

    # TODO: Paso 3: Dividir el texto en una lista de palabras.
    
    palabras =  texto_limpio.split()

    # TODO: Paso 4: Inicializar un diccionario vacío.
    
    frecuencias = {}

    # TODO: Paso 5: Iterar sobre la lista de palabras.
    # for palabra in ...:
    # TODO: Paso 6: Actualizar el diccionario de frecuencias.
    # if palabra in ...:
    #     frecuencias[palabra] += 1
    # else:
    #     frecuencias[palabra] = 1

    for palabra in palabras:
        if palabra in frecuencias:
            frecuencias[palabra] += 1
        else:
            frecuencias[palabra] = 1

    # TODO: Paso 7: Devolver el diccionario.
    
    return frecuencias


# --- Bloque para probar tu función ---
if __name__ == "__main__":
    texto_ejemplo = "Hola mundo, hola a todos. Este es un MUNDO de prueba."
    resultado = contar_frecuencia_palabras(texto_ejemplo)

    print(f"Texto original: '{texto_ejemplo}'")
    print(f"Diccionario de frecuencias de palabras: {resultado}")
    # Salida esperada: {'hola': 2, 'mundo': 2, 'a': 1, 'todos': 1, 'este': 1, 'es': 1, 'un': 1, 'de': 1, 'prueba': 1}
# --- Fin del bloque de prueba ---
