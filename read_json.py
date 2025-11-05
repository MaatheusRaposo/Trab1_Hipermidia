import json

# Caminho do arquivo JSON
caminho_arquivo = "castelo.json"

# Abre e lê o arquivo
with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
    data = json.load(arquivo)