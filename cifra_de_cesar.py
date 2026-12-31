def cesar_cypher(texto: str, deslocament: int, decifrar:bool=False) -> str:
    if decifrar:
        deslocament = -deslocament
    result = []
    for corrente in texto:
        if corrente.isalpha:
            if corrente.isupper():
                c = ord(corrente) - 65 + deslocament
            else:
                c = ord(corrente) - 97 + deslocament
        if c >= 26:
            c = c % 26
        if c == -30:
                c = " "
        else:
            c = chr(c + 65)
    
            result.append(c)
    return ''.join(result)
print(cesar_cypher("abcde", 3))