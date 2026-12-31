def cesar_cypher(texto: str, deslocament: int, decifrar:bool=False) -> str:
    if decifrar:
        deslocament = -deslocament
    result = []
    for corrente in texto:
        c = ord(corrente.upper()) - 65 + deslocament 
        c.replace("#", "")
        if c >= 26:
            c = c % 26
        c = chr(c + 65)
        
        result.append(c)
    return ''.join(result)
print(cesar_cypher("z a", 3))