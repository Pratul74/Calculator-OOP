import calculator
def main():
    cal=calculator.Calculator()
    print("WELCOME TO THE CALCULATOR :)")
    continue_playing=True
    while continue_playing:
        print("\n1.ADD")
        print("\n")
        print("2.SUBTRACT")
        print("\n")
        print("3.DIVISION")
        print("\n")
        print("4.MULTIPLICATION")
        print("\n")
        print("5.PERCENT")
        print("\n")
        print("6.EXIT")
        try:
            choice=int(input("Enter your choice (1-5): "))
        except ValueError:
            print("Please enter a valid choice!")
        if choice==6:
            print("Exiting the calculator...")
            break
        elif choice==1:
            try:
                add1=float(input("Enter the first number: "))
                add2=float(input("Enter the second number: "))
            except ValueError:
                print("Please Enter a valid number....")
                continue
            else:
                add_result=cal.add(add1,add2)
                print(f"Result: {add_result}")
        elif choice==2:
            try:
                sub1=float(input("Enter the first number: "))
                sub2=float(input("Enter the second number: "))
            except ValueError:
                print("Please Enter a valid number....")
                continue
            else:
                subtract_result=cal.subtraction(sub1,sub2)
                print(f"Result: {subtract_result}")
        elif choice==3:
            try:
                div1=float(input("Enter the first number: "))
                div2=float(input("Enter the second number: "))
            except ValueError:
                print("Please Enter a valid number....")
                continue
            else:
                division_result=cal.division(div1,div2)
                print(f"Result: {division_result}")
            
        elif choice==4:
            pass
        elif choice==5:
            pass
        option=input("Do You want to continue type 'Y' if yes else type 'N': ")
        if option.lower()=='y':
            continue
        elif option.lower()=='n':
            continue_playing=False




if __name__=="__main__":
    main()

    



        


