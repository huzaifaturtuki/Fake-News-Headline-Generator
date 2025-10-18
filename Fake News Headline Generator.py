import random

subjects = [
    "Donald Trump",
    "Taylor Swift",
    "Elon Musk",
    "Cristiano Ronaldo",
    "Billie Eilish",
    "The Rock",
    "Tom Holland",
    "Selena Gomez",
    "Zayn Malik",
    "Shah Rukh Khan"
]

actions = [
    "accidentally turns into",
    "challenges",
    "starts a new business selling",
    "adopts 100",
    "spends whole day chasing",
    "tries to cook",
    "gets stuck inside",
    "forgets how to use",
    "paints their house with",
    "declares they are secretly"
]

objects = [
    "a giant chicken costume",
    "a robot vacuum army",
    "talking donuts",
    "superhero socks",
    "a spaceship made of cheese",
    "a dancing toaster",
    "invisible cats",
    "bubble wrap",
    "flying pizza slices",
    "a rainbow scooter"
]

def make_headline():
    subject = random.choice(subjects)
    action = random.choice(actions)
    obj = random.choice(objects)
    return f"BREAKING NEWS: {subject} {action} {obj}!"

print("Funny Fake News Generator")
print("Press Enter to get a new headline, or type 'exit' to quit.\n")

while True:
    user_input = input(">>> ").strip().lower()
    if user_input == "exit":
        print("Goodbye, headline hero!")
        break
    print(make_headline())
