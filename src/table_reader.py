"""
Percorre todas as páginas da tabela do desafio e coleta os dados de cada linha.
"""
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException


def ler_tabela(driver):
    """
    Lê TODAS as linhas da tabela navegando por todas as páginas.

    Colunas da tabela: 0=posição  1=ID  2=DueDate  3=Invoice (link)
    Retorna uma lista de dicts com os campos: posicao, id, due_date, invoice_url.
    """
    wait = WebDriverWait(driver, 10)
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "table")))

    dados_tabela = []
    posicao = 1

    while True:
        linhas = driver.find_elements(By.CSS_SELECTOR, "table tbody tr")

        for linha in linhas:
            colunas = linha.find_elements(By.TAG_NAME, "td")
            if len(colunas) < 4:
                continue

            id_linha = colunas[1].text.strip()
            due_date = colunas[2].text.strip()

            try:
                elemento_invoice = colunas[3].find_element(By.TAG_NAME, "a")
                invoice_url = elemento_invoice.get_attribute("href")
            except NoSuchElementException:
                invoice_url = ""

            dados_tabela.append({
                "posicao": posicao,
                "id": id_linha,
                "due_date": due_date,
                "invoice_url": invoice_url,
            })
            posicao += 1

        try:
            next_btn = driver.find_element(By.CSS_SELECTOR, "a.paginate_button.next")
            if "disabled" in next_btn.get_attribute("class"):
                break
            # JavaScript click ignora elementos sobrepostos (navbar fixa, overlays)
            driver.execute_script("arguments[0].click();", next_btn)
            # DataTables re-renderiza a tabela de forma assíncrona; o sleep evita
            # que o find_elements capture as linhas da página anterior ainda no DOM
            time.sleep(1)
            wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "table tbody tr")))
        except (NoSuchElementException, StaleElementReferenceException):
            # StaleElementReferenceException: o botão "next" some do DOM durante
            # a transição de página — sinal de que não há mais páginas a navegar
            break

    return dados_tabela