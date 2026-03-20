from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# In-memory DB
employees_db = []

# Employee Model
class Employee(BaseModel):
    id: int
    name: str
    department: str
    salary: float


# ✅ CREATE Employee
@app.post("/employees")
def create_employee(emp: Employee):
    employees_db.append(emp)
    return {"message": "Employee created", "data": emp}


# ✅ READ All Employees
@app.get("/employees")
def get_employees():
    return employees_db


# ✅ READ Employee by ID
@app.get("/employees/{emp_id}")
def get_employee(emp_id: int):
    for emp in employees_db:
        if emp.id == emp_id:
            return emp
    raise HTTPException(status_code=404, detail="Employee not found")


# ✅ UPDATE Employee
@app.put("/employees/{emp_id}")
def update_employee(emp_id: int, updated_emp: Employee):
    for index, emp in enumerate(employees_db):
        if emp.id == emp_id:
            employees_db[index] = updated_emp
            return {"message": "Employee updated", "data": updated_emp}
    raise HTTPException(status_code=404, detail="Employee not found")


# ✅ DELETE Employee
@app.delete("/employees/{emp_id}")
def delete_employee(emp_id: int):
    for index, emp in enumerate(employees_db):
        if emp.id == emp_id:
            employees_db.pop(index)
            return {"message": "Employee deleted"}
    raise HTTPException(status_code=404, detail="Employee not found")