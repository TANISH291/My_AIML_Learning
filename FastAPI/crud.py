from fastapi import FastAPI, HTTPException
from model_validation import Employees
from typing import List

employees_db: List[Employees] = []
# :variabletype [variable name ]= variable value
# our database is just a list in this crud 
app = FastAPI()


# 1. Read All Employees
@app.get('/employees', response_model=List[Employees])
def get_employees():
    return employees_db


# 2. Read Specific Employee
@app.get('/employees/{emp_id}', response_model=Employees)
def get_employee(emp_id: int):
    for employee in employees_db:
        if employee.id== emp_id:
            return employee

    raise HTTPException(
        status_code=404,
        detail='Employee NOT FOUND'
    )


# 3. Add an Employee
@app.post('/employees', response_model=Employees, status_code=201)
def add_employee(new_emp: Employees):
    for employee in employees_db:
        if employee.id == new_emp.id:
            raise HTTPException(
                status_code=400,
                detail="Employee ALREADY EXISTS"
            )

    employees_db.append(new_emp)
    return new_emp


# 4. Update an Employee
@app.put('/update_employee/{emp_id}', response_model=Employees)
def update_employee(emp_id: int, updated_employee: Employees):

    for index, employee in enumerate(employees_db):
        if employee.id == emp_id:

            if updated_employee.id != emp_id:
                raise HTTPException(
                    status_code=400,
                    detail="Employee ID cannot be changed"
                )

            employees_db[index] = updated_employee
            return updated_employee

    raise HTTPException(
        status_code=404,
        detail='Employee NOT FOUND'
    )


# 5. Delete an Employee
@app.delete('/delete_employee/{emp_id}',response_model=Employees)
def delete_employee(emp_id: int):

    for index, employee in enumerate(employees_db):
        if employee.id == emp_id:
            del employees_db[index]

            return {
                'message': "Employee deleted Successfully"
            }

    raise HTTPException(
        status_code=404,
        detail='Employee NOT FOUND'
    )

