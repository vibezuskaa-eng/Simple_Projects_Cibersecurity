def cesar_cypher(texto: str, deslocament: int, decifrar:bool=False) -> str:
    if decifrar:
        deslocament = -deslocament
    result = []
    for corrente in texto:
        c = ord(corrente.upper()) - 65 + deslocament

        print(c)
        result.append(corrente)
        
print(cesar_cypher("AA", 3))
print(ord("A"))