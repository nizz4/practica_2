def duracion_a_segundos(tiempo_str):
    minutos, segundos = tiempo_str.split(":")
    return int(minutos) * 60 + int(segundos)

def segundos_a_formato(total_segundos):
    m = total_segundos // 60
    s = total_segundos % 60
    return f"{m}m {s}s"