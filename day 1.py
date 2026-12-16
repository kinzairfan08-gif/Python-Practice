#output/print function

print ("Hello World :)")
print ("hi"+" "+"there! :)")

#merging inputs and output function

name = input ("whats your name? ")   #here we've stored user name in the varible name for later use.
print ("Hello :) " + name + "\n" + "Welcome!, To the world of Programming:)")

#name = input ("whats your name?"){write this before the above print stament so that it wont ask again}
ename = input ("What's your enemy's name? ")
print ("Hi!" + " " + " :> \n" + "Be Carefull! of " + ename + " :o")

#len(name) {here simply writting len wont print the length of the name, we have to use print funtion to actually print it}
print ("Your name has " + str(len(name)) + " character! :)")   #now this will work

#Another way for len for any name input
print ("Your enemy's name has " + str(len(ename)) + " Characters!")

#input function

print("Enter two numbers to multiply them:")
num1 = float(input("Enter your first number="))
num2 = float(input("Enter your second number="))

print (num1*num2)

#Variable

a = name
b = ename

temp = a
a=b
b=temp

print (" A CATASTROPHY!!! \n" + "Your name is now " + a + "and your enemy's name is " + b + "\n" + "You have been cursed!!! :o")

#Brand name Generator !!!

print ("\t \t Welcome to Brand Generator! \t \t")
print ("\n\t \t _______________________________________________________\t \t \n")
print("\n Here you can generate a name for your brand! ")

vibes = input ("What's the vibe of your brand?")
function = input ("What does your brand do?")
style = input ("What's the style of your brand?")
themes = input ("What's the theme of your brand?")

dark = ["Dark", "Gothic", "Mysterious", "Eerie", "bloody", "Sinister", "black", "Red", "Raven", "Spooky", "Crimson", "Shadow", "Vampire", "Witchy", "Haunted", "Cursed", "Demonic", "Grim", "Macabre", "Twilight"]
cute = ["Cute", "Adorable", "Lovely", "Feminine", "Sweet", "Kawaii", "Pretty", "Delightful", "Darling", "Endearing", "Pearl", "Whimsical", "Rose", "Fanciful", "Enchanting", "Magical", "Disney", "Fairy"]
luxury = ["Luxury", "Elegant", "Chic", "Sophisticated", "Opulent", "Glamorous", "Refined", "Prestigious", "High-end", "Exclusive", "Lavish", "Sumptuous", "Polished", "Upscale", "Stylish", "Classy"]

print ("The name of your brand could be " + vibes + " " + style +" " + "!!!")
