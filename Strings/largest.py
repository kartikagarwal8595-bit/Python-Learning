a = int(input("Enter the 1st number = "))
b = int(input("Enter the 2nd number = "))
c = int(input("Enter the 3rd number = "))

if a > b:
    if a > c:
        print("The largest no. is", a)
    else:
        print("The largest no. is", c)
else:
    if b > c:
        print("The largest no. is", b)
    else:
        print("The largest no. is", c)
