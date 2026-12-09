#Employee Salary Calculator

def salary():
    name = input("Enter employee name: ")
    emp_id = input("Enter employee ID: ")
    designation = input("Enter designation: ")
    basic = float(input("Enter basic salary: "))

    hra = basic * float(input("HRA %: ")) / 100
    medical = basic * float(input("Medical %: ")) / 100
    other = basic * float(input("Other allowance %: ")) / 100
    pf = basic * float(input("PF %: ")) / 100
    deduction = float(input("Other deductions: "))

    hours = float(input("Overtime hours: "))
    rate = float(input("Hourly rate: "))

    gross = basic + hra + medical + other
    total_deduction = pf + deduction
    net = gross - total_deduction
    overtime = hours * rate
    payable = net + overtime

    print("\n--- SALARY STATEMENT ---")
    print("Name:", name)
    print("ID:", emp_id)
    print("Designation:", designation)
    print("Basic Salary:", basic)
    print("HRA:", hra)
    print("Medical Allowance:", medical)
    print("Other Allowance:", other)
    print("Gross Salary:", gross)
    print("PF:", pf)
    print("Total Deductions:", total_deduction)
    print("Net Salary:", net)
    print("Overtime Payment:", overtime)
    print("Total Salary Payable:", payable)

    return payable


n = int(input("Enter number of employees: "))
total = 0

for i in range(n):
    print("\nEmployee", i + 1)
    total += salary()

print("Total salary of all employees:", total)
