name = input("what is your name?")

print("Hello " + name + "! Welcome to Coding.\n")


score = 0

answer1 = input("What is 5+5?")
if answer1 == "10":
    print("Correct1")
    score += 1

else:
    print("Wrong")


answer2 = input("What colour is the sky?")
if answer2 == "blue":
    print("Correct!")

else:
    print("Wrong")


answer3 = input("Is 7 an even number?(yes/no)")
if answer3.lower() == "no":
   print("Correct!")
   score += 1

else:
    print("Wrong!")



    print("\n" +name+ ",your final score is:",score)

if score >= 2:
    print("Congratulations! You passsed the game!")

else:
    print("You failed the quiz. Try again!")
    
    
