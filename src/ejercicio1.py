def contar_lineas(texto):
    return texto.strip().split('\n')

def total_palabras(lineas):
    return sum(len(linea.split()) for linea in lineas)

def promedio_palabras_linea(total_palabras, total_lineas):
    return total_palabras / total_lineas if total_lineas > 0 else 0

def lineas_palabras_encima_promedio(lineas, promedio):
    return [linea for linea in lineas if len(linea.split()) > promedio]