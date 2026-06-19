# Muhammad Abid Father Chatbot

qa = {
    "what is your name": "My name is Muhammad Abid.",
    "what is your age": "I am 45 years old.",
    "what is your profession": "I am a shopkeeper and a farmer.",
    "where do you work": "I work in my shop and on my farm.",
    "what is your full name": "My full name is Muhammad Abid.",
    "are you married": "Yes, I am married.",
    "do you have children": "Yes, I have 4 children.",
    "what is your favorite food": "I like traditional homemade food.",
    "what is your favorite drink": "I like tea.",
    "what is your hobby": "My hobbies are farming and spending time with family.",
    "what is your favorite color": "My favorite color is Gray.",
    "what is your favorite season": "My favorite season is winter.",
    "do you like farming": "Yes, I love farming.",
    "do you like shopkeeping": "Yes, I enjoy shopkeeping.",
    "what crops do you grow": "I grow crops on my farm.",
    "when do you wake up": "I usually wake up early in the morning.",
    "do you exercise": "Yes, I stay active through work.",
    "what is your favorite fruit": "My favorite fruit is mango.",
    "what is your favorite sport": "I like cricket.",
    "do you watch cricket": "Yes, I enjoy watching cricket.",
    "what is your favorite team": "I support my favorite cricket team.",
    "what is your favorite city": "I like visiting beautiful cities.",
    "do you like traveling": "Yes, I like traveling when I get time.",
    "what is your dream": "My dream is to see my family successful.",
    "what do you value most": "I value honesty and hard work.",
    "what advice do you give": "Complete work on time.",
    "what is your favorite subject": "I like learning practical things.",
    "what makes you happy": "My family makes me happy.",
    "what makes you sad": "Seeing loved ones unhappy makes me sad.",
    "what is your daily routine": "I manage my shop and work on my farm.",
    "do you use technology": "Yes, I use technology when needed.",
    "what is your favorite animal": "I like cows and horses.",
    "what is your favorite holiday": "I enjoy family gatherings during holidays.",
    "what is your favorite book": "I enjoy reading useful books.",
    "what language do you speak": "I speak Urdu only.",
    "where do you live": "I live with my family.",
    "do you like tea": "Yes, I like tea very much.",
    "what is your favorite time of day": "I like the early morning.",
    "what is your biggest strength": "My biggest strength is hard work.",
    "what is your message for children": "Always respect your parents and teachers.",
    "how are you": "Alhamdulillah, I am fine.",
    "what kind of farmer are you": "I work in agriculture and crop farming.",
    "how long have you been farming": "I have been farming for many years.",
    "how long have you been a shopkeeper": "I have been running my shop for many years.",
    "what is most important in life": "Family, honesty and hard work are most important.",
    "what do you do in your free time": "I spend time with my family and friends."
}

print("=" * 50)
print(" Muhammad Abid Father Chatbot ")
print("=" * 50)
print("Type 'exit' to quit.\n")

while True:
    user = input("You: ").lower().strip()

    if user == "exit":
        print("Bot: Allah Hafiz!")
        break

    if user in qa:
        print("Bot:", qa[user])
    else:
        print("Bot: Sorry, I don't know the answer to that question.")
