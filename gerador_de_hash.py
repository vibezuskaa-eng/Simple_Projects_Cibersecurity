import hashlib
def hash_text(text: str, algorithm: str = "sha256") -> str:
    h = hashlib.new(algorithm)
    h.update(text.encode("utf-8"))
    return h.hexdigest() 
    
def hash_file(caminho: str, algorithm: str = "sha256") -> str:
    h = hashlib.new(algorithm)
    
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(65336), b""):
            h.update(bloco)
        return h.hexdigest()
print(hash_text("euro", "sha256"))
print(hash_file(r"/home/vinicius/Documents/Python/projetos_aleatorios/gerador_de_hash.py", "sha256"))