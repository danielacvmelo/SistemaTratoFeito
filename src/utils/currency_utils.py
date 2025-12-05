from api_clients.binance_api import BinanceAPIClient
from enums import Symbols, Currency
from typing import Dict
import os
import time
from datetime import datetime, timedelta
import json

def create_currency_data() -> bool:
    data_filename = "price_data.json"
    price_data = {"price_data": {}, "timestamp": time.time()}
    needs_update = True
    
    if data_filename in os.listdir():
        try:
            with open(data_filename, "r") as f_json:
                existing_data = json.load(f_json)
                
            existing_timestamp = existing_data.get("timestamp")
            
            if existing_timestamp:
                data_collection_time = datetime.fromtimestamp(existing_timestamp)
                cutoff_time = datetime.now() - timedelta(days=1)
                
                if data_collection_time > cutoff_time:
                    needs_update = False
                    price_data = existing_data

        except (json.JSONDecodeError, FileNotFoundError, KeyError):
            needs_update = True 

    if needs_update:
        price_data["timestamp"] = time.time() 
        price_data["price_data"] = {}
        
        for symbol in Symbols:
            status, price = BinanceAPIClient().get_price(symbol)
            
            if status != 200:
                return False 

            price_data["price_data"][symbol.value] = price

    with open(data_filename, "w") as f_json:
        json.dump(price_data, f_json, indent=4)
        
    return True        

def get_exchange_rate(source_currency: Currency) -> float:

    with open("price_data.json", "r") as json_file:
        full_data = json.load(json_file)

    exchange_data: Dict[str, Dict[str, str]] = full_data.get("price_data", {})
    
    usdt_brl_entry = exchange_data.get(Symbols.USD.value)
    
    if not usdt_brl_entry or "price" not in usdt_brl_entry:
        raise ValueError("ERROR: USDT/BRL price not found in price data.")
        
    brl_rate = float(usdt_brl_entry["price"])

    if source_currency == Currency.REAL:
        return 1.0        
    if source_currency == Currency.USD:
        return round(brl_rate, 2) 

    if source_currency == Currency.EURO:
        symbol = Symbols.EUR.value
    elif source_currency == Currency.GOLD:
        symbol = Symbols.GOLD.value
    else:
        raise ValueError(f"ERROR: UNKNOWN CURRENCY: {source_currency.name}")

    currency_usdt_entry = exchange_data.get(symbol) 

    if not currency_usdt_entry or "price" not in currency_usdt_entry:
        raise ValueError(f"ERROR: PRICE DATA FOR {source_currency.name} NOT FOUND")
    
    currency_usdt_rate = float(currency_usdt_entry["price"])
    if currency_usdt_entry["symbol"] == Symbols.GOLD.value:
        currency_usdt_rate = currency_usdt_rate / 31.1035
    
    return round(currency_usdt_rate * brl_rate, 2)