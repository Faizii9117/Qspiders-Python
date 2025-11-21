# from abc import ABC,abstractmethod
# class instagranlogin(ABC):
#      @abstractmethod
#      def username(self,un):
#          ...

#      @abstractmethod
#      def password(self,pswd):
#          ...

# class user(instagranlogin):
#     def username(self, un):
#          print("username is valid")

def password(pswd):
    min_len=8
    max_len=15

    uc=0
    lc=0
    sc=0
    num=0
    space=0

    for i in pswd:
        if i.isdigit():
            num+=1
        elif i.islower():
             lc+=1
        elif i.isupper():
             uc+=1
        elif i.isspace():
             space +=1
        else:
             sc+=1

    if uc>=1:
        if lc>=1:
            if sc>=1:
                if num>=1:
                    if len(pswd)>=min_len:
                        if len(pswd)<=max_len:
                            if space ==0:
                                print("password is valid")
                            else:
                                print("password should not contain space")
                        else:
                            print("password should not exeed 15 char")
                    else:
                        print("minimum length of password should be greater than 8")
                else:
                    print("password should contain combination of number and character")
            else:
                print("atleast 1 special character should be required")
        else:
            print("atleast 1 lower case character should be required")
    else:
        print("atleast 1 Uppercase character should be required")


# def login(self,un,pswd):
#      self.username(un)
#      self.password(pswd)

# obj=user()
# obj.login("rahul","rahul@123")


# obj1 = instagranlogin()
password("Farhan@123")