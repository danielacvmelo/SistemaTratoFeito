from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class PurchaseData:
    customer_name: str
    customer_cpf: str
    items: list[dict]
    date: str = field(default_factory=lambda: datetime.now().strftime("%d/%m/%Y %H:%M"))
    total: float = field(init=False) 

    def __post_init__(self):
        self.total = sum(item['total_value'] for item in self.items)

    def __str__(self):
        output = ""
        output += f"Data: {self.date}\n"
        output += f"Nome do Cliente: {self.customer_name}\n"
        output += f"CPF: {self.customer_cpf}\n"
        for item in self.items:
            name = item['name']
            quantity = item['quantity']
            value = f"R$ {item['total_value']:.2f}".replace('.', ',')
            output += f"{name}: {quantity} {value}\n"    
        total_formatted = f"R$ {self.total:.2f}".replace('.', ',')
        output += f"{'TOTAL'}: {total_formatted}"
        
        return output    

class PurchaseDataBuilder:
    def __init__(self):
        self._customer_name = ""
        self._customer_cpf = ""
        self._items = []

    def with_customer(self, name: str, cpf: str):
        self._customer_name = name
        self._customer_cpf = cpf
        return self

    def add_item(self, name: str, quantity: float, total_value: float):
        self._items.append({
            "name": name, 
            "quantity": quantity, 
            "total_value": total_value
        })
        return self

    def build(self) -> PurchaseData:
        if not self._customer_name or not self._items:
            raise ValueError("ERROR: CUSTOMER NAME AND ITEMS ARE REQUIRED.")
            
        return PurchaseData(
            customer_name=self._customer_name,
            customer_cpf=self._customer_cpf,
            items=self._items
        )