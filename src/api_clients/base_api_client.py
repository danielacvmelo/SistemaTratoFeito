import requests
from abc import ABC, abstractmethod
from typing import Dict, Any, Tuple


class BaseAPIClient(ABC):
    BASE_URL: str = ""

    def request(self, endpoint: str, params=None, headers=None) -> Tuple[int, Dict[str, Any]]:
        url = f"{self.BASE_URL}{endpoint}"

        try:
            response = requests.get(url, params=params, headers=headers)
            response.raise_for_status()
        except requests.exceptions.HTTPError:
            return self.handle_error(response)

        return response.status_code, response.json()

    @abstractmethod
    def handle_error(self, response) -> Tuple[int, str]:
        pass
