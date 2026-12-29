from pathlib import Path
import sqlite3
import bycrypt
banco_dados = Path("/home/vinicius/Documents/Python/Analise_Sistema/Dash_board/banco.sql")
max_tentivas = 3
chave_controle = "padrao"

def verify_integrity_login(sucesso: bool = False) -> bool:
    conexao = sqlite3.conect(banco_dados)
    cursor = conecao.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS controle_tentativas (
            chave TEXT PRIMARY KEY,
            tentativas INTEGER NOT NULL DEFAULT 0,
            bloqueado INTEGER NOT NULL DEFAULT 0
        )
    """)
    cursor.execute(
    "SELECT tentativas, bloqueado FROM controle_tentativas WHERE chave = ?",
        (CHAVE_CONTROLE,),
    )
    linha = cursor.fetchone()
    if linha is None:
        tentativas, bloqueado =  0, 0
        cursor.execute(
            "INSERT INTO controle_tentativas (chave, tentativas, bloqueado) VALUES (?, ?, ?)",
            (CHAVE_CONTROLE, tentativas, bloqueado),
        )
    else: 
        tentativas,bloqueado = linha 
    if bloqueado:
        print(f"bloqueado, atingiu o maximo de {max_tentivas} tentativas")
        conexao.commit()
        conexao.close()
        return True
    if sucesso:
        print("senha correta!")
        cursor.execute(
            "UPDATE controle_tentativas SET tentativas = 0, bloqueado = 0 WHERE chave = ?",
            (CHAVE_CONTROLE,),
        )
        conexao.commit()
        conexao.close()
        return False