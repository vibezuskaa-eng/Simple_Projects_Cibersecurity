import hashlib
import hmac
from pathlib import Path
def calcular_hash(caminho_file: str, block_size: int = 65536) -> str:
    sha256 = hashlib.sha256()
    file = Path(caminho_file)
    if not file.is_file:
        raise FileNotFoundError(f"Error, file not found! {caminho_file}")
    
    with file.open("rb") as f:
        while bloco := f.read(block_size):
            sha256.update(bloco)

    return sha256.hexdigest()

def verify_integrity(caminho_file: str, delivery_hash:  str) -> bool:
    hash_atual = calcular_hash(caminho_file)
    return hmac.compare_digest(hash_atual.lower(), delivery_hash.strip().lower())
caminho_arquivo = r"/home/vinicius/Documents/Python/projetos_aleatorios/gerador_de_hash.py"
true_hash =  "fadaeef12f2ec8c3a1d28992456a3fd675894b45528dc69b5e3a0dfbecfb4dce"
try:
    if verify_integrity(caminho_arquivo, true_hash):
        print("This file is true!")
    else:
        print("This file has been modified or corrupted")
except Exception as e:
    print(e)