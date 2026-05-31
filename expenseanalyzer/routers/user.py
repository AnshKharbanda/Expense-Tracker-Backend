from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session

from expenseanalyzer.database import get_db
from expenseanalyzer.models import User
from expenseanalyzer.schemas import UserResponse,UserCreate

user_router=APIRouter()

@user_router.get("/users")
def get_users(db:Session=Depends(get_db)):
    users=db.query(User).all()
    
    return users

@user_router.get("/users/{user_id}")
def get_user(user_id:int,db:Session=Depends(get_db)):
    user=db.query(User).filter(User.user_id==user_id).first()
    
    if not user:
        raise HTTPException(status_code=404,detail="No such user exists in database")
    
    return user

@user_router.post("/user")
def create_user(user:UserCreate,db:Session=Depends(get_db)):
    
    # checking existing user
    existing_user=db.query(User).filter(User.user_email==user.user_email).first()
    
    if existing_user:
        raise HTTPException(status_code=400,detail="User with same email exists")
    
    new_user=User(user_name=user.user_name,user_email=user.user_email)
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return new_user