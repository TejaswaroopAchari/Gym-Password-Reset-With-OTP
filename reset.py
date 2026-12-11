import random

def reset_password():

    try:
        mid = input("Enter Member ID: ")
        mobile = input("Enter Mobile Number: ")

        with open("gym.txt", "r") as f:
            data = f.readlines()

        for i, line in enumerate(data):
            a = line.strip().split(",")

            if a[0] == mid and a[1] == mobile:

                otp = random.randint(100000, 999999)
                print("Your OTP:", otp)

                if input("Enter OTP: ") != str(otp):
                    print("Wrong OTP")
                    return

                new = input("Enter New Password: ")

                if len(new) < 8 or not any(c.isdigit() for c in new):
                    print("Weak Password")
                    return

                if new == a[2]:
                    print("Old password cannot be reused")
                    return

                data[i] = mid + "," + mobile + "," + new + "\n"

                with open("gym.txt", "w") as f:
                    f.writelines(data)

                print("Password Reset Successful!")
                return

        print("Invalid Member Details")

    except OSError:
        print("File Error")