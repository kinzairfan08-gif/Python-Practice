#1st method of adding a two digit number (e.g 35 3+5=8)

num = input ("Enter a two digit number?")
first_digit= int(num[0])
second_digit= int(num[1])
print (first_digit + second_digit)


#2nd method of adding a two digit number (e.g 35 3+5=8)

num = input ("Enter a two digit number?")
new_num = int(num)
first_digit = new_num // 10
second_digit = new_num % 10
print(first_digit + second_digit)


#BMI Calculator

height = float(input ("What's your height in meters? ")) 
weight = float(input ("What's your weight in kilograms? "))
#float is used because both height and weight can be in decimal points.

bmi = weight/(height**2)

new_bmi = str(round(bmi,3))     #here (round(bmi,3)) is used to round off bmi value to 3 decimal places 
                                #string is used so that we can use combination string in print statement

print ("Your BMI (Body Mass Index) is = " + new_bmi)

#for bmi in whole number and not deciaml point use int instead of float

new_bmi = int(bmi)
print ("Your BMI (Body Mass Index) is = " + str(new_bmi))

new_bmi = round(bmi)
print ("Your BMI (Body Mass Index) is = " + str(new_bmi))



#How many weeks does a pers has left to live?

age = int(input ("what's your age?"))
years = 52
total_weeks = years*90
person_weeks = age*52
weeks_left = total_weeks - person_weeks

print (f"You have {weeks_left} weeks left to live") #here we've used f string rather than converting from int to string.


#Final Project: Tip Calculator

bill= int(float(input("What's your total bill? $")))
tip = int(input("what tip would you like to give! 10, 12 or 15?"))
split = int(float (input("How many people would you like to split your bill among?")))
split_bill = int(bill/split)            #finding bill for one person
total_tip = (tip/100)*split_bill        #calculating each persons tip
total_bill = total_tip + split_bill

print (f"The total bill each person will pay including tip would be $ {total_bill}")