from api_clients.cpf_api import CPFAPIClient
from business_logic.receipt import generate_receipt_image
from business_logic.purchase_builder import PurchaseDataBuilder
from enums import Currency
from typing import Tuple
from utils.currency_utils import create_currency_data, get_exchange_rate
from datetime import datetime

CNPJ = "123.345.678/1234-00"
STORE_NAME = "TRATO FEITO LTDA"
STORE_ADDRESS = "713 S. Las Vegas Blvd, Las Vegas, NV, Estados Unidos"

def make_a_deal(cpf: str, items: list[Tuple[Currency, float]]) -> bool:
    
    purchase_builder = PurchaseDataBuilder()

    if not create_currency_data():
        print("ERROR: COULD NOT UPDATE PRICE DATA")
        return False

    
    for currency, quantity in items:
        purchase_builder.add_item(
            currency.value,
            quantity,
            quantity * get_exchange_rate(currency)
        )

    response_status, response_data = (CPFAPIClient().get_cpf(cpf))

    if response_status != 200:
        print("ERROR: COULD NOT GET CPF DATA")
        return False
    

    purchase_builder.with_customer(response_data['data']['nome'], cpf)  
    purchase_data = purchase_builder.build()

    timeframe = datetime.now().strftime("%d_%m_%Y")

    generate_receipt_image(
        purchase_data,
        STORE_NAME,
        CNPJ,
        STORE_ADDRESS,
        f"sale_receipt_{timeframe}.png"   
    )    
    
    return True
    
if __name__ == "__main__":
    
    cpf = "01481532677"
    DOLAR = Currency.USD
    EURO = Currency.EURO
    GOLD = Currency.GOLD
    dolar_quantity = 1000
    euro_quantity = 2000
    gold_quantity = 5


    make_a_deal(
        cpf, 
        [
         (DOLAR, dolar_quantity), 
         (EURO, euro_quantity), 
         (GOLD, gold_quantity)
         ]
    )