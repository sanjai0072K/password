class user:
    user_name=set()
    def __init__(self,user_name,password,email,number):
        self.u_user_name = user_name
        self.u_password = password
        self.u_email = email
        self.u_number= number
        self.adduser()
        self


user_name=input("enter your name: ")
password=input("enter your password: ")
email=input("enter your email:")
number=input("enter your mobile number")

u=user(user_name,password,email,number)