#Using a try and except
try:
    number = int(input("Enter a number: "))
    print("The number entred is",number)
except ValueError as ex:
    print("Exception:", ex)