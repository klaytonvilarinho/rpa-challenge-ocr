"""
Solução para o RPA Challenge OCR.

Orquestra todo o fluxo: abre o site, clica em Start, percorre a tabela
de faturas, filtra as vencidas, extrai os dados via OCR e gera o CSV final.
"""
from pathlib import Path
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from src.browser import iniciar_navegador
from src.table_reader import ler_tabela
from src.utils import data_venceu
from src.invoice_downloader import baixar_fatura
from src.ocr_reader import ler_texto_fatura
from src.data_extractor import extrair_dados_fatura
from src.csv_writer import salvar_csv

URL = "https://rpachallengeocr.azurewebsites.net/"
PASTA_FATURAS = Path("data/invoices")
PASTA_OUTPUT  = Path("data/output")


def main():
    """
    Executa o desafio do início ao fim.

    Abre o Chrome, navega até o site e clica em Start para gerar os dados
    reais da sessão. Lê todas as linhas da tabela com paginação e, para
    cada fatura vencida, baixa a imagem, roda o OCR e extrai os campos
    obrigatórios. Ao final, salva o result.csv e faz o upload no próprio
    formulário do site.
    """
    driver = iniciar_navegador()
    driver.get(URL)

    wait = WebDriverWait(driver, 10)

    PASTA_FATURAS.mkdir(parents=True, exist_ok=True)
    PASTA_OUTPUT.mkdir(parents=True, exist_ok=True)

    # O clique no Start gera o hash e define os dados reais do desafio.
    # Antes disso a tabela mostra dados de exemplo, sem valor para o desafio.
    wait.until(EC.element_to_be_clickable((By.ID, "start")))
    driver.find_element(By.ID, "start").click()

    # O hash é preenchido pelo JavaScript logo após o Start.
    # Esperamos ele estar disponível antes de ler qualquer dado da página.
    wait.until(lambda d: d.find_element(
        By.CSS_SELECTOR, "input[name='hash']"
    ).get_attribute("value") != "")

    dados_tabela = ler_tabela(driver)
    print(f"Total de linhas encontradas: {len(dados_tabela)}")

    resultado = []
    cache_faturas = {}  # evita baixar e processar a mesma fatura mais de uma vez

    for linha in dados_tabela:
        if not data_venceu(linha["due_date"]):
            continue

        print(f"Processando: {linha['id']} | Due: {linha['due_date']}")

        url = linha["invoice_url"]

        if url in cache_faturas:
            campos = cache_faturas[url]
        else:
            caminho = baixar_fatura(url, PASTA_FATURAS)
            texto   = ler_texto_fatura(caminho)
            campos  = extrair_dados_fatura(texto)
            cache_faturas[url] = campos

        resultado.append({
            "ID":          linha["id"],
            "DueDate":     linha["due_date"],
            "InvoiceNo":   campos["invoice_number"],
            "InvoiceDate": campos["invoice_date"],
            "CompanyName": campos["company_name"],
            "TotalDue":    f"{float(campos['total_due']):.2f}",
        })

    caminho_csv = PASTA_OUTPUT / "result.csv"
    salvar_csv(resultado, caminho_csv)
    print(f"CSV gerado: {caminho_csv} ({len(resultado)} linhas)")

    caminho_absoluto = str(caminho_csv.resolve())
    upload_input = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[name='csv']")))
    upload_input.send_keys(caminho_absoluto)
    driver.find_element(By.CSS_SELECTOR, "form").submit()
    print("Upload realizado!")


if __name__ == "__main__":
    main()