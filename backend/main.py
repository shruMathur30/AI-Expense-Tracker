from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database import engine, Base, get_db
from fastapi import HTTPException
import models
import schemas

# FastAPI() creates our backend application. 

app = FastAPI(
    title="AI Expense Tracker API",
    description="Backend for AI Expense Tracker",
    version="1.0.0"
)

# Create database tables
Base.metadata.create_all(bind=engine)

# home() is the function executed when someone accesses that endpoint.

@app.get("/")
def home():
    # return sends a Python dictionary, which FastAPI converts into a JSON response.
    return {
        "message": "Welcome to AI Expense Tracker API"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "Backend is running successfully"
    }

# API to add a new expense
@app.post("/expenses")
def add_expense(
    #  schemas.ExpenseCreate receives expense information and validates it using our schema.
    expense: schemas.ExpenseCreate,
    db: Session = Depends(get_db)
):

    new_expense = models.Expense(
        title=expense.title,
        amount=expense.amount,
        category=expense.category,
        date=expense.date
    )

    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)

    return {
        "message": "Expense added successfully",
        "expense": {
            "id": new_expense.id,
            "title": new_expense.title,
            "amount": new_expense.amount,
            "category": new_expense.category,
            "date": new_expense.date
        }
    }


# API to get all expenses
@app.get("/expenses")
def get_expenses(db: Session = Depends(get_db)):
# models.Expense – tells it which table to search.
    expenses = db.query(models.Expense).all()

    return expenses


# API to update an expense
@app.put("/expenses/{expense_id}")
def update_expense(
    expense_id: int,
    updated_expense: schemas.ExpenseCreate,
    db: Session = Depends(get_db)
):

    expense = db.query(models.Expense).filter(
        models.Expense.id == expense_id
    ).first()

    if expense is None:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    expense.title = updated_expense.title
    expense.amount = updated_expense.amount
    expense.category = updated_expense.category
    expense.date = updated_expense.date

    db.commit()
    db.refresh(expense)

    return {
        "message": "Expense updated successfully",
        "expense": expense
    }


# API to update an expense
@app.put("/expenses/{expense_id}")
def update_expense(
    expense_id: int,
    updated_expense: schemas.ExpenseCreate,
    db: Session = Depends(get_db)
):

    expense = db.query(models.Expense).filter(
        models.Expense.id == expense_id
    ).first()

    if expense is None:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    expense.title = updated_expense.title
    expense.amount = updated_expense.amount
    expense.category = updated_expense.category
    expense.date = updated_expense.date

    db.commit()
    db.refresh(expense)

    return {
        "message": "Expense updated successfully",
        "expense": expense
    }


# API to delete an expense
@app.delete("/expenses/{expense_id}")
def delete_expense(
    expense_id: int,
    db: Session = Depends(get_db)
):

    expense = db.query(models.Expense).filter(
        models.Expense.id == expense_id
    ).first()

    if expense is None:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    db.delete(expense)
    db.commit()

    return {
        "message": "Expense deleted successfully"
    }
