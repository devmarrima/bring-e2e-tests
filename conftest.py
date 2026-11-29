import os
import time
import pytest
import requests
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

load_dotenv()

BASE_URL   = os.getenv("BASE_URL", "https://staging.bringnew.com.br")
EMAIL      = os.getenv("EMAIL")
PASSWORD   = os.getenv("PASSWORD")
STEP_DELAY = 0.5


@pytest.fixture(scope="session")
def driver():
    options = Options()
    options.binary_location = "/usr/bin/chromium-browser"
    options.add_argument("--window-size=1280,900")

    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(10)

    _fazer_login(browser)

    yield browser
    browser.quit()


def _fazer_login(browser):
    resposta = requests.post(
        f"{BASE_URL}/api/auth/login",
        json={
            "identifier":          EMAIL,
            "password":            PASSWORD,
            "cfTurnstileResponse": "bypass",
        },
        timeout=10,
    )
    resposta.raise_for_status()
    dados = resposta.json()

    browser.get(f"{BASE_URL}/login")
    time.sleep(1)

    try:
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        from selenium.webdriver.common.by import By
        wait = WebDriverWait(browser, 10)
        campo_email = wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, "input[type='text'], input[type='email']")
        ))
        for c in EMAIL:
            campo_email.send_keys(c)
            time.sleep(0.03)
        time.sleep(0.4)
        campo_senha = browser.find_element(By.CSS_SELECTOR, "input[type='password']")
        for c in PASSWORD:
            campo_senha.send_keys(c)
            time.sleep(0.03)
        time.sleep(0.4)
    except Exception:
        pass

    token   = dados["token"]
    refresh = dados["refreshToken"]
    role    = dados.get("role", "USER")

    browser.execute_script(f"""
        sessionStorage.setItem('bringia_token', '{token}');
        sessionStorage.setItem('bringia_role', '{role}');
        localStorage.setItem('bringia_refresh_token', '{refresh}');
    """)
