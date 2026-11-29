# Bringia E2E Tests

Testes de sistema automatizados para a plataforma [Bringia](https://staging.bringnew.com.br), cobrindo o fluxo completo de candidatura a vagas.

## Stack

- Python 3.12
- Selenium WebDriver + Chromium
- pytest
- Page Object Model (POM)

## Pré-requisitos

- Python 3.10+
- Chromium instalado (`/usr/bin/chromium-browser`)
- ChromeDriver compatível no PATH

## Instalação

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Configuração

Crie um arquivo `.env` na raiz do projeto:

```
BASE_URL=https://staging.bringnew.com.br
EMAIL=seu@email.com
PASSWORD=suasenha
```

## Executar

```bash
source venv/bin/activate
pytest test_candidatura.py -v
```

## Testes

| Teste | Descrição |
|-------|-----------|
| `test_navega_para_vagas` | Verifica navegação autenticada para `/dashboard/jobs` |
| `test_onboarding_se_primeira_vez` | Completa onboarding se ainda não feito |
| `test_busca_spring` | Busca vagas pelo termo "Spring" e valida resultados |
| `test_abre_segunda_vaga` | Abre o detalhe da segunda vaga listada |
| `test_candidatar` | Clica em "Candidatar-se" e verifica redirecionamento externo |
