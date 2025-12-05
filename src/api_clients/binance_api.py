from typing import Dict, Any, Tuple
from enums import Symbols
from api_clients.base_api_client import BaseAPIClient


class BinanceAPIClient(BaseAPIClient):
    BASE_URL = "https://api.binance.com/api/v3/"

    def get_price(self, symbol: Symbols) -> Tuple[int, Dict[str, Any]]:
        return self.request(
            "ticker/price",
            params={"symbol": symbol.value}
        )

    def handle_error(self, response) -> Tuple[int, str]:
        error = response.json().get("msg", "UNKOWN ERROR")
        print(f"BINANCE HTTP ERROR: {response.status_code} | {error}")
        return response.status_code, error