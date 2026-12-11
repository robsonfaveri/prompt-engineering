from datetime import date
from uuid import UUID, uuid4

from fastapi import FastAPI, status
from pydantic import BaseModel, Field, field_validator

app = FastAPI(title="Desafio Prompt Engineering")


class Item(BaseModel):
    nome: str = Field(max_length=25)
    valor: float = Field(strict=True, allow_inf_nan=False)
    data: date

    @field_validator("data", mode="before")
    @classmethod
    def validar_formato_data(cls, valor: object) -> date:
        if isinstance(valor, date):
            return valor
        if isinstance(valor, str):
            try:
                data = date.fromisoformat(valor)
            except ValueError:
                pass
            else:
                if data.isoformat() == valor:
                    return data
        raise ValueError("Informe uma data no formato AAAA-MM-DD.")

    @field_validator("data")
    @classmethod
    def validar_data_atual(cls, valor: date) -> date:
        if valor > date.today():
            raise ValueError("A data deve ser igual ou anterior à data atual.")
        return valor


class ItemCriado(Item):
    uuid: UUID


@app.post("/items", status_code=status.HTTP_201_CREATED)
def criar_item(item: Item) -> ItemCriado:
    return ItemCriado(**item.model_dump(), uuid=uuid4())
