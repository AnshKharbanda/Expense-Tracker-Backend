from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func

from expenseanalyzer.schemas import ExpenseCreate,ExpenseResponse
from expenseanalyzer.models import Expense,User,Category

from expenseanalyzer.database import get_db

expense_router=APIRouter()

@expense_router.get("/expenses")
def get_expenses(db:Session=Depends(get_db)):
    expenses=db.query(Expense).all()
    return expenses

@expense_router.get("/expenses/user/{user_id}/total")
def get_total_expenses(user_id:int,db:Session=Depends(get_db)):
    user=db.query(User).filter(User.user_id==user_id).first()
    
    if not user:
        raise HTTPException(status_code=400,detail="No such user exists")
    
    total_cost=db.query(func.sum(Expense.amount)).filter(Expense.user_id==user_id).scalar()
    
    return {
        "user_id":user_id,
        "total_expense":total_cost
    }
    
@expense_router.get("/expenses/category/{category_id}/total")
def get_total_categoryexpense(category_id:int,db:Session=Depends(get_db)):
    category=db.query(Category).filter(Category.category_id==category_id).first()
    
    if not category:
        raise HTTPException(status_code=400,detail="No such CatgeoryID exits")   
    
    total_cost=db.query(func.sum(Expense.amount)).filter(Expense.category_id==category_id).scalar()
    
    return {
        "category":category_id,
        "total_expense":total_cost
    }

@expense_router.post("/expense")
def create_expense(expense:ExpenseCreate,db:Session=Depends(get_db)):
    user=db.query(User).filter(User.user_id==expense.user_id).first()
    
    if not user:
        raise HTTPException(status_code=400,detail="No such UserID exists")
    
    category=db.query(Category).filter(Category.category_id==expense.category_id).first()
    
    if not category:
        raise HTTPException(status_code=400,detail="No such CatgeoryID exists")
    
    new_expense=Expense(amount=expense.amount,transaction_type=expense.transaction_type,description=expense.description,user_id=expense.user_id,category_id=expense.category_id)
    
    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)
    
    return new_expense

@expense_router.get("/expense/{expense_id}")
def get_expense(expense_id:int,db:Session=Depends(get_db)):
    expense=db.query(Expense).filter(Expense.id==expense_id).first()
    
    return {
        "amount":float(expense.amount),
        "user_name":expense.user.user_name,
        "category_name":expense.category.category_name
    }
    