from sqlalchemy.orm import Session
from app.models.employee import Employee
from app.schemas.employee import EmployeeCreate


# CREATE EMPLOYEE
def create_employee(db: Session, employee: EmployeeCreate):

    db_employee = Employee(
        name=employee.name,
        technology=employee.technology
    )

    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)

    return db_employee


# GET ALL EMPLOYEES
def get_employees(db: Session):

    return db.query(Employee).all()


# GET EMPLOYEE BY ID
def get_employee_by_id(db: Session, employee_id: int):

    return db.query(Employee).filter(
        Employee.id == employee_id
    ).first()


# UPDATE EMPLOYEE
def update_employee(
    db: Session,
    employee_id: int,
    employee: EmployeeCreate
):

    db_employee = get_employee_by_id(db, employee_id)

    if db_employee is None:
        return None

    db_employee.name = employee.name
    db_employee.technology = employee.technology

    db.commit()
    db.refresh(db_employee)

    return db_employee


# DELETE EMPLOYEE
def delete_employee(db: Session, employee_id: int):

    db_employee = get_employee_by_id(db, employee_id)

    if db_employee is None:
        return None

    db.delete(db_employee)
    db.commit()

    return db_employee


# SEARCH EMPLOYEES BY TECHNOLOGY (AI AGENT)
def search_employees_by_technology(db: Session, technology: str):

    employees = db.query(Employee).filter(
        Employee.technology.ilike(f"%{technology}%")
    ).all()

    return employees