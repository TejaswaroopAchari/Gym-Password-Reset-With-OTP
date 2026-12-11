from reset import reset_password

while True:
    print("\n1. Reset Password")
    print("2. Exit")

    try:
        ch = int(input("Enter Choice: "))

        if ch == 1:
            reset_password()

        elif ch == 2:
            print("Thank You!")
            break

        else:
            print("Invalid Choice")

    except ValueError:
        print("Enter Numbers Only")