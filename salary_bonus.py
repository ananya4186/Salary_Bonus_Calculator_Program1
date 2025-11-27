import sys

if len(sys.argv) == 2:
    script_name = sys.argv[0]
    salary = float(sys.argv[1])
    print("User provided input salary:")
else:
    script_name = sys.argv[0]
    salary = 50000.0
    print("No input given – using default salary:")

bonus = 0.10 * salary
total_salary = salary + bonus

print("Script Name:", script_name)
print("Salary:", salary)
print("Bonus amount:", bonus)
print("Total salary after bonus:", total_salary)
