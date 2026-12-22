import json
from datetime import datetime
import yfinance as yf

# Lista de ações que você quer monitorar (adicione ou remova como preferir)
TICKERS = [
    "PETR4",
    "BBAS3",
    "TAEE11",
    "VALE3",
    "WEGE3",
    "ITSA4",
    "BBSE3"
]

def buscar_dados():
    resultado = {
        "atualizado_em": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "acoes": {}
    }

    for ticker in TICKERS:
        simbolo_yf = f"{ticker}.SA"
        try:
            ativo = yf.Ticker(simbolo_yf)
            info = ativo.info

            # Preço atual e variação do dia
            preco_atual = info.get("currentPrice") or info.get("regularMarketPrice") or 0.0
            fechamento_anterior = info.get("previousClose") or preco_atual
            variacao_dia = 0.0
            if fechamento_anterior and fechamento_anterior > 0:
                variacao_dia = ((preco_atual - fechamento_anterior) / fechamento_anterior) * 100

            # Dividend Yield (vem como decimal no yfinance, ex: 0.085 -> 8.5%)
            dy_raw = info.get("dividendYield") or 0.0
            dy = round(dy_raw * 100, 2) if dy_raw < 1 else round(dy_raw, 2)

            # P/L (Preço sobre Lucro)
            pl = info.get("trailingPE") or info.get("forwardPE") or 0.0

            resultado["acoes"][ticker] = {
                "precoAtual": round(float(preco_atual), 2),
                "variacaoDia": round(float(variacao_dia), 2),
                "dy": dy,
                "pl": round(float(pl), 2) if pl else 0.0
            }
            print(f"[OK] {ticker}: R$ {preco_atual:.2f} | DY: {dy}% | P/L: {pl}")

        except Exception as erro:
            print(f"[ERRO] Falha ao buscar {ticker}: {erro}")

    # Salva o resultado no arquivo dados.json na raiz do repositório
    with open("dados.json", "w", encoding="utf-8") as f:
        json.dump(resultado, f, ensure_ascii=False, indent=2)

    print("Arquivo dados.json atualizado com sucesso!")

if __name__ == "__main__":
    buscar_dados()
