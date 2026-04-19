a = input("PLease enter a single character")

if (type(a) is str and len(a) == 1) :
    print("valid input")
    print("ASCII value is" ,ord(a))
else :
    print("Enter a valid input")


