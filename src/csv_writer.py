"""
Responsável por gravar o CSV de saída com os dados das faturas processadas.
O formato segue exatamente o example.csv especificado no desafio.
"""
import csv
from pathlib import Path

CABECALHO = ["ID", "DueDate", "InvoiceNo", "InvoiceDate", "CompanyName", "TotalDue"]

def salvar_csv(dados: list, caminho: Path) -> None:
    """
    Recebe a lista de dicionários com os dados extraídos e salva em CSV.
    O formato deve ser exatamente igual ao example.csv do desafio.
    newline='' é obrigatório no Windows para não gerar linhas em branco extras.
    """
    with open(caminho, "w", newline="", encoding="utf-8") as arquivo:
        writer = csv.DictWriter(arquivo, fieldnames=CABECALHO)
        writer.writeheader()   # Escreve a primeira linha com os nomes das colunas
        writer.writerows(dados)  # Escreve todas as linhas de dados