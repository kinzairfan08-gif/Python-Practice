print("\tRock, Paper or Scissors! ")
print("*******************************************")

rock = 0
paper = 1
scissors = 2

Rock ="""
      _______
  ---'   ____)
        (_____)
        (_____)
        (____)
  ---.__(___)"""

Paper="""
      _______
  ---'   ____)____
            ______)
            _______)
           _______)
  ---.__________)"""

Scissors="""
      _______
  ---'   ____)____
            ______)
         __________)
       (____)
  ---.__(___)"""


import random

choice = int (input("What will you choose? \n1.\"0\" for Rock\n2.\"1\" for Paper\n3.\"2\" for Scissors\n"))

if choice == 0:
    print (f"{Rock}")

elif choice == 1:
    print(f"{Paper}")

elif choice == 2:
    print(f"{Scissors}")

computer = random.randint (0,2)
print(f"The computer choose: {computer}")

if computer == 0:
    print(f"{Rock}")

elif computer == 1:
    print(f"{Paper}")

elif computer == 2:
    print(f"{Scissors}")

if choice == computer:
    print("Opps! It's a tie :)")
elif (choice == 0 and computer == 2) or (choice == 1 and computer == 0) or (choice == 2 and computer == 1):
    print ("User Won! YAY :)")
elif (choice == 0 and computer == 1) or (choice == 1 and computer == 2) or (choice ==2 and computer==0):
    print("Computer Won! Oppsies :(\nBetter luck next time.")
