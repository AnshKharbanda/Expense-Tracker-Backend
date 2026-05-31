from sqlalchemy import Column,Integer,String,ForeignKey,Numeric,DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from expenseanalyzer.database import Base

class User(Base):
    __tablename__='users'
    user_id=Column(Integer,primary_key=True)
    user_name=Column(String(50),nullable=False)
    user_email=Column(String(50),unique=True,nullable=False)
    
    expenses=relationship("Expense",back_populates="user")
    
class Category(Base):
    __tablename__='categories'
    category_id=Column(Integer,primary_key=True)
    category_name=Column(String(50),unique=True,nullable=False)
    
    expenses=relationship("Expense",back_populates="category")
    
class Expense(Base):
    __tablename__='expenses'
    id=Column(Integer,primary_key=True)
    amount=Column(Numeric(10,2),nullable=False)
    transaction_type=Column(String(20),nullable=False)
    description=Column(String(255))
    date_time=Column(DateTime,server_default=func.now(),nullable=False)
    
    # foreign keys
    user_id=Column(Integer,ForeignKey('users.user_id'),nullable=False)
    category_id=Column(Integer,ForeignKey('categories.category_id'),nullable=False)

    user=relationship("User",back_populates="expenses")
    category=relationship("Category",back_populates="expenses")
    