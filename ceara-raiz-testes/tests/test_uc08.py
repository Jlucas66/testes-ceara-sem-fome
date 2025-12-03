import unittest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


class TestesUC08CadastroProduto(unittest.TestCase):

    # ============================================================
    # SETUP INICIAL - Firefox com geckodriver LOCAL
    # ============================================================
    def setUp(self):

        options = Options()
        options.add_argument("--width=1280")
        options.add_argument("--height=900")

        # Caminho fixo do geckodriver (SEM webdriver-manager)
        service = Service(executable_path=r"C:\webdriver\geckodriver.exe")

        self.driver = webdriver.Firefox(service=service, options=options)
        self.driver.maximize_window()
        self.wait = WebDriverWait(self.driver, 10)

        self.url_login = "https://ceara-raiz-srb9k.ondigitalocean.app/login"
        self.url_produtos = "https://ceara-raiz-srb9k.ondigitalocean.app/produtos"

    # ============================================================
    # FUNÇÃO DE LOGIN PADRÃO DO COMERCIANTE
    # ============================================================
    def login_comerciante(self):
        driver = self.driver
        wait = self.wait

        driver.get(self.url_login)

        wait.until(EC.visibility_of_element_located((By.ID, "email"))).send_keys(
            "ddion1647@gmail.com"
        )
        driver.find_element(By.ID, "password").send_keys("pizza22")

        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

        wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".app-sidebar")))

    # ============================================================
    # UC08.01 — Caminho Feliz: Cadastro de Produto
    # ============================================================
    def test_uc08_01_cadastro_produto_feliz(self):
        driver = self.driver
        wait = self.wait

        self.login_comerciante()
        driver.get(self.url_produtos)

        wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR, ".new-product-button")
        )).click()

        driver.find_element(By.ID, "nome").send_keys("Pão Teste Automação")
        driver.find_element(By.ID, "descricao").send_keys("Pão de forma macio")
        driver.find_element(By.ID, "preco").send_keys("8,50")
        driver.find_element(By.ID, "estoque").send_keys("50")

        Select(driver.find_element(By.ID, "categoria")).select_by_visible_text("Padaria")
        Select(driver.find_element(By.ID, "unidade")).select_by_visible_text("Unidade")

        input_file = driver.find_element(By.CSS_SELECTOR, "input[type='file']")
        input_file.send_keys(r"C:\imagens\pao.png")  # <- Altere se necessário

        driver.find_element(By.CSS_SELECTOR, ".save-button").click()
        time.sleep(3)

        self.assertIn("Pão Teste Automação", driver.page_source)

    # ============================================================
    # UC08.02 — Preços Limites (0,01 e 999,99)
    # ============================================================
    def test_uc08_02_precos_limites(self):
        driver = self.driver
        wait = self.wait

        self.login_comerciante()
        driver.get(self.url_produtos)

        # --- Preço 0,01 ---
        wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR, ".new-product-button")
        )).click()

        driver.find_element(By.ID, "nome").send_keys("Produto Preco Minimo")
        driver.find_element(By.ID, "descricao").send_keys("Teste limite inferior")
        driver.find_element(By.ID, "preco").send_keys("0,01")
        driver.find_element(By.ID, "estoque").send_keys("10")

        Select(driver.find_element(By.ID, "categoria")).select_by_visible_text("Padaria")
        Select(driver.find_element(By.ID, "unidade")).select_by_visible_text("Unidade")

        driver.find_element(By.CSS_SELECTOR, "input[type='file']").send_keys(
            r"C:\imagens\pao.png"
        )

        driver.find_element(By.CSS_SELECTOR, ".save-button").click()
        time.sleep(2)

        self.assertIn("Produto Preco Minimo", driver.page_source)

        # --- Preço 999,99 ---
        wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR, ".new-product-button")
        )).click()

        driver.find_element(By.ID, "nome").send_keys("Produto Preco Maximo")
        driver.find_element(By.ID, "descricao").send_keys("Teste limite superior")
        driver.find_element(By.ID, "preco").send_keys("999,99")
        driver.find_element(By.ID, "estoque").send_keys("10")

        Select(driver.find_element(By.ID, "categoria")).select_by_visible_text("Padaria")
        Select(driver.find_element(By.ID, "unidade")).select_by_visible_text("Unidade")

        driver.find_element(By.CSS_SELECTOR, "input[type='file']").send_keys(
            r"C:\imagens\pao.png"
        )

        driver.find_element(By.CSS_SELECTOR, ".save-button").click()
        time.sleep(2)

        self.assertIn("Produto Preco Maximo", driver.page_source)

    # ============================================================
    # UC08.03 — Categoria Obrigatória
    # ============================================================
    def test_uc08_03_categoria_obrigatoria(self):
        driver = self.driver
        wait = self.wait

        self.login_comerciante()
        driver.get(self.url_produtos)

        wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR, ".new-product-button")
        )).click()

        driver.find_element(By.ID, "nome").send_keys("Produto Sem Categoria")
        driver.find_element(By.ID, "descricao").send_keys("Teste sem categoria")
        driver.find_element(By.ID, "preco").send_keys("5,00")
        driver.find_element(By.ID, "estoque").send_keys("5")

        # NÃO selecionar categoria
        Select(driver.find_element(By.ID, "unidade")).select_by_visible_text("Unidade")

        driver.find_element(By.CSS_SELECTOR, "input[type='file']").send_keys(
            r"C:\imagens\pao.png"
        )

        driver.find_element(By.CSS_SELECTOR, ".save-button").click()
        time.sleep(2)

        # Deve aparecer mensagem de erro
        self.assertIn("Categoria", driver.page_source)

    # ============================================================
    # UC08.05 — Nome Duplicado (deve ser aceito)
    # ============================================================
    def test_uc08_05_nome_duplicado(self):
        driver = self.driver
        wait = self.wait

        self.login_comerciante()
        driver.get(self.url_produtos)

        # --- Cadastro 1 ---
        wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR, ".new-product-button")
        )).click()

        driver.find_element(By.ID, "nome").send_keys("Produto Duplicado")
        driver.find_element(By.ID, "descricao").send_keys("Primeiro produto")
        driver.find_element(By.ID, "preco").send_keys("10,00")
        driver.find_element(By.ID, "estoque").send_keys("10")

        Select(driver.find_element(By.ID, "categoria")).select_by_visible_text("Padaria")
        Select(driver.find_element(By.ID, "unidade")).select_by_visible_text("Unidade")

        driver.find_element(By.CSS_SELECTOR, "input[type='file']").send_keys(
            r"C:\imagens\pao.png"
        )

        driver.find_element(By.CSS_SELECTOR, ".save-button").click()
        time.sleep(2)

        # --- Cadastro 2 (nome igual) ---
        wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR, ".new-product-button")
        )).click()

        driver.find_element(By.ID, "nome").send_keys("Produto Duplicado")
        driver.find_element(By.ID, "descricao").send_keys("Segundo produto duplicado")
        driver.find_element(By.ID, "preco").send_keys("12,00")
        driver.find_element(By.ID, "estoque").send_keys("15")

        Select(driver.find_element(By.ID, "categoria")).select_by_visible_text("Padaria")
        Select(driver.find_element(By.ID, "unidade")).select_by_visible_text("Unidade")

        driver.find_element(By.CSS_SELECTOR, "input[type='file']").send_keys(
            r"C:\imagens\pao.png"
        )

        driver.find_element(By.CSS_SELECTOR, ".save-button").click()
        time.sleep(2)

        # Deve ser aceito (sistema não bloqueia nome duplicado)
        self.assertIn("Produto Duplicado", driver.page_source)

    # ============================================================
    # FINALIZAÇÃO
    # ============================================================
    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()
