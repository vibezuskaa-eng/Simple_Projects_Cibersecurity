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
