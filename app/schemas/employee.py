from pydantic import BaseModel


class EmployeeCreate(BaseModel):
    name: str
    technology: str


class EmployeeResponse(BaseModel):
    id: int
    name: str
    technology: str

    class Config:
        from_attributes = True