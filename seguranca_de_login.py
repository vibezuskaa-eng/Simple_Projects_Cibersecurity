from pathlib import Path
import sqlite3
import bycrypt
banco_dados = r"/home/vinicius/Documents/Python/Analise_Sistema/Dash_board/banco.sql"
conecao = sqlite3.conect(banco_dados)
cursor = conecao.cursor