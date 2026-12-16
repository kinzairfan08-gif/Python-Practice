#Head Tails game 

print ("Hello! and Welcome to the Heads & Tail game :)")

import random #used to import random function
random_int = random .randint(0,1)

if random_int == 0:
    print ("Heads")
else:
    print ("Tails")