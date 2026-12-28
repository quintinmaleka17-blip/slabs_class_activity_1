# Author: Quintin


def Vintjos_cafe_signup():
    """The purpose to allow a client to  sign up
    """
    print("welcome to vintjo's cafe! ")
    print("Please create your account below. ")

    Name = input("Enter your name ")
    Surname = input("Enter your surname")
    create_password = input("Create your password ")
    confirm_password = input("Confirm password ")

    if create_password == confirm_password:
        print("Signup successful! ")
        print("Welcome to Vintjo's cafe"," ", Name)

        return True
    else:
        print("password do not match! ")
        print("please try again. ")

        return False

result = Vintjos_cafe_signup()

if result:
    print("Your account has been created. ")
else:
    print("Signup failed! ")

