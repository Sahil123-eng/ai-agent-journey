from app.services.employee_service import search_employees_by_technology


def get_employees_by_technology(db, technology: str):

    employees = search_employees_by_technology(db, technology)

    return [
        {
            "id": employee.id,
            "name": employee.name,
            "technology": employee.technology
        }
        for employee in employees
    ]