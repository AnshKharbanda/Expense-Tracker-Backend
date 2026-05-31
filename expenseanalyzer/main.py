from fastapi import FastAPI

# routes
from expenseanalyzer.routers.user import user_router
from expenseanalyzer.routers.category import category_router
from expenseanalyzer.routers.expense import expense_router

app=FastAPI()

app.include_router(user_router)
app.include_router(category_router)
app.include_router(expense_router)

