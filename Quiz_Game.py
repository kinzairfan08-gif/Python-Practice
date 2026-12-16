print("\t\tQuiz!\t\t")
print("**********************\n\n")

answer = input("Do you want to give the quiz? ").title()

if answer == "Yes":

        print("\nLet's take your test! ")
        point = 0

        question = input("What does CPU stands for? ").title()

        if question == "Central Processing Unit":
            print("Correct!")
            point+=1
        else:
            print("Incorrect!")

        question = input("What does CU stands for? ").title()

        if question == "Control Unit":
            print("Correct!")
            point+=1
        else:
            print("Incorrect")

        question = input ("What does DBMS stands for? ").title()

        if question == "Database Management System":
            print("Correct!")
            point+=1
        else:
            print("Incorrect")

        question = input ("What does SSD stands for? ").title()

        if question == "Solid State Disk":
            print("Correct!")
            point+=1
        else:
            print("Incorrect!")

        question = input ("What does USB stands for? ").title()

        if question == "Universal Serial Bus":
            print("Correct!")
            point+=1
        else:
            print("Incorrect!")

        question = input("What does UPS stands for? ").title()

        if question == "Uninterruptible Power Supply":
            print("Correct!")
            point+=1
        else:
            print("Incorrect!")

        question = input ("What does HTTP stands for? ").title()

        if question == "HyperText Transfer Protocol":
            print("Correct!")
            point+=1
        else:
            print("Incorrect!")

        question = input ("What does URL stands for? ").title()

        if question == "Uniform Resource Locator":
            print("Correct!")
            point+=1
        else:
            print("Incorrect!")
            
        print("Game Over!")
        print(f"The total points you scored are: {point}")

else:
    print("Opps! Let's take your test some other time.")
    quit()

