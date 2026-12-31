def cesar_cypher(texto: str, deslocament: int, decifrar:bool=False) -> str:
    if decifrar:
        deslocament = -deslocament
    result = []
    for corrente in texto:
        if corrente.isalpha():
            if corrente.isupper():
                c = ord(corrente) - 65 + deslocament
                if c >= 26:
                    c = c % 26                
                c = chr(c + 65)    
            else:
                c = ord(corrente) - 97 + deslocament
                if c >= 26:
                    c = c % 26  
                c = chr(c + 97)
            result.append(c)
        else:
            if corrente.isnumeric() or corrente.isspace():
                result.append(corrente)
    return ''.join(result)
def cesar_cypher_descrypter(texto: str, deslocament: int(1), decifrar: bool= False) -> str:
    result = []
    complexity_language =  ["que", "não", "com", "uma", "você", "sim"]
    for corrente, numerico in texto.lower():
        c = ord(corrente) - 97 + deslocament
        if c >= 26:
            c = c % 26  
        c = chr(c + 97)
        if corrente.isalpha and numerico == 3:
            "".join(c)
            if c in complexity_language:
                deslocament = deslocament
            else:
                deslocament += 1

txt = cesar_cypher("abCd e", 3)