print("WELCOME TO CLI CALCULATOR")

print("CHOOSE OPERATION FROM FOLLOWING:")

print(" 1-addition \n 2-subtraction \n 3-multiplication \n 4-divison")

choice=input("\nenter your choice: ")

if(choice=="1" or choice=="2" or choice=="3" or choice=="4"):
    a=int(input("enter first number: "))
    b=int(input("enter second number: "))
  #  op=input(("enter operator(+,-,*,/): "))
    if(choice=="1"):
         print(a+b)
    elif(choice=='2'):
         print(a-b)
    elif(choice=='3'):
        print(a*b)
    elif(choice=='4'):
         print(a/b)
    else:
         print("enter correct input")     
else:
     print("enter correct value")




# num1=int(input("enter first number: "))
# num2=int(input("enter second number: "))
# op=("enter operator(+,-,*,/): ")
#       if(op=="+"):
#             print(a+b)
#       elif(op=='-'):
#              print(a-b)
#       elif(op=='*'):
#             print(a*b)
#       elif(op=='/'):
#             print(a/b)
#       else:
#             print("enter correct input")  





# ''''''''''
# a=int(input("enter your first number:"))
# b=int(input("enter your second number:"))

# op=input("enter operator:")

# if(op=="+"):
#     print(a+b)
# elif(op=='-'):
#     print(a-b)
# elif(op=='*'):
#     print(a*b)
# elif(op=='/'):
#     print(a/b)
# else:
#     print("enter correct input")
#     '''''''''
