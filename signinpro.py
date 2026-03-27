
class UserExistingError(Exception):
    pass

class UserpasswordstrengthError(Exception):
    pass

class User:
    user_name=set()

    def __init__(self,username,password,email,number):
        self.u_username= username
        self.u_password= password
        self.u_email= email
        self.u_number= number
        self.adduser()
        self.passwordValid()
        print("Account created....")


    def adduser(self):
        if self.u_username in User.user_name:
            raise UserExistingError("User alreaady exsist... try with different username")
        else:
            User.user_name.add(self.u_username)

    def passwordValid(self):
        uc=lc=num=sc=0
        for i in self.u_password:
            if i.isupper():
                uc=uc+1

            elif i.islower():
                lc=lc+1
            
            elif i. isdigit():
                num=num+1

            else:
                sc=sc+1

        if len(self.u_password)<8 or uc==0 or lc==0 or sc==0:
            raise UserpasswordstrengthError("Ypur password is not strong")
def main():
    try:
        username= input("Enter your username:")
        password= input("Enter your password:")
        email=input("Enter your email:")
        number=int(input("Enter your number:"))

   
        u=User(username,password,email,number)
        
    
    except UserpasswordstrengthError as e:
        print(e)

    except UserExistingError as e:
        print(e)


main()
main()