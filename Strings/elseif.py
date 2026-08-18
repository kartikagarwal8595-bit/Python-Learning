a = int(input("Enter your marks of 1st subject= "))
b = int(input("Enter your marks of 2nd subject= "))
c = int(input("Enter your marks of 3rd subject= "))
d = int(input("Enter your marks of 4th subject= "))
e = int(input("Enter your marks of 5th subject= "))

sum = a + b + c + d + e
avg = sum / 5
print("Your total marks are", sum)
print("Your percentage is", avg)

if avg > 95:
    print("The grade is A+")
elif avg > 90:
    print("The grade is A")
elif avg > 80:
    print("The grade is B")
elif avg > 70:
    print("The grade is C")
elif avg > 60:
    print("The grade is D")
elif avg > 45:
    print("The grade is E")
else:
    print("FAIL")
