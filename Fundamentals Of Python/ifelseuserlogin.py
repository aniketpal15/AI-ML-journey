name = input("Enter your name : ")

adminname = "aniketpal"
username = "rijupal"
password = "1509"

if (name == adminname):
    print("hi admin")
    realpassword = input("Enter your password : ")
    if (realpassword == password):
        print("Hello admin you are login")
    else:
        print("Enter correct password")
elif (name == username):
    print("hi user")
    realpassword = input("Enter your password : ")
    if (realpassword == password):
        print("Hello User you are login")
    else:
        print("Enter correct password")
else:
    print("sorry you are not a user or admin please signup first please")
