import time
import random
continued = True
valid = "no"
quotes = ["'You don’t have to control your thoughts. You just have to stop letting them control you.'", "'It’s okay to not be okay. Just don’t give up.'", "'There is hope, even when your brain tells you there isn’t.'"]

#functions for each activity
def breathingex():
  global response
  print("\n")
  for i in range(2):
    time.sleep(3)
    print("Take a deep breath in...")
    time.sleep(3)
    print("Hold...")
    time.sleep(3)
    print("Exhale...")
    time.sleep(3)
  
def definition():
    print("As a society, we often don't talk about mental health.\n")
    time.sleep(2)
    print("It is somewhat our emotional, psychological, and social well-being, which affects how we think, feel, and act\n")
    time.sleep(2)
    print("A nice way to think about it is like Glasses. You can't see clearly without them, and you can't see clearly without mental health. All experiences need your mental health.\n")

def sadfacts():
  print("Here are some sad facts which might make you feel uncomfortable, but it is important to know.\n")
  time.sleep(2)
  print("Every 90 minutes, someone in the UK commits suicide.\n")
  time.sleep(2)
  print("Between the ages 15-50, suicide is the leading cause of death.\n")
  time.sleep(2)
  print("So we need to be aware of our mental health.\n")

def peerpressure():
  global response
  print("Peer pressure is when people try to influence you to do something that you might not want to do.\n")
  time.sleep(2)
  print("This could be to look cool or become popular.\n")
  time.sleep(2)
  print("Are you okay with hearing a sad fact about peer pressure? Y/N")
  response = input().lower()
  if response == "y":
    print("Peer pressure has lead to many people to commit suicide.")
    time.sleep(2)
    print("It is a big issue in society, and it is important to be aware of it.")
  else:
    print("It's okay. This is a sensitive topic.")

def socialmedia():
  print("Social media is a big part of our lives, and it can be a good thing, but it can also be bad.\n")
  time.sleep(2)
  print("It can make us feel bad about ourselves, and it can make us feel like we are not good enough.\n")
  time.sleep(2)
  print("It is also really addictive which makes us spend too much time on it.\n")
  time.sleep(2)
  print("On average, people check their phones 150 times a day.\n")

def expectation():
  print("Expectations are what we think other people want from us.\n")
  time.sleep(2)
  print("These can put alot of pressure on us, and make us feel like we are not good enough.\n")
  time.sleep(2)
  print("Pressure from others can affect everyone, for students it can make them lose joy in learning which makes them perform worse.\n")
  time.sleep(2)
  print("Instead, we should value effort over results.")
  


#main code
print("Welcome to the Mental Health Chatbot! \n")
print("What is your name?")
name = input()
print("\nHello, " + name + "! Lets have a nice session where you can relax and also learn something about Mental Health!")
print("Let's start with a breathing exercise.")
breathingex()
print("Do you feel better? Y/N")
response = input().lower()
if response == "y":
   print("Great! Let's move on to the next activity.")
while response == "n":
   print("Do you want to try again? Y/N")
   response = input().lower()
   if response == "y":
     breathingex()
   else:
     break
  
while continued == True:
  print("\nWhat would you like to learn about?")
  print("1. Definition of Mental Health")
  print("2. Sad facts about Mental Health")
  print("3. Peer Pressure")
  print("4. Social Media")
  print("5. Expectations")

  choice = input("Enter the number of your choice: ")
  while valid == "no":
    if  choice == "1":
      definition()
      valid = "yes"
    elif choice == "2":
      sadfacts()
      valid = "yes"
    elif choice == "3":
      peerpressure()
      valid = "yes"
    elif choice == "4":
      socialmedia()
      valid = "yes"
    elif choice == "5":
      expectation()
      valid = "yes"
    else:
      print("Invalid choice. Please try again.")
      valid = "no"
      choice = input("Enter the number of your choice: ")
  print("Do you want to learn more? Y/N")
  response = input().lower()
  if response == "n":
     continued = False
     break
  else:
    valid = "no"

print("\nWell, here are some tips to improve your mental health before leaving: ")
print("1. Talk to someone you trust about what you're feeling.")
print("2. Prioritize sleep as it will regulate your mood.")
print("3. Try to exercise regularly. This will release endorphins which will make you feel good.")
print("Try to balance your life. Don't spend too much time on one thing.\n")
print("Thank you for using the Mental Health Chatbot! Have a nice day! Heres a nice quote to end on:")
time.sleep(2)
print(random.choice(quotes))
