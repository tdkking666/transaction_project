from pydantic import BaseModel

class TransactionBase(BaseModel):
    amount: float
    category: str
    transaction_type: str
    date: str
    note: str


class TransactionCreate(TransactionBase):
    pass


class Transaction(TransactionBase):
    id: int

    class Config:
        orm_mode = True