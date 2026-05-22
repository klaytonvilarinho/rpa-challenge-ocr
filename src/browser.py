"""
Configuração e criação do WebDriver Chrome usado na automação.
"""
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def iniciar_navegador():
    """
    Inicializa o Chrome com a opção 'detach' ativada e janela maximizada.

    'detach' impede que o navegador feche ao final do script, o que facilita
    conferir a página de resultado sem precisar pausar a execução manualmente.
    Retorna o driver pronto para uso.
    """
    options = Options()
    options.add_experimental_option("detach", True)

    driver = webdriver.Chrome(options=options)
    driver.maximize_window()

    return driver