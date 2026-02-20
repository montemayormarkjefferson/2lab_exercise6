def userNum():
    num1 = input("Enter your first number: ")
    num2 = input("Enter your second number: ")
    num3 = input("Enter your third number: ")
    
    if num1 > num2 and num1 > num3:
        print("\n", num1, "is the greatest number compared to the others")
    elif num2 > num1 and num2 > num3:
        print("\n", num2, "is the greatest number compared to the others")
    else:
        print("\n", num3, "is the greatest number compared to the others")
            
userNum()