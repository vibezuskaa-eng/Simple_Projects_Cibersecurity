import sqlite3
from pathlib import Path

BANCO_DADOS = Path("/home/vinicius/Documents/Python/Analise_Sistema/Dash_board/banco.sql")
MAX_TENTATIVAS = 3


def verify_integrity_login(chave: str = "padrao", falhou: bool = False) -> bool:
    """Atualiza tentativas no SQLite, imprime se bloquear e retorna True se estiver bloqueado."""
    conexao = sqlite3.connect(BANCO_DADOS)
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS controle_tentativas (
            chave TEXT PRIMARY KEY,
            tentativas INTEGER NOT NULL DEFAULT 0,
            bloqueado INTEGER NOT NULL DEFAULT 0
        )
    """)

    cursor.execute(
        "SELECT tentativas, bloqueado FROM controle_tentativas WHERE chave = ?",
        (chave,),
    )
    linha = cursor.fetchone()

    if linha is None:
        tentativas, bloqueado = 0, 0
        cursor.execute(
            "INSERT INTO controle_tentativas (chave, tentativas, bloqueado) VALUES (?, ?, ?)",
            (chave, tentativas, bloqueado),
        )
    else:
        tentativas, bloqueado = linha

    if bloqueado:
        print(f"[BLOQUEADO] Chave '{chave}' atingiu o limite de {MAX_TENTATIVAS} tentativas.")
        conexao.commit()
        conexao.close()
        return True

    if not falhou:
        cursor.execute(
            "UPDATE controle_tentativas SET tentativas = 0, bloqueado = 0 WHERE chave = ?",
            (chave,),
        )
        conexao.commit()
        conexao.close()
        return False

    tentativas += 1
    if tentativas >= MAX_TENTATIVAS:
        bloqueado = 1
        print(f"[BLOQUEADO] Chave '{chave}' bloqueada após {tentativas}/{MAX_TENTATIVAS} tentativas.")
    else:
        print(f"[TENTATIVA] Chave '{chave}': {tentativas}/{MAX_TENTATIVAS}.")

    cursor.execute(
        "UPDATE controle_tentativas SET tentativas = ?, bloqueado = ? WHERE chave = ?",
        (tentativas, bloqueado, chave),
    )
    conexao.commit()
    conexao.close()
    return bool(bloqueado)


if __name__ == "__main__":
    esta_bloqueado = verify_integrity_login(chave="teste", falhou=True)
    print("Bloqueado:", esta_bloqueado)
