import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from conftest import BASE_URL, STEP_DELAY


def _pause():
    time.sleep(STEP_DELAY)


class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait   = WebDriverWait(driver, 15)

    def abrir(self):
        self.driver.get(f"{BASE_URL}/login")
        _pause()

    def preencher(self, email, senha):
        campo_email = self.wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, "input[type='text']")
        ))
        campo_email.clear()
        campo_email.send_keys(email)
        _pause()
        self.driver.find_element(By.CSS_SELECTOR, "input[type='password']").send_keys(senha)
        _pause()

    def entrar(self):
        self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        _pause()


class OnboardingPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait   = WebDriverWait(driver, 15)

    def esta_aberta(self):
        return "/onboarding" in self.driver.current_url

    def escolher_candidato(self):
        btn = self.wait.until(EC.element_to_be_clickable(
            (By.XPATH, "(//button[contains(@class,'cursor')])[1]")
        ))
        btn.click()
        _pause()

    def continuar(self):
        btn = self.wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(., 'Continuar') or contains(., 'candidato')]")
        ))
        btn.click()
        _pause()


class ListaVagasPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait   = WebDriverWait(driver, 15)

    def esperar_carregar(self):
        self.wait.until(EC.url_contains("/dashboard/jobs"))
        try:
            fechar = self.driver.find_element(
                By.XPATH,
                "//*[@aria-label='Close' or @aria-label='Fechar'] | //button[contains(@class,'close')]"
            )
            fechar.click()
            _pause()
        except Exception:
            pass

    def buscar(self, termo):
        campo = self.wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR,
             "input.w-full.outline-none, input[type='search'], input[type='text'], input[placeholder]")
        ))
        campo.clear()
        campo.send_keys(termo)

        btn = self.driver.find_element(By.XPATH, "//button[contains(., 'Buscar Vagas')]")
        self.driver.execute_script("arguments[0].click();", btn)
        time.sleep(1)

    def botoes_ler_mais(self):
        botoes = self.wait.until(EC.presence_of_all_elements_located(
            (By.XPATH,
             "//a[normalize-space(.)='Ler mais'] | //button[normalize-space(.)='Ler mais']")
        ))
        _pause()
        return botoes

    def clicar_ler_mais(self, posicao):
        botoes = self.botoes_ler_mais()
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", botoes[posicao]
        )
        _pause()
        self.driver.execute_script("arguments[0].click();", botoes[posicao])
        _pause()


class DetalheVagaPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait   = WebDriverWait(driver, 15)

    def esperar_abrir(self):
        self.wait.until(EC.presence_of_element_located(
            (By.XPATH,
             "//button[contains(., 'Candidatar-se')] | //a[contains(., 'Candidatar-se')]")
        ))
        time.sleep(2)

    def url_candidatura(self):
        try:
            link = self.driver.find_element(By.XPATH, "//a[contains(., 'Candidatar-se')]")
            return link.get_attribute("href")
        except Exception:
            return None

    def candidatar(self):
        abas_antes = set(self.driver.window_handles)

        btn = self.wait.until(EC.presence_of_element_located(
            (By.XPATH,
             "//button[contains(., 'Candidatar-se')] | //a[contains(., 'Candidatar-se')]")
        ))
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", btn)
        time.sleep(1.5)
        self.driver.execute_script("arguments[0].click();", btn)
        time.sleep(2)

        abas_depois = set(self.driver.window_handles)
        nova_aba = abas_depois - abas_antes

        if nova_aba:
            self.driver.switch_to.window(nova_aba.pop())
            url_externa = self.driver.current_url
            self.driver.close()
            self.driver.switch_to.window(list(abas_antes)[0])
            return url_externa

        return self.driver.current_url
