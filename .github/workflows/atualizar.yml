name: Atualizar Cotações B3

on:
  schedule:
    # Roda de segunda a sexta às 21:30 UTC (18:30 no horário de Brasília)
    - cron: '30 21 * * 1-5'
  workflow_dispatch: # Permite rodar manualmente clicando em um botão na aba Actions

permissions:
  contents: write # Permissão para salvar o dados.json no repositório

jobs:
  atualizar:
    runs-on: ubuntu-latest

    steps:
      - name: Baixar código do repositório
        uses: actions/checkout@v4

      - name: Configurar Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'

      - name: Instalar dependências
        run: pip install yfinance

      - name: Executar coletor
        run: python scraper.py

      - name: Salvar dados.json no GitHub
        run: |
          git config --global user.name "GitHub Actions Bot"
          git config --global user.email "actions@github.com"
          git add dados.json
          git diff --quiet && git diff --staged --quiet || (git commit -m "Atualização automática das cotações" && git push)
