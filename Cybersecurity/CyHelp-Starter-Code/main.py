#CyHelp Starter Code
cybersecurityBirthYear = 1970

#Greets user
print("Hello! I'm CyHelp.")
print("What is your name? \n")
userName = input()
print ("Nice to meet you " + userName)

#Recounts start of Cybersecurity
print("Cybersecurity refers to the practices that people use to protect computer systems and networks from cyber attacks.")
print("These people can be governments/nations, individuals, companies, community organisations, and hackers.\n")

todaysYear = input("What year is it?\n")
timePassed = int(todaysYear) - cybersecurityBirthYear
print("Wow! That means it has been " + str(timePassed) + " years since Cybersecurity began!")

print("Press enter to continue\n")
print("The field of Cybersecurity started in the 1970s when more and more information started being stored on computer systems and networks!")


#Describes Cybersecurity
print("Cybersecurity is a broad field that includes many different topics like practice of defending computers, servers, mobile devices, electronic systems, networks, and data from malicious attacks.")


#Introduces CIA Triad
print("The CIA Triad is the model used to discuss cybersecurity. CIA stands for confidentiality, integrity, and availability.")
print ("Would you like to learn about the CIA Triad?")
giveInfo = input ("Type 'yes' or 'no'\n")

print("Press enter to continue\n")
#Explains pillars of CIA Triad
while giveInfo.lower() == "yes":
  print("What would you like to learn more about? Enter the lowercase letter of the following options: \n(a) confidentiality, (b) integrity, (c) availability, or (d) none")
  topic = input()
  if topic.lower() =="a":
    print ("Confidentiality makes sure data is private.")
    print ()
  elif topic.lower() =="b":
    print ("Integrity makes sure data has not been tampered with and can be trusted.")
    print ()
  elif topic.lower() =="c":
    print ("Availability makes sure authorized people can access the data.")
    print ()
  elif topic.lower() =="d": 
    print("Okay") 
    print ()
    break

  else:
    print("Sorry, I didn't catch that. Choose one of the options listed.")
    print ()






#Chatbot ends conversation
print("Thanks for chatting with me, and I hope you learned something new!")