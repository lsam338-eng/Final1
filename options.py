#Lai Sam#
#Final Exam Question 1#

name=input("Enter your name.")

print ("Option 1")
print ("Option 2")
print ("Option 3")


menu=int(input("Enter a number to choose an option."))

#Option 1
if (menu==1):
    print("What kind of sandals do frogs wear? Open-toad?", menu)

#Option 2
elif (menu==2):
    for i in range (20):
        print ("macaroni and cheese")

#Option 3
elif (menu==3):
    b=1
    while (b!=0):
        b=float(input("Enter a number."))
        if (b!=0):
                print ("You did not enter the correct number; try again.")
    print ("Great, you entered the correct number!")


