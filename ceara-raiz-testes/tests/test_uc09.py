import unittest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestesUC09GestaoProduto(unittest.TestCase):

```
# ============================================================
# SETUP INICIAL - Firefox com geckodriver LOCAL
# ============================================================
def setUp(self):
    options = Options()
    options.add_argument("--width=1280")
    options.add_argument("--height=900")
    options.binary_location = r"C:\Program Files\Mozilla Firefox\firefox.exe"  # ajuste se necessário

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
# UC09.01 — Caminho Feliz: Edição de preço e descrição
# ============================================================
def test_uc09_01_edicao_preco_descricao(self):
    driver = self.driver
    wait = self.wait

    self.login_comerciante()
    driver.get(self.url_produtos)

    # Abrir edição do Produto A
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".edit-product-button[data-produto='Produto A']"))).click()

    # Alterar preço e descrição
    preco_input = driver.find_element(By.ID, "preco")
    preco_input.clear()
    preco_input.send_keys("9,50")

    descricao_input = driver.find_element(By.ID, "descricao")
    descricao_input.clear()
    descricao_input.send_keys("Descrição atualizada automaticamente")

    driver.find_element(By.CSS_SELECTOR, ".save-button").click()
    time.sleep(2)

    self.assertIn("9,50", driver.page_source)
    self.assertIn("Descrição atualizada automaticamente", driver.page_source)

# ============================================================
# UC09.02 — Remoção de produto sem pedidos
# ============================================================
def test_uc09_02_remocao_produto_sem_pedidos(self):
    driver = self.driver
    wait = self.wait

    self.login_comerciante()
    driver.get(self.url_produtos)

    # Clicar em remover Produto B
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".remove-product-button[data-produto='Produto B']"))).click()
    driver.switch_to.alert.accept()  # confirmar remoção
    time.sleep(2)

    self.assertNotIn("Produto B", driver.page_source)

# ============================================================
# UC09.03 — Tentativa de remoção com pedido ativo
# ============================================================
def test_uc09_03_remocao_produto_com_pedido_ativo(self):
    driver = self.driver
    wait = self.wait

    self.login_comerciante()
    driver.get(self.url_produtos)

    # Tentar remover Produto C
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".remove-product-button[data-produto='Produto C']"))).click()
    driver.switch_to.alert.accept()
    time.sleep(2)

    # Verificar mensagem de erro
    self.assertIn("vinculado a um pedido ativo", driver.page_source)
    self.assertIn("Produto C", driver.page_source)

# ============================================================
# UC09.04 — Atualização de estoque para zero
# ============================================================
def test_uc09_04_estoque_zero(self):
    driver = self.driver
    wait = self.wait

    self.login_comerciante()
    driver.get(self.url_produtos)

    # Abrir edição do Produto D
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".edit-product-button[data-produto='Produto D']"))).click()

    estoque_input = driver.find_element(By.ID, "estoque")
    estoque_input.clear()
    estoque_input.send_keys("0")

    driver.find_element(By.CSS_SELECTOR, ".save-button").click()
    time.sleep(2)

    self.assertIn("Esgotado", driver.page_source)

# ============================================================
# UC09.05 — Comerciante tenta editar produto de outro comércio
# ============================================================
def test_uc09_05_permissao_edicao_produto(self):
    driver = self.driver
    wait = self.wait

    self.login_comerciante()
    driver.get(self.url_produtos)

    # Tentar acessar edição do Produto E (de outro comerciante)
    driver.get(f"{self.url_produtos}/edit/Produto E")
    time.sleep(2)

    # Verificar que não tem permissão
    self.assertIn("permissão", driver.page_source)

# ============================================================
# FINALIZAÇÃO
# ============================================================
def tearDown(self):
    self.driver.quit()
```

if **name** == "**main**":
unittest.main()
