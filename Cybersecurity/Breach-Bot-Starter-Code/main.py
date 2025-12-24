#Breach Bot Starter Code
breachYear = 2019

#Greets user
print("Hello! I'm Breachbot.")
userName = input("What is your name?\n")
print()
print("Nice to meet you " + userName)


#Recounts year of breach 
todaysYear = input("What year is it?\n")
timePassed = int(todaysYear) - breachYear
print("Wow! That means it has been " + str(timePassed) + " years since 2019!")
print()


#Introduces breach
print ("Facebook Breach in 2019")

print("Would you like to learn about the Facebook Breach of 2019?")
giveInfo = input("Type 'yes' or 'no'\n")
print()

#Explains breach
while giveInfo.lower() == "yes":
  print("What would you like to learn more about? Enter the letter of the following options: \n(A) breach details, (B) organisation's action, (C) I would like to hear your reflection")
  topic = input()
  print()

  if topic.upper() == "A":
    print("Confidentiality makes sure data is private.")
    print ("An American social media platform where users worldwide can communicate by sharing and interacting with posts, chatting, and messaging.\n")
    print ("Facebook and its users were involved in the data breach.\n")
    print ("The data breach exposed millions of Facebook users' phone numbers, names, Facebook IDs, and other personal information.\n")
    print ("The breach occurred due to Facebook's improper handling of user data, leading to it being exposed on an unsecured server without any password protection.\n")
    print ("The Facebook data breach in 2019 exposed millions of users' phone numbers and personal information due to an unsecured server.\n")
    print()

  elif topic.upper() == "B":
    print("Facebook took down the database from the server after it was discovered. They also made efforts to secure user data and implement more robust security measures.\n")
    print("Facebook recommended users to be cautious of potential phishing scams and to enable two-factor authentication for added security.\n")
    print ("Facebook secured the exposed database and recommended users enable two-factor authentication and be cautious of phishing scams.\n")
    print()

  elif topic.upper() == "C":
    print()
    break 

  else:
    print("Sorry, I didn't catch that. Choose one of the options listed.")


  input("Press enter to continue\n")



#Introduces my take
if topic.upper() == "C":
  print("\nI'm excited to share my perspective with you. Are you ready to hear my take?")
  giveInfo = input("Type 'yes' or 'no'\n")
  #Share my take 
  while giveInfo.lower() == "yes":
    print("What would you like to learn more about? Enter the lowercase letter of the following options: \n(a) relation to CIA Triad, (b) my reaction, (c) my advice, (d) none")
    topic = input()

    if topic.lower() =="a":
      print ("The Facebook data breach compromised the confidentiality of user data by exposing it to unauthorized individuals.\n")
      print ("The breach connects to the confidentiality pillar of the CIA Triad, as it involved unauthorized access to users' personal information.\n")
      print ()

    elif topic.lower() =="b":
      print ("I agree with the organization's response because they took immediate action to secure the exposed data and advised users to enhance their account security. However, the breach highlighted the need for better data protection practices.\n")
      print ()

    elif topic.lower() =="c":
      print ("I would convince victims to take action by explaining the potential risks of their personal information being exposed and the importance of securing their accounts to prevent misuse.")
      print ("My advice would be to enable two-factor authentication, be cautious of phishing attempts, and regularly update their passwords to enhance their account security.")
      print ()

    elif topic.lower() =="d": 
      print("Okay") 
      print ()
      break

    else:
      print("Sorry, I didn't catch that. Choose one of the options listed.")
      print ()


  input("Press enter to continue\n")



#Chatbot ends conversation
print("Thanks for chatting with me, and I hope you learned something new!")

