from pydantic import BaseModel,Field,EmailStr,ConfigDict,field_validator
from typing import Literal,Annotated
from datetime import datetime

class UserCreate(BaseModel):
    user_name:str=Field(max_length=50,description="Enter name of user")
    user_email:EmailStr=Field(description="Enter email of user")
    
class UserResponse(BaseModel):
    user_id:int=Field(description="User ID")
    user_name:str=Field(max_length=50,description="Name of user")
    user_email:EmailStr=Field(description="Email of user")
    
    # read values from sqlalchemy object using attributes
    model_config=ConfigDict(
        from_attributes=True
    )
    
class CategoryCreate(BaseModel):
    category_name:str=Field(max_length=50,description="Enter name of category")
    
class CategoryResponse(BaseModel):
    category_id:int=Field(description='Category ID')
    category_name:str=Field(max_length=50,description="CategoryName")
    
    model_config=ConfigDict(
        from_attributes=True
    )
    
class ExpenseCreate(BaseModel):
    amount:float=Field(description="Enter amount")
    transaction_type:Annotated[Literal['income','expense'],Field(desciption="Enter Transaction_type")]
    description:str=Field(max_length=255,description="Enter small note for transaction")
    user_id:int=Field(description="UserID")
    category_id:int=Field(description="CategoryID")
    
class ExpenseResponse(BaseModel):
    id:int=Field(description="ExpenseId")
    amount:float=Field(description="Enter amount")
    transaction_type:Annotated[Literal['income','expense'],Field(desciption="Enter Transaction_type")]
    description:str | None=Field(default=None,max_length=255,description="Enter small note for transaction")
    date_time:datetime=Field(description="Expense Date")
    user_id:int=Field(description="UserID")
    category_id:int=Field(description="CategoryID")