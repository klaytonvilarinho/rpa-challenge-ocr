"""
Extrai os campos obrigatórios do texto bruto gerado pelo OCR.
Trata os dois formatos de fatura encontrados no desafio (Sit Amet Corp. e Aenean LLC).
"""
import re
from datetime import datetime


def extrair_dados_fatura(texto: str) -> dict:
    """
    Recebe o texto bruto extraído pelo OCR e extrai os 4 campos obrigatórios.
    Suporta dois formatos de fatura: Sit Amet Corp. (formato 1) e Aenean LLC (formato 2).
    """

    # InvoiceNo: funciona para ambos os formatos
    # Formato 1: "#11577"  |  Formato 2: "Invoice #284228"
    invoice_number = re.search(r'#\s*(\d+)', texto).group(1)

    # InvoiceDate: tenta "Jun 30, 2019" (formato 1), senão tenta "2019-06-28" (formato 2)
    # Ambos são convertidos para DD-MM-YYYY exigido pelo CSV
    match_data = re.search(r'Date:\s+([A-Za-z]+ \d+, \d{4})', texto)
    if match_data:
        invoice_date = datetime.strptime(match_data.group(1), "%b %d, %Y").strftime("%d-%m-%Y")
    else:
        match_data = re.search(r'(\d{4}-\d{2}-\d{2})', texto)
        invoice_date = datetime.strptime(match_data.group(1), "%Y-%m-%d").strftime("%d-%m-%Y")

    # CompanyName: depende do formato
    # Formato 1: "INVOICE" fica em linha própria → nome está na linha após o número
    # Formato 2: nome aparece antes de "INVOICE" na primeira linha
    if re.search(r'^INVOICE\s*$', texto, re.MULTILINE):
        company_name = re.search(r'#\s*\d+\s*\n+([^\n]+)', texto).group(1).strip()
    else:
        company_name = re.search(r'^(.+?)\s+INVOICE', texto, re.MULTILINE).group(1).strip()

    # TotalDue: "Total: $17,310.00" (formato 1) ou "Total 1800.00" (formato 2)
    # \b garante que não captura "Subtotal"
    total_raw = re.search(r'\bTotal[:\s]+\$?([\d,]+\.\d{2})', texto).group(1)
    total_due = total_raw.replace(",", "")

    return {
        "invoice_number": invoice_number,
        "invoice_date":   invoice_date,
        "company_name":   company_name,
        "total_due":      total_due,
    }