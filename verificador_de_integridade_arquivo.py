import hashlib
import hmac
from pathlib import Path
def calcular_hash(caminho_file: str, block_size: int = 65536) -> str:
    sha = hashlib.sha256()
    file = Path(r"/home/vinicius/Documents/Python/projetos_aleatorios/README.md")
    if not file.is_file:
        raise FileNotFoundError("Error, file not found!")
    
    with file.open("rb") as f:
        while bloco := f.read(block_size):
            sha.update(bloco)

    return sha256.hexdigest()

def verify_integrity(caminho_file: str, delivery_hash:  str) -> bool:
    hash_atual = calcular_hash(caminho_file)
    return hmac.compare_digest(hash_atual.lower(), delivery_hash.strip().lower())
