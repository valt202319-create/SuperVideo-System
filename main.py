print("Welcome to the SuperVideo's System ")
def Info_User():
    Username = input("Enter your Username : ")
    Password = input("Enter your password : ")
    Age = int(input("Enter your Age: "))
    return Username , Password , Age
Username,Password ,Age = Info_User()
for processing in range(4):
  print("Processing..........")
Check_information = input("So are you sure about your information : yes / no    "
"" ).lower()
if Check_information == "yes":
  print(" okay so you are sure that your information is correct ")
elif Check_information == "no":
    print("So let's form the information again")
    exit()
else:
    print("Error System")


List = ["view data","add data", "exit"]
print(List)
Answer_List = input(" So you choose from the List " ).lower()
if Answer_List == "view data":
  print(Username)
  print(Password)
  print(Age)
elif Answer_List == "add data":
  quit()
elif Answer_List == "exit":
  print("Running")
for processing in range(5):
  print("Processing")

List_Contact = ["add email" , "add phone number"]
print(List_Contact)
Question = input("Which type of data do you want to add ")
Choose1 = "Add email"
Choose2 = "Add phone number"
Phone_Number = input("Enter your phone number : ")
Account = input("Enter your Email: ")
if Question == "add email":
  print("Okay")
  print(Account)
  for running in range(5):
     print("Successfully added")
  print("Success")
elif Question == "add phone number":
  print("okay")
  print(Phone_Number)
  for running in range(5):
   print("Successfully added")
else:
  quit()

Question2 = input("Do you want to view your information?  yes/ no")
View_Account = Username + Password + Age + Phone_Number + Account
if Question2 == "yes":
  print(Username + Password + Age + Account + Phone_Number)
elif Question2 == "no":
  print("okay no problem")