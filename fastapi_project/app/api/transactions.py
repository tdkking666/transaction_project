from fastapi import APIRouter, HTTPException
from app.schemas.transaction import Transaction
from app.services.transaction_service import *

router = APIRouter(prefix="/transactions", tags=["Transactions"])


@router.post("/")
def add_transaction(t: Transaction):
    try:
        add_transaction_service(t)
        return {"message": "Transaction added successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/")
def get_transactions():
    return get_all_transactions()


@router.delete("/{id}")
def delete_transaction(id: int):
    if delete_transaction_service(id) == 0:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return {"message": "Deleted successfully"}


@router.put("/{id}")
def update_transaction(id: int, t: Transaction):
    if update_transaction_service(id, t) == 0:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return {"message": "Updated successfully"}


@router.get("/balance")
def balance():
    income, expense = calculate_balance_service()
    return {
        "total_income": income,
        "total_expense": expense,
        "balance": income - expense
    }


@router.get("/statistics")
def statistics():
    result = statistics_service()
    if not result:
        return {"message": "No expense data"}
    return {
        "highest_spending_category": result[0],
        "amount": result[1]
    }