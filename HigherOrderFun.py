# 1: Passing a Function as an Argument
def greeting(name):
    return f"good morning,{name}"
def welcome(func):
    res= func("Jansaida")
    print(res)
welcome(greeting)


def square(x):
    return x**2
def cube(x):
    return x**3
def apply_mul(func,value):
    return func(value)
print(apply_mul(square,2))
print(apply_mul(cube,2))


def apply_operators(fun,value):
    return fun(value)
print(apply_operators(lambda x : x**2 ,2))
print(apply_operators(lambda x : x+3 ,2))

# 2 passing as a return 
def multipire(factor):
    def multipied_by(n):
        return n*factor
    return multipied_by
times2=multipire(2)
print(times2(3))

# filter 
marks=[20,44,57,77,89]
print(list(filter(lambda x : x>=35 ,marks)))

# map
squares=(1,3,2,4,5,6,6,7)
print(tuple(map(lambda x :x**2 ,squares)))

# reduce
from functools import reduce
add=[1,2,3,444,55,66,77]
print(reduce(lambda x,y :x+y ,add))

# 1. Add Country Code to Phone Numbers
# Given phone numbers ["9876543210", "9123456780", "9988776655"], use map()
numbers=["9876543210", "9123456780", "9988776655"]
print(list(map(lambda x : "+91-" +x,numbers)))
# to add +91- before each number.
# 2. Convert Prices from Dollars to Rupees
# Given product prices [10, 25, 40, 100] in dollars, use map() to convert them to
# rupees (1 USD = 83 INR).
price=[10, 25, 40, 100]
print(list(map(lambda x : x*83 ,price)))
# 3. Filter Gmail IDs
# From ["harish@gmail.com", "abc@yahoo.com", "xyz@gmail.com"], use filter() to
# keep only Gmail IDs.
gmail=["harish@gmail.com", "abc@yahoo.com", "xyz@gmail.com"]
print(list(filter(lambda x : "@gmail.com" in x ,gmail)))

# 4. Get Short Product Names
# From ["Pen", "Notebook", "Laptop", "Charger", "Bag"], use filter() to return names
# with length ≤ 5.
products=["Pen", "Notebook", "Laptop", "Charger", "Bag"]
print(list(filter(lambda x : len(x) <=5,products )))

# 5. Convert Names to Usernames
# From ["Harish", "Sushma", "Nandu"], use map() to convert into usernames
# (lowercase with @gmail.com).
# → ["harish@gmail.com", "sushma@gmail.com", "nandu@gmail.com"]

names = ["Harish", "Sushma", "Nandu"]

usernames = list(map(lambda x: x.lower() + "@gmail.com", names))
print(usernames)

# Filter Expired Products
# Given product expiry years [2022, 2023, 2025, 2026], use filter() to keep only
# expired ones (assume current year = 2025).
expiry_years = [2022, 2023, 2025, 2026]
current_year = 2025

expired = list(filter(lambda x: x < current_year, expiry_years))
print(expired)
cards = ["1234567890123456", "9876543210987654"]

masked = list(map(lambda x: '*' * 12 + x[-4:], cards))
print(masked)

# 7. Mask Credit Card Numbers
# From ["1234567890123456", "9876543210987654"], use map() to mask them as
# "************3456".
cards = ["1234567890123456", "9876543210987654"]

masked = list(map(lambda x: '*' * 12 + x[-4:], cards))
print(masked)


# 8. Filter High Salary Employees
# From [25000, 45000, 60000, 15000, 80000], use filter() to return employees with
# salary ≥ 40,000.
salaries = [25000, 45000, 60000, 15000, 80000]

high_salary = list(filter(lambda x: x >= 40000, salaries))
print(high_salary)

# 9. Format Product Labels
# From ["apple", "mango", "orange"], use map() to format them as → "Product:
# Apple".
products = ["apple", "mango", "orange"]

formatted = list(map(lambda x: f"Product: {x.capitalize()}", products))
print(formatted)

# 10. Students Passed
# From student marks [35, 80, 55, 20, 90], use filter() to return students who

# scored ≥ 40.

marks = [35, 80, 55, 20, 90]

passed = list(filter(lambda x: x >= 40, marks))
print(passed)
