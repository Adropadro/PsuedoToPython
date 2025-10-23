#Importing random 
import random

#1
#Convert user input into all caps and print the result
userInput = input("Enter something: ")

while not userInput.isdigit():
    print("Retry again, invalid input")
    userInput = input("Enter again without digits: ")

print(userInput.upper())

#2
#Have user input two numbers, add them together and print the result

userNum1 = input("Enter a number: ")
while not userNum1.isdigit():
    print("Retry again, invalid input")
    userNum1 = input("Enter a number: ")


userNum2 = input("Enter a number: ")
while not userNum2.isdigit():
  print("Retry again, invalid input")
  userNum2 = input("Enter a number: ")

sum = int(userNum1) + int(userNum2)
print("The sum of the two values is: ", userNum1 + userNum2)


#3
#Get an unknown amount of numbers from the suer and add them together and print the results
#Make sure user doesn't type a string
total = 0

while True:
    userInput = input("Enter a number (or type 'done' to finish): ")

    if userInput.lower() == "done":   
        break

    if userInput.isdigit():          
        total += int(userInput)
    else:
        print("Retry again, invalid input. Enter numbers please.")

print("The total is: ", total)

#4
#Have the suer define a maximum whole number, print out a random number tween 0 and that maximum, allow user to go again or quit.

print(random.random())
while True:
  #Asking for user input
  userMaxNum = input("Enter the maximum number for the range: ")
  #Checking the user input
  while not userMaxNum.isdigit():
    print("Retry again, invalid input")
    userMaxNum = input("Enter a number: ")
    #Convert then....
  #Generating the random number
  userMaxNum = int(userMaxNum)
  randomNum = (random.randint(1,userMaxNum))
  print("Random nu,ber between 0 and", userMaxNum, "is: ", randomNum)

  startOver = input("Would you like to play again? (yes or no): ").lower()
  if startOver != 'yes':
    print("Thanks for playing")
    break
#5
#Get a random number, if the number is even print RIGHT, and if the number is odd print LEFT
#Do it 10 times, then print out how many lefts vs rights.

totalRight = 0
totalLeft = 0

for i in range(10):
  num = random.randint(1,100)
#Remainder 0 == Even
  if(num %2 == 0):
    totalRight = totalRight + 1
    print("RIGHT")

  else:
      totalLeft = totalLeft + 1
      print("LEFT")

print("Total left: ", totalLeft)
print("Total right: ", totalRight)
