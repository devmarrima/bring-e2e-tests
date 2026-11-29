import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

from pages import OnboardingPage, ListaVagasPage, DetalheVagaPage
from conftest import BASE_URL


class TestCandidatura:

    def test_navega_para_vagas(self, driver):
        driver.get(f"{BASE_URL}/dashboard/jobs")
        wait = WebDriverWait(driver, 15)

        wait.until(lambda d: "dashboard" in d.current_url or "onboarding" in d.current_url)
        assert "dashboard" in driver.current_url or "onboarding" in driver.current_url

    def test_onboarding_se_primeira_vez(self, driver):
        onboarding = OnboardingPage(driver)

        if not onboarding.esta_aberta():
            pytest.skip("Onboarding não exibido (usuário já configurado)")

        onboarding.escolher_candidato()
        onboarding.continuar()

        assert "/onboarding" not in driver.current_url

    def test_busca_spring(self, driver):
        driver.get(f"{BASE_URL}/dashboard/jobs")
        vagas = ListaVagasPage(driver)

        vagas.esperar_carregar()
        vagas.buscar("Spring")

        botoes = vagas.botoes_ler_mais()
        assert len(botoes) >= 2, f"Esperava ao menos 2 vagas, encontrou {len(botoes)}"

    def test_abre_segunda_vaga(self, driver):
        vagas   = ListaVagasPage(driver)
        detalhe = DetalheVagaPage(driver)

        vagas.clicar_ler_mais(1)
        detalhe.esperar_abrir()

        btn = driver.find_element(
            By.XPATH,
            "//button[contains(., 'Candidatar')] | //a[contains(., 'Candidatar')]"
        )
        assert btn is not None

    def test_candidatar(self, driver):
        detalhe = DetalheVagaPage(driver)

        url_destino = detalhe.candidatar()

        assert url_destino
        assert (
            "bringnew.com.br" not in url_destino
            or "profile"      in url_destino
            or "candidatura"  in driver.page_source.lower()
            or "sucesso"      in driver.page_source.lower()
        ), f"Candidatura não confirmada. URL: {url_destino}"
