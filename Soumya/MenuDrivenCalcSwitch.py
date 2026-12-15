n1 = float(input("Enter a number: "))
n2 = float(input("Enter a number: "))
print("1:Add | 2:Subtract | 3:Multiply | 4:Divide | 5:Exit")
choice = input("Enter choice: 1/2/3/4/5: ")
match choice:
    case "1":
        print("sum: ", n1+n2)
    case "2":
        print("difference: ", n1-n2)
    case "3":
        print("product: ", n1*n2)
    case "4":
        if n2 == 0:
             print("Zero division error")
        else:
             print("quotient: ", n1/n2)
    case "5":
            print("Exit")
            break