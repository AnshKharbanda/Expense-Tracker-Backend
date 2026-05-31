from fastapi import APIRouter,HTTPException,Depends
from sqlalchemy.orm import Session

from expenseanalyzer.models import Category
from expenseanalyzer.schemas import CategoryCreate,CategoryResponse

from expenseanalyzer.database import get_db

category_router=APIRouter()

@category_router.get('/categories')
def get_categories(db:Session=Depends(get_db)):
    categories=db.query(Category).all()
    
    return categories

@category_router.get('/categories/{category_id}')
def get_category(category_id:int,db:Session=Depends(get_db)):
    category=db.query(Category).filter(Category.category_id==category_id).first()
    
    if not category:
        raise HTTPException(status_code=404,detail="No Category with such id exists")
    
    return category

@category_router.post("/category")
def create_category(category:CategoryCreate,db:Session=Depends(get_db)):
    existing_category=db.query(Category).filter(Category.category_name==category.category_name).first()
    
    if existing_category:
        raise HTTPException(status_code=400,detail="Category already exists")
    
    new_category=Category(category_name=category.category_name)
    
    db.add(new_category)
    db.commit()
    db.refresh(new_category)
    
    return new_category