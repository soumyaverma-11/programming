a = input("Calculate area of (square, triangle, rectangle, circle): ")
match a:
    case 'square':
        s = int(input("Enter side: "))
        print("Area = ", s*s)
    case 'rectangle':
        l = int(input("Enter length: "))
        b = int(input("Enter breadth: "))
        print("Area = ", l*b)
    case 'triangle':
        h = int(input("Enter height: "))
        c = int(input("Enter base: "))
        print("Area = ", (1/2)*c*h)
    case 'circle':
        r = float(input("Enter radius: "))
        print("Area = ", 3.14*r*r)