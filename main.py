import requests

API_URL = "https://api.coingecko.com/api/v3/simple/price"


def buscar_preco(cripto="bitcoin", moeda="brl"):
    parametros = {
        "ids": cripto,
        "vs_currencies": moeda
    }

    try:
        resposta = requests.get(API_URL, params=parametros, timeout=10)
        resposta.raise_for_status()
        dados = resposta.json()
        return dados[cripto][moeda]

    except requests.exceptions.RequestException as erro:
        print(f"Erro na requisição: {erro}")
        return None


def main():
    print("🔎 Consultando preço do Bitcoin...")
    preco = buscar_preco()

    if preco:
        print(f"💰 Preço atual do Bitcoin: R$ {preco:,.2f}")
    else:
        print("❌ Não foi possível obter o preço.")


if __name__ == "__main__":
    main()