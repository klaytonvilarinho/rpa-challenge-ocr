"""
Funções auxiliares compartilhadas entre os módulos do projeto.
"""
from datetime import datetime


def data_venceu(due_date_str: str) -> bool:
    """
    Recebe uma data no formato 'DD-MM-YYYY' (ex: '25-02-2019').
    Retorna True se essa data já passou ou é hoje.
    Retorna False se ainda está no futuro.
    Usamos isso para filtrar quais faturas entram no CSV.
    """
    # strptime converte a string em objeto de data usando o formato indicado
    data = datetime.strptime(due_date_str, "%d-%m-%Y").date()
    hoje = datetime.today().date()

    # <= significa "menor ou igual a hoje" = vencida ou vence hoje
    return data <= hoje