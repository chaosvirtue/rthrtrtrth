user_name = input("what is your name? ")
print("hello, "+user_name+"!")
password = input("what is the password? ")
isCorrectNow= False

while not isCorrectNow:
  if user_name == "sam" and password == "frazier":
    print("you have logged in successfully!")
    isCorrectNow = True
  else:
    print("WRONG!!! STOP HACKING!!!!! I'll give you another chance...")
    user_name = input("what is your name? ")
    password = input("what is the password? ")
