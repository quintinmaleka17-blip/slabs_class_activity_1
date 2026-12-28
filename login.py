# Author: Quintin

Name = input("Enter Name ")
Email = input("Enter Your Email ")
password = input("Enter Password ")

def Vintjos_cafe_login(Name, Email, password):
    """ The funtion is meant to allow a client to successfully login
    """

    if Name == "Vintjo" and Email == "Vintjos17@icloud.com" and password == "@Vintjos17": 
        return True
    else:
        return False

result = Vintjos_cafe_login(Name, Email, password)

if result:
    print("Login Successful! ")
else:
    print("Login Failed! ")

