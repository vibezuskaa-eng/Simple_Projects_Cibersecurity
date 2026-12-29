import hashlib
import hmac
from pathlib import Path
def calcular_hash(caminho_file: str, block_size: int = 65536) -> str:
