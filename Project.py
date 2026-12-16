print ("""                                              .;;;, .;;;,                   .;;;, .;;;,
                                           .;;;,;;;;;,;;;;;,.;;;,       .;;;.,;;;;;,;;;;;,;;;.
                                          ;;;;xXXxXXxXXxXXxXXx;;;. .,. .;;;xXXxXXxXXxXXxXX;;;;;
                                      .,,.`xXX'             `xXXx,;;;;;,xXXx'            `XXx;;,,.
                                     ;;;;xXX'                  `xXXx;xXXx'                 `XXx;;;;
                                     `;;XX'                       `XXX'                      `XX;;'
                                    ,;;,XX                         `X'                        XX,;;,
                                    ;;;;XX, To all the good girls who want a man to push her ,XX;;;;
                                     ``.;XX,     against the romance section and whisper    ,XX;,''
                                       ;;;;XX,           "Which book, darling?"           ,XX;;;;
                                        ```.;XX,                                        ,XX;,'''
                                           ;;;;XX,                                    ,XX;;;;
                                            ```,;XX,                                ,XX;,'''
                                                ;;;;XX,                          ,XX;;;;
                                                 ````,;XX,                    ,XX;, '''
                                                     ;;;;;XX,              ,XX;;;;
                                                      `````,;XX,        ,XX;,''''     
                                                           ;;;;;XX,  ,XX;;;;;
                                                            `````;;XX;;'''''
                                                                 `;;;;'
""")


print ("\t _______________________________________________________________________________________________________________________\t\t")
print ("\t\t\t\t\t\t\t\t 11:45 PM \t\t\t\t\t")

user_name = input ("What name do you want for your FMC?: ").title() #for converting maya to Maya.
lower_user = user_name.lower()
#user_age = input ("How old do you want your FMC: \n")

print ("The streets are dead silent, save for the hum of a flickering neon board.\n")
print (f"{user_name} is walking back to her place after hours of debugging,\nfueled entirely by caffeine, spite and the fact that she had a project to submit.\n")
print (f"She and her three friends Alexie, Sergie and Roman,\nare all studying Computer Science at Lomonosov University in Moscow.\n")
print (f"They were walking to their shared appartment, chatting about their day...\n")
print ("Alexie: You're actaully going to study after you reach home?!") 
print ("\t 1. Obviously no!")
print ("\t 2. Obviously yes!")
answer = input ()

if answer == "1":
    print ("Sergie: Thank God!, i thought you wanted a distinction at university or something...")
else:
    print ("Sergie: You're actually insane, book nerd!")

print(f"Roman is halfway through telling {lower_user} a ridiculous story about one of their professors when—\n")
print ("\t\t\t\t BANG!!!\n")
print ("Everyone stops dead in their tracks, and then-\n")
print ("\t\t\t\t BANG!!!\n")
print ("This time the gunshot was closer than the last one.\n")
print("Alexie looks towards the end of the alleyway but its completely quiet.\n")
print ("Alexie: (quietly) Was that...a gunshot?.\n")
print ("Roman:(whispers) Guys we should leave quikly this place is not safe.\n")
print (f"Sergie: Yes we should before we get killed or hurt. {user_name}?")
print (f"ALexie: {user_name} now is not the time to freeze up.\n")
print (f"ALexie starts dragging {user_name}-\n")
print ("\t\t\t\t BANG!!!\n")
print ("Alexie:We're leaving. Now.")

print (f"{user_name}: Wait!.")
answer = input (f"What will {user_name} do?")
print ("\t 1. Run with her friends?\n")
print ("\t 2. Convince them to hide? \n")
print ("\t 3. Call the police? \n")
print ("\t 4. Convince her friends to investigate?")

if answer == 1:
    print ("They run out of the alleyway and onto the main road. Back to safety.\nThen take a cab and go to their appartment, as if nothing happened.\n")
    print (f"The next day {user_name} and her friends had a day off from class so they were all at home resting.\n")
    print (f"{user_name} was in her room sleeping when her phone started rinnging, she ignored it once but the call's kept comming until she sat up with a frustrated groan and picked up the call.")
    print (f"{user_name}: (frustrated) Hi, Who's calling?")
    responce = input ("What is the call about?")
    print ("\t 1. It's from University Addmistration")
    print ("\t 2. It's Unknow")
    print ("\t 3. ")


if answer == 4:  
    print (f"{user_name}: Wait!, Guy's i think we should check. Maybe its someone actually dying.\n")
    print (f"Alexie: (stares at maya) Are you insane we'll all get killed!\n")
    print (f"Sergie: (mutters) Great! last prayers, dear jesus.\n")
    print (f"Roman:I think {user_name} is right but we should'nt check. It's better we wait and hide first.\n")
    print (f"Alexie wirll's around facing roman pissed.\nAlexie: (hisses) You've got to be fucking kidding me!!!\n")
    answer = input (f"Will {user_name} go with Roman's suggestion?\n")
    if answer == "yes":
        print ("Alexie curses, Sergie keeps quite hes nervous but they all hide behind a big dumpster.\n")
    else:
        print (f"{user_name}: I'm going to check alone.\n")
        print ("Alexie: Are you in your right mind? do you want to fucking get killed?!\n")
        print ("Roman quitely call's the poilce before the situaltion esscalates.\n")

