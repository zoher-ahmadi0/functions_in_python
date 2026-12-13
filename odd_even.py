def check_number(number):
    if number %2 == 0:
        return "number is even."
    else:
        return "number is odd."

    
number = int(input("enter number:"))
print(check_number(number))
