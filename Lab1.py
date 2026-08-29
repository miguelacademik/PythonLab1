# Problem 1 Arithmetic Operations.
import math

r = 5
a = math.pi * 5**2
v = (4 / 3) * math.pi * r**3
a_side = 3
b_side = 4
# c_side_sq = a_side**2 + b_side**2 # Example of using c as a variable.
pyt = math.sqrt(a_side**2 + b_side**2)

# Problem 2 String Manipulation.
first_name = "Miguel"
last_name = "Sandoval"
full_name = first_name + " " + last_name
name_len = len(full_name)

print(a, v, pyt, name_len, full_name, full_name.upper(), full_name.lower())

# Problem 3: Variable and Data Types
age = 34
height = 5.9
weight = 200
inches = height * 12
print(type(age), type(height), type(weight))
bmi = (weight / inches**2) *703
print(bmi)