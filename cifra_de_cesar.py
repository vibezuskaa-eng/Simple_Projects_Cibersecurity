def cesar_cypher(texto: str, deslocament: int, decifrar: bool = False) -> str:
    if decifrar:
        deslocament = -deslocament

    result = []

    for corrente in texto:
        if corrente.isalpha() and corrente.isascii():
            if corrente.isupper():
                c = (ord(corrente) - 65 + deslocament) % 26
                c = chr(c + 65)
            else:
                c = (ord(corrente) - 97 + deslocament) % 26
                c = chr(c + 97)

            result.append(c)

        elif corrente.isnumeric() or corrente.isspace() or corrente.isalpha():
            result.append(corrente)

    return ''.join(result)


def cesar_cypher_descrypter(texto: str) -> str:
    complexity_language = ["que", "não", "com", "uma", "você", "sim"]

    resultados = []

    for deslocamento in range(1, 26):
        tentativa = cesar_cypher(texto, deslocamento, decifrar=True)

        palavras = tentativa.lower().split()

        pontuacao = 0

        for palavra in palavras:
            if palavra in complexity_language:
                pontuacao += 1

        resultados.append((pontuacao, deslocamento, tentativa))

    melhor = max(resultados, key=lambda item: item[0])

    return melhor[2]

txt = cesar_cypher("A rotina nas grandes cidades costuma seguir um ritmo acelerado. Logo cedo, as ruas ficam cheias de pessoas indo para o trabalho ou para a escola, enquanto o comércio começa a abrir as portas. O barulho do trânsito se mistura com as conversas nos pontos de ônibus e nas padarias."
"Ao longo do dia, cada um tenta dar conta de seus compromissos e resolver os imprevistos que surgem pelo caminho. Apesar da pressa, muita gente ainda encontra tempo para uma pausa rápida para o café ou para trocar algumas palavras com colegas e vizinhos."
"Quando a noite chega, o movimento diminui aos poucos. As luzes das casas e dos prédios se acendem, e a cidade ganha um clima mais calmo, marcando o fim de mais um dia comum e o preparo para o próximo.", 
8)
print("Criptografado:", txt)

print("Descriptografado:", cesar_cypher_descrypter(txt))
