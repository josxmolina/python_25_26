# #Challenges tema 1
# #1
# print("Challenge 1")
# name = input("Please input your name: ")
# print("Hello",name)
# print()
# 
# #2
# print("Challenge 2")
# name = input("Please input your name: ")
# surname = input("Please input your surename: ")
# print("Hello",name, surname)
# print()
# 
# #3
# print("Challenge 3")
# print("What do you call a bear with no teath? \nA gummy bear!")
# print()
# 
# #4
# print("Challenge 4")
# n1 = int(input("Input one number: "))
# n2 = int(input("Input other number: "))
# print("The total is:",n1+n2)
# print()
# 
# #5
# print("Challenge 5")
# n1 = int(input("Input one number: "))
# n2 = int(input("Input other number: "))
# n3 = int(input("Input other number: "))
# print("The total is:",(n1+n2)*n3)
# print()
# 
# #6
# print("Chalenge 6")
# slices = int(input("Input the number of slices you started with: "))
# eaten = int(input("Input the number of slices tha you ate: "))
# print("you have",slices-eaten,"slices left")
# print()
# 
# #7
# print("Challenge 7")
# name = input("Please input your name: ")
# age = int(input("Please input your age: "))
# print(name,"next birthday you will be",age+1)
# print()
# 
# #8
# print("Challenge 8")
# bill = int(input("Input the total bill: "))
# diners = int(input("Input the number of diners: "))
# print("Each person have to pay:",bill/diners,"$")
# print()
# 
# #9
# print("Challenge 9")
# days = int(input("Input a number of days: "))
# hours = days * 24
# minutes = hours * 60
# seconds = minutes * 60
# print("Hours:",hours," Minutes:",minutes,"Seconds:",seconds)
# print()
# 
# #10
# print("Challenge 10")
# pounds = 2204
# weight = int(input("Input a weight in kg: "))
# print("The weight in pounds is:",weight*pounds)
# print()
# 
# #11
# print("Challenge 11")
# n1 = int(input("Input a number over 100: "))
# n2 = int(input("Input a number under 10: "))
# difference = n1//n2
# print("The first number is",difference,"times bigger than the second one")
# print()
# 
# #12
# print("Challenge 12")
# n1 = int(input("Input one number: "))
# n2 = int(input("Input other number: "))
# if(n1 > n2):
#     print(n2, n1)
# else:
#     print(n1,n2)
# print()
#
# #13
# print("Challenge 13")
# n1 = int(input("Input a number under 20: "))
# if(n1 >= 20):
#     print("Too high")
# else:
#     print("Thank you")
# print()
#
# #14
# print("Challenge 14")
# n1 = int(input("Input a number between 10 and 20: "))
# if((n1 >= 10) and (n1<= 20)):
#     print("Thank you")
# else:
#     print("Incorrect answer")
# print()
#
# #15
# print("Challenge 15")
# colour = input("Input your favourite colour: ")
# if((colour == "red" )or(colour == "Red")or(colour == "RED")):
#     print("I like red too")
# else:
#     print("I don`t like",colour," I prefer red")
# print()
#
# #16
# print("Challenge 16")
# rain = input("Is rainning outside? ")
# rain = str.lower(rain)
# if(rain == "yes"):
#     windy = input("Is also windy? ")
#     windy = str.lower(windy)
#     if(windy == "yes"):
#         print("It is too windy for an umbrella")
#     else:
#         print("Take an umbrella")
# else:
#     print("Enjoy your day!!")
# print()
#
# #17
# print("Challenge 17")
# age = int (input ("What is your age? "))
# if (age >= 18):
#     print ("You can vote")
# elif (age == 17):
#     print ("You can learn to drive")
# elif (age == 16):
#     print ("You can buy a lottery ticket")
# else:
#     print ("You can go Trick-or-Treating")
# print()
#
# #18
# print("Challenge 18")
# num = int (input("Enter a number: "))
# if (num <10):
#     print("Too low")
# elif (num >=10 and num <=20):
#     print("Correct")
# else:
#     print ("Too high")
# print()
#
# #20
# print("Challenge 20")
# name = input("Input your name: ")
# length = len(name)
# print("Your name",name,"have a length of",length,"caracters")
# print()
#
# #21
# print("Challenge 21")
# name = input("Input your name: ")
# surname = input("Input your surname: ")
# complete = name + " " + surname
# print("Your name is",complete,"and your total name length is", len(complete))
# print()
#
# #22
# print("Challenge 22")
# name = input("Input your name: ")
# surname = input("Input your surname: ")
# complete = name.title() +" "+ surname.title()
# print("Your name is",complete)
# print()