def censurar_basico(texto, spoilers):
    texto_final = texto
    for spoiler in spoilers:
        s = spoiler.strip()
        largo = len(s)
        pos = texto_final.lower().find(s.lower())
        while pos != -1:
            texto_final = texto_final[:pos] + ("*" * largo) + texto_final[pos + largo:]
            pos = texto_final.lower().find(s.lower())
            
    return texto_final