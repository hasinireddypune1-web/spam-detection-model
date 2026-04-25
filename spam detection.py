from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Training data
messages = [
    "Win money now",
    "Free iPhone offer",
    "Earn cash fast",
    "Hello friend how are you",
    "Let's go to college",
    "Are you coming today",
    "Claim your prize now",
    "Click link to win reward"
]

labels = [1,1,1,0,0,0,1,1]  # 1 = spam, 0 = not spam

# Convert text to numbers
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(messages)

# Train model
model = MultinomialNB()
model.fit(X, labels)

print("Spam Detection System")
print("Type 'exit' to stop\n")

# Loop for multiple inputs
while True:
    msg = input("Enter a message: ")

    if msg.lower() == "exit":
        print("Program ended")
        break

    msg_vector = vectorizer.transform([msg])
    result = model.predict(msg_vector)

    if result[0] == 1:
        print("Result: SPAM\n")
    else:
        print("Result: NOT SPAM\n")
ss
