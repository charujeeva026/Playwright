# Question 3 
from unittest import case


test_cases = [
    ("TC01", "Login", "Pass"),
    ("TC02", "Signup", "Fail"),
    ("TC03", "Logout", "Pass"),
    ("TC04", "Profile Update", "Fail"),
    ("TC05", "Password Reset", "Pass")          
]

passed = 0
failed = 0
failed_cases = []

for i in test_cases:
    if i[2] == "Pass":
        passed = passed + 1
    else:
        failed = failed + 1
        failed_cases.append(i)

print(f"Tests passed: {passed}")
print(f"Tests failed: {failed}")

print("Failed test cases:")
for i in failed_cases:  
    print(i)            


# Question 4
