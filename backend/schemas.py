
from pydantic import BaseModel, Field

# A schema checks the information coming into our API.
# If someone sends an invalid amount, Pydantic helps validate the request.
class ExpenseCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    amount: float = Field(gt=0)
    category: str = Field(min_length=1, max_length=50)
    date: str = Field(min_length=10, max_length=10)


