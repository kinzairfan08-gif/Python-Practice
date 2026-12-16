#if/else condition

print ("\t \t \t \t Welcome to the roller coster ride! :)")
print ("\t \t \t ______________________________________________________")
height = float(input("What's your height in meters?"))

if height >= 1.20:
    print ("Your eligible to take the ride's!")
    age = int(input("What's your age?"))
    if age >= 45 and age <= 55:
        bill = 0 #here bill's for picture calculation
        print ("You eligible for a free ride yay!")
    elif age > 18:
        bill = 15
        print ("Your ticket for the ride would be 15$.")
    elif age >= 12 and age <= 18:
        bill = 7
        print ("Your ticket for the ride would be 7$")
    else:
        bill = 5
        print ("Your ticket for the ride would be 5$.")


    picture = input ("Do you want a picture of yourself in the ride?")
    if picture == "yes":    #""double quotation tells the compiler if the user reterns yes do this else do that.
        bill +=5
        print (f"Great! Your total bill would be {bill}$")
    else:
        print("Enjoy your ride!")
else:
    print ("Sorry!, you first have to grow your height to sit in this ride.")
    print ("Better Luck Next Time!")


# BMI Calculator 2.0

height = float(input("What's your height in m?"))
weight = float(input("What's your weight in kg's?"))

bmi = weight/(height**2)
bmi = round (bmi,2) #here we're using round for presion and not int to reomve decimal place

if bmi < 18.5:
    print (f"Your BMI is {bmi}, you are under weight.")
elif bmi >= 18.5 and bmi < 25:
    print (f"Your BMI is {bmi}, your weight is normal.")
elif bmi >=25 and bmi <30:
    print (f"Your BMI is {bmi}, you are slightly overweight.")
elif bmi >= 30 and bmi < 35:
    print (f"Your BMI is {bmi}, you are obese.")
else:
    print(f"Your BMI is {bmi}, your clinically obese.")


#Leap year according to 400, 4 and 100 (methode 1)

year = int(input("Enter a year:"))

if year%400==0:
    print ("It's a leap year")  #we're writting 400 before 4 so that in any case it will check all conditions.
elif year%100==0:
    print ("It's not a leap year")
elif year%4==0:
    print ("It's a leap year")
else:
    print ("It's not a leap year")


#Leap year according to 4, 100, 400 (method 2)

year = int(input("Enter a year:"))

if year%4==0:   #if year is perfectly divisible by 4 then;
    if year%100==0:    #check if year is perfectly divisible by 100 then;  #we know; year/100 and has no remainder/decimal answer then it is not a leap year
        if year%400==0:    #check if year is perfectly divisible by 400 if true;
            print ("It's a leap year")
        else:
            print ("It's not a leap year")
    else:
        print ("It's a leap year")
else:
    print ("its not a leap year")


#Pizza Order (method 1)

print("Thank you for choosing Python Pizza Deliveries!")

size = input("What the size of the pizza you want to order?") 
add_pepperoni = input("Do you want extra papperoni?") 
extra_cheese = input("Do you want extra cheese?") 


if size == "large":
    bill = 25
    if add_pepperoni == "yes":
        bill+=3
    if extra_cheese == "yes":
        bill+=1

elif size == "medium":      #we can also simply use if no need for elif it does the same thing and shows no error
    bill = 20
    if add_pepperoni == "yes":
        bill+=3
    if extra_cheese == "yes":
        bill+=1

elif size == "small":
    bill = 15
    if add_pepperoni == "yes":
        bill+=2
    if extra_cheese == "yes":
        bill+=1

print (f"You'r final bill would be {bill}$.")


#Pizza order (method 2)

print("Thank you for choosing Python Pizza Deliveries!")

size = input("What the size of the pizza you want to order?") 
add_pepperoni = input("Do you want extra papperoni?") 
extra_cheese = input("Do you want extra cheese?") 

bill = 0

if size == "small":
    bill = 15
elif size == "medium":
    bill = 20
else:
    bill = 25

if add_pepperoni == "yes":
    if size == "small":
        bill+=2
    else:
        bill+=3

if extra_cheese == "yes":
    bill += 1

print(f"Your final bill would be ${bill}.")

#love Calculator

print ("Your love score is getting calculated...")
name_1 = input ("Enter your full name =")
name_2 = input ("Enter your crush's name =")

combine = name_1 + name_2

lower_name = combine.lower()

t = lower_name.count ("t")
r = lower_name.count ("r")
u = lower_name.count ("u")
e = lower_name.count ("e")

first_digit = t+r+u+e

l = lower_name.count ("l")
o = lower_name.count ("o")
v = lower_name.count ("v")
e = lower_name.count ("e")

second_digit = l+o+v+e

love_score = int(str(first_digit)+ str(second_digit))

if love_score >= 10 or love_score <= 90:
    print (f"Your love score is {love_score}, you go together like coke and mentos.")
elif love_score >= 40 or love_score <=50:
    print (f"Your love score is {love_score}, you go alright together.")
else:
    print (f"Your love score is {love_score}.")


#write a program to calculate the consonats in a string 
#the letters except a,e,i,o,u

word = input ("Enter a word: ")
