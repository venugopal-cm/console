def get_employee_details():
    print("=== Enter Employee Details ===")
    emp = {}
    emp["ID"] = input("Employee ID: ")
    emp["Name"] = input("Full Name: ")
    emp["Phone"] = input("Phone Number: ")
    emp["Department"] = input("Department: ")
    emp["Experience"] = input("Experience (Years): ")
    emp["Email"] = input("Email: ")
    emp["Address"] = input("Address: ")
    emp["Education"] = input("Education: ")
    return emp


def get_monthly_data():
    print("\n=== Enter Monthly Salary Details ===")
    months = ["Jan", "Feb", "March", "April", "May", "June",
              "July", "Aug", "Sep", "Oct", "Nov", "Dec"]
    monthly_data = []

    for month in months:
        print(f"\n--- {month} ---")
        try:
            salary = float(input("Enter Salary: ₹"))
        except:
            salary = 0
        try:
            pt = float(input("Enter PT (Professional Tax): ₹"))
        except:
            pt = 0
        try:
            leaves = int(input("Enter Leaves: "))
        except:
            leaves = 0

        paid = (salary - (leaves * 1000)) - pt
        monthly_data.append({
            "Month": month,
            "Salary": salary,
            "PT": pt,
            "Leaves": leaves,
            "Paid": paid
        })

    return monthly_data


def calculate_summary(monthly_data):
    total_salary = sum(item["Salary"] for item in monthly_data)
    total_pt = sum(item["PT"] for item in monthly_data)
    total_leaves = sum(item["Leaves"] for item in monthly_data)
    total_paid = sum(item["Paid"] for item in monthly_data)

    # TDS Calculation
    tds = 0
    if total_salary > 3000000:
        tds = total_salary * 0.30
    elif total_salary > 2000000:
        tds = total_salary * 0.20
    elif total_salary > 1500000:
        tds = total_salary * 0.15
    elif total_salary > 1000000:
        tds = total_salary * 0.10
    elif total_salary > 500000:
        tds = total_salary * 0.05

    net_paid = total_paid - tds

    return {
        "Total Salary": total_salary,
        "Total PT": total_pt,
        "Total Leaves": total_leaves,
        "Total Paid Before TDS": total_paid,
        "TDS": tds,
        "Net Paid": net_paid
    }


def display_report(emp, monthly_data, summary):
    print("\n\n========== Employee Report ==========")
    for key, value in emp.items():
        print(f"{key}: {value}")

    print("\n----- Monthly Salary Details -----")
    print(f"{'Month':<10}{'Salary':>10}{'PT':>10}{'Leaves':>10}{'Paid':>15}")
    for item in monthly_data:
        print(f"{item['Month']:<10}{item['Salary']:>10.2f}{item['PT']:>10.2f}{item['Leaves']:>10}{item['Paid']:>15.2f}")

    print("\n----- Financial Summary -----")
    for key, value in summary.items():
        if isinstance(value, float):
            print(f"{key}: ₹{value:,.2f}")
        else:
            print(f"{key}: {value}")


# ==== Main Program ====
employee = get_employee_details()
monthly = get_monthly_data()
summary = calculate_summary(monthly)
display_report(employee, monthly, summary)
