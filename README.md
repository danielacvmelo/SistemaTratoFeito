# 🏛️ Conversor de Câmbio e Gerador de Cupom Fiscal

## 📝 Sobre o Projeto

Este projeto é um trabalho acadêmico desenvolvido com o objetivo de demonstrar a aplicação de princípios de **Programação Orientada a Objetos (POO)**, padrões de design (como o **Builder** para a compra), e a integração de serviços externos (APIs) em um sistema de simulação de vendas.

O programa simula uma transação comercial que envolve a venda de diferentes moedas e ativos (Dólar, Euro e Ouro) com as seguintes funcionalidades:

1.  **Obtenção de Cotação de Câmbio:** Busca as taxas de câmbio atualizadas (BRL, USD, EUR, Ouro) através da API pública da **Binance**.
2.  **Validação e Dados do Cliente:** Consulta uma API simulada de CPF para obter o nome completo do cliente.
3.  **Cálculo da Compra:** Utiliza as taxas de câmbio para converter o valor total da compra para Reais (BRL).
4.  **Geração de Cupom Fiscal:** Gera um arquivo de imagem (`.png`) que simula um cupom fiscal detalhado da transação, utilizando a biblioteca **Pillow**.

---

## 🏗️ Estrutura do Projeto

O projeto segue uma estrutura modular, organizando o código em pastas para melhor separação de responsabilidades:
```
project_root/
├── src/
│   ├── api_clients/
│   │   ├── __init__.py
│   │   ├── base_api_client.py   # Lógica base para clientes de API
│   │   ├── binance_api.py       # Cliente específico para Binance
│   │   └── cpf_api.py           # Cliente específico para API de CPF
│   ├── business_logic/
│   │   ├── __init__.py
│   │   ├── purchase_builder.py  # Lógica para construir a compra (dataclass + builder)
│   │   └── receipt.py           # Lógica para geração do recibo/cupom
│   ├── utils/
│   │   ├── __init__.py
│   │   └── currency_utils.py    # Funções de utilidade (get_exchange_rate, create_currency_data)
│   ├── enums.py                 # Enumerações (Symbols, Currency)
│   └── main.py                  # Ponto de entrada do programa (make_a_deal)
├── price_data.json              # Arquivo de cache de preços (gerado pelo utils)
├── requirements.txt             # Lista de dependências
└── README.md                    # Documentação do projeto (Sugestão)
```
---

## ⚙️ Instruções de Instalação e Execução

Para rodar o projeto, siga os passos abaixo:

### 1. Instalação de Dependências

O projeto requer a instalação das bibliotecas `requests` (para chamadas de API) e `Pillow` (para gerar a imagem do recibo).

Execute o seguinte comando no terminal (recomendado em um ambiente virtual):

```bash
pip install -r requirements.txt
```

Antes de executar, você deve editar o arquivo src/main.py para definir os dados da transação.
Localize o bloco if __name__ == "__main__": e altere as variáveis conforme a compra desejada:

### 2. Edite o src/main.py

    if __name__ == "__main__":
    
    # ** ⚠️ EDITE ESTES CAMPOS ⚠️ **

    # CPF do cliente que será consultado (simulado)
    cpf = "01481532677" 
    
    # Quantidades de cada ativo
    dolar_quantity = 1000  # Ex: 1000 USD
    euro_quantity = 2000   # Ex: 2000 EUR
    gold_quantity = 5      # Ex: 5g de Ouro (PAX Gold)

    # -----------------------------
    
    # Os Enums para as moedas não precisam ser alterados
    DOLAR = Currency.USD
    EURO = Currency.EURO
    GOLD = Currency.GOLD


    make_a_deal(
        cpf, 
        [
         (DOLAR, dolar_quantity), 
         (EURO, euro_quantity), 
         (GOLD, gold_quantity)
         ]
    )

### 3. Execute o Programa

Após a instalação das dependências e a configuração do main.py, execute o programa a partir da pasta raiz do projeto:

```
python src/main.py
```