from openai import responses

print("Namaste")
print("You can ask me any question, type here:-")

responses = {
    "hello" : "Hi there",
    "how are you?" : "Good Doing good",
    "who are you?" : "I am smart chatbot",
    "motivate me" : "Keep going , your self",
    "happy" : "Happy doing happy",
}
#method
def getResponseOfBot(userQuestion):
    userQuestion = userQuestion.lower()

    for eachKey in responses:
        if eachKey in userQuestion:
            return responses[eachKey]
    return "Sorry, I dont understand"

#take user input
while True:
    userInput = input("Ask your question: ")
    reply = getResponseOfBot(userInput)
    print(reply)

    if "bye" in userInput.lower():
        break