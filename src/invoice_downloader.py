"""
Baixa as imagens de fatura a partir das URLs coletadas na tabela do site.
"""
import requests
from pathlib import Path


def baixar_fatura(url: str, pasta_destino: Path) -> Path:
    """
    Faz o download da fatura a partir da URL e salva na pasta indicada.
    Retorna o caminho completo do arquivo salvo (usado depois pelo OCR).
    """
    # requests.get faz uma requisição HTTP GET — como abrir o link no navegador
    resposta = requests.get(url, timeout=15)

    # raise_for_status: lança um erro claro se o download falhar (ex: link quebrado)
    resposta.raise_for_status()

    # Extrai o nome do arquivo da URL: ".../invoice_abc.png" → "invoice_abc.png"
    nome_arquivo = url.split("/")[-1]

    caminho = pasta_destino / nome_arquivo

    # write_bytes salva o conteúdo binário da imagem no disco
    caminho.write_bytes(resposta.content)

    return caminho