"""
Extrai texto de imagens de fatura usando o Tesseract OCR via pytesseract.
"""
from PIL import Image
import pytesseract
from pathlib import Path

pytesseract.pytesseract.tesseract_cmd = r"D:\Program Files\Tesseract-OCR\tesseract.exe"

def ler_texto_fatura(caminho_imagem: Path) -> str:
    """
    Abre a imagem da fatura e usa OCR para extrair todo o texto visível.
    Retorna uma string com todo o texto encontrado na imagem.
    """
    # Image.open abre o arquivo de imagem (PNG, JPG, etc.)
    imagem = Image.open(caminho_imagem)

    # image_to_string analisa a imagem pixel por pixel e devolve o texto
    texto = pytesseract.image_to_string(imagem)

    return texto