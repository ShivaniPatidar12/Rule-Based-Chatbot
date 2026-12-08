##Rule base AI python chatbot
print("Hello,Welcome to chatbot")
print("You can ask me basic quetsion ,Type 'bye' to exit from bot")

#chatbot creation for dictionary
responses ={
    "hello":"Hi,welcome ,How can i help you",
    "how are you":"I am fine .Thankyou",
    "who are you":" I am smart AI chatbot",
    "motivate me":"Keep going. Every bug of your project makes you a better developer",
    "happy":"Great to hear that",
    "what is a function":"function is ablock of code which perform specific task", 
    "what is python": "Python is a high-level programming language.",
    "what is AI": "AI stands for Artificial Intelligence.",
    "what is your name": "I am your Python chatbot.",
    "good morning": "Good morning! Have a great day.",
    "thank you": "You are welcome!"  
}

##method function to get response of chatbot
def getResponseofbot(userQuestion):
    userQuestion =userQuestion.lower()
    
    if userQuestion == "":
        return "Please enter something."
    
    for eachkey in responses:
        if eachkey in userQuestion:
            return responses[eachkey]
        
    return "i am not able to tell that yet. i will learn it soon "
    
    
##take input
while True:
    userInput=input("Please ask your questions:")
    reply=getResponseofbot(userInput)
    print("Bot Response:",reply)

    if "bye" in userInput.lower():
        break