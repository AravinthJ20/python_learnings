s_username="Aravinth"
s_password="Pass"

username=input("Enter value for username")
password=input("Enter value for password")

def validate():
    if(s_username==username and s_password):
        return True
    else:
        return False
a=validate()
print(a)
