# 6. Employee Salary Slip: Develop a Python program that generates an employee salary slip
#  by calculating allowances and the final gross salary from the basic salary.
name = input("Enter employee name: ")
emp_id = input("Enter employee ID: ")
basic = float(input("Enter basic salary: "))

hra = basic * 0.20
da = basic * 0.10
ta = basic * 0.05

gross = basic + hra + da + ta

print("\n========== SALARY SLIP ==========")
print("Employee Name :", name)
print("Employee ID   :", emp_id)
print("Basic Salary  :", basic)
print("HRA (20%)     :", hra)
print("DA (10%)      :", da)
print("TA (5%)       :", ta)
print("Gross Salary  :", gross)
print("=================================")