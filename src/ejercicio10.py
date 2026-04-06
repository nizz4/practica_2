def calcular_ronda(scores):
    totales = {}   
    for participante in scores:
        jueces = scores[participante] 
        total = jueces['judge_1'] + jueces['judge_2'] + jueces['judge_3']
        totales[participante] = total 
    return totales


def obtener_ganador(totales):  
    ganador = max(totales, key=totales.get) 
    return ganador, totales[ganador] 


def ejecutar_ronda(rounds, i, datos):  
    ronda = rounds[i] 
    print(f"\nRonda {i+1} - {ronda['theme']}:")
    totales = calcular_ronda(ronda['scores'])  
    ganador, puntos = obtener_ganador(totales) 
    print(f"Ganador: {ganador} ({puntos} pts)")
    for p in totales:
        datos[p]['total'] += totales[p] 
        datos[p]['rondas'] += 1 
        if totales[p] > datos[p]['mejor']: 
            datos[p]['mejor'] = totales[p]
    datos[ganador]['ganadas'] += 1  
    tabla = list(datos.items()) 
    tabla.sort(key=lambda x: x[1]['total'], reverse=True)
    print("Tabla de posiciones:") 
    for posicion, (nombre, punt) in enumerate(tabla, start=1):
        print(f"{posicion}. {nombre} - {punt['total']} pts") 


def mostrar_final(datos):  
    print("\n=== Tabla de posiciones final ===")
    tabla = list(datos.items())
    tabla.sort(key=lambda x: x[1]['total'], reverse=True)
    for posicion, (nombre, dato) in enumerate(tabla, start=1):
        promedio = dato['total'] / dato['rondas']  
        print(f"{posicion}. {nombre}")  
        print(f" Total: {dato['total']}") 
        print(f" Ganadas: {dato['ganadas']}")
        print(f" Mejor: {dato['mejor']}") 
        print(f" Promedio: {promedio:.2f}")