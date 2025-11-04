# --------------------------------------------------------------------------
#          FUNCIÓN PARA CONSTRUIR UN MODELO DE CADENAS DE MARKOV
# --------------------------------------------------------------------------
# Descripción:
# El objetivo es analizar un texto y construir un "modelo de Markov".
# Este modelo es un diccionario donde cada clave es una palabra del texto,
# y su valor es una lista de todas las palabras que aparecen inmediatamente
# después de esa palabra en el texto.
#
# Instrucciones para el estudiante:
# 1. Completa la función `construir_modelo_markov`.
# 2. Limpia y divide el texto en una lista de palabras, igual que en el
#    ejercicio anterior.
# 3. Inicializa un diccionario vacío para el modelo.
# 4. Itera sobre la lista de palabras usando un índice (ej. `for i in range(...)`).
#    Necesitas el índice para poder ver la palabra actual y la siguiente.
#    Asegúrate de que tu bucle no se pase del final de la lista.
# 5. Para cada palabra, tómala como la `palabra_actual` y la siguiente
#    como la `palabra_siguiente`.
# 6. Si `palabra_actual` ya está en el diccionario del modelo, añade la
#    `palabra_siguiente` a su lista de valores.
# 7. Si no está, crea una nueva entrada en el diccionario con la
#    `palabra_actual` como clave y una lista que contenga solo a la
#    `palabra_siguiente` como valor.
# 8. Devuelve el diccionario del modelo.
# --------------------------------------------------------------------------

def construir_modelo_markov(texto):
    """
    Construye un modelo de cadenas de Markov a partir de un texto.

    Args:
      texto (str): La cadena de texto a analizar.

    Returns:
      dict: Un diccionario que representa el modelo de Markov.
    """
    # Limpiar y dividir el texto en palabras

    texto_limpio = texto.lower().replace('.', '').replace(',', '')
    palabras = texto_limpio.split()

    # TODO: Paso 1: Inicializar un diccionario vacío para el modelo.
    
    modelo = {}

    # TODO: Paso 2: Iterar sobre las palabras usando un índice.
    # El bucle debe ir hasta el penúltimo elemento.
    
    for i in range(len(palabras) - 1):
        
    # TODO: Paso 3: Obtener la palabra actual y la siguiente.
        palabra_actual = palabras[i]
        palabra_siguiente = palabras[i+1]

    # TODO: Paso 4: Comprobar si la palabra actual ya está en el modelo.
    
        if palabra_actual in modelo:
          
    # TODO: Paso 5: Si está, añadir la palabra siguiente a su lista.
    
            modelo[palabra_actual].append(palabra_siguiente)

        else:
    
    # TODO: Paso 6: Si no está, crear una nueva entrada.
          modelo[palabra_actual] = [palabra_siguiente]

    # TODO: Paso 7: Devolver el modelo.
    
    return modelo


# --- Bloque para probar tu función ---
if __name__ == "__main__":
    texto_ejemplo = "un pez nada. otro pez tambien nada."
    modelo_resultado = construir_modelo_markov(texto_ejemplo)

    print(f"Texto original: '{texto_ejemplo}'")
    print(f"Modelo de Markov resultante: {modelo_resultado}")
    # Salida esperada: {'un': ['pez'], 'pez': ['nada', 'tambien'], 'nada': ['otro'], 'otro': ['pez'], 'tambien': ['nada']}
# --- Fin del bloque de prueba ---
# --------------------------------------------------------------------------
