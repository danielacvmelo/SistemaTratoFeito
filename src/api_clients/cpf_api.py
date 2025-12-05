from typing import Dict, Any, Tuple
from api_clients.base_api_client import BaseAPIClient


class CPFAPIClient(BaseAPIClient):
    BASE_URL = "https://apicpf.com/api/"
    API_KEY = "c1c7adc2faa54f1726de8fe7852608caf741cfc4132e7702f9ccb57a095db4fc"

    def get_cpf(self, cpf: str) -> Tuple[int, Dict[str, Any]]:
        return self.request(
            "consulta",
            params={"cpf": cpf},
            headers={"X-API-KEY": self.API_KEY}
        )

    def handle_error(self, response) -> Tuple[int, str]:
        error = response.json().get("message", "UNKNOWN ERROR")
        print(f"CPF API ERROR: {response.status_code} | {error}")
        return response.status_code, error