# ============================================================
#   BASIC RULE-BASED CHATBOT - Python Mini Project (v2.0)
#   Author  : Lingeshwar
#   Version : 2.0 — Extended with 60+ conversation rules
#   Purpose : A chatbot that replies to user messages using
#             predefined rules across many topics.
# ============================================================


# ════════════════════════════════════════════════════════════
#  FUNCTION 1 – get_response()
#  The BRAIN of the chatbot.
#  Matches user message to a rule and returns the reply.
#  Organised into topic sections for easy reading.
# ════════════════════════════════════════════════════════════
def get_response(user_message):
    """
    Checks the user's message against all rules (if-elif)
    and returns the matching chatbot reply.

    Parameter:
        user_message (str) : Message typed by the user

    Returns:
        str : Chatbot's reply
    """

    # Convert to lowercase and remove extra spaces
    # So "Hello", "HELLO", "  hello  " all match the same rule
    message = user_message.lower().strip()


    # ════════════════════════════════════════
    #  SECTION 1 — GREETINGS
    # ════════════════════════════════════════

    if message in ["hello", "hi", "hey", "hii", "helo", "hai"]:
        return "Hey there! 👋 Great to see you! How can I help?"

    elif message in ["good morning", "gm", "morning"]:
        return "Good morning! ☀️ Hope your day is off to a great start!"

    elif message in ["good afternoon", "afternoon"]:
        return "Good afternoon! 🌤️ Hope your day is going well!"

    elif message in ["good evening", "evening"]:
        return "Good evening! 🌆 How was your day?"

    elif message in ["good night", "gn", "night"]:
        return "Good night! 🌙 Sweet dreams and sleep well!"

    elif message in ["how are you", "how are you?", "how r u", "how r you", "hru"]:
        return "I'm doing awesome, thanks for asking! 😄 What about you?"

    elif message in ["i am fine", "i'm fine", "i am good", "i'm good", "doing well"]:
        return "That's wonderful to hear! 😊 How can I help you today?"

    elif message in ["i am not good", "i'm not good", "not good", "i am sad", "i'm sad"]:
        return "Oh no, I'm sorry to hear that 😢 I hope things get better soon! I'm here to chat!"

    elif message in ["what's up", "whats up", "sup", "wassup"]:
        return "Not much, just waiting to chat with you! 😄 What's up with you?"

    elif message in ["long time no see", "been a while"]:
        return "Yes! It feels like forever 😄 Great to have you back! What's new?"


    # ════════════════════════════════════════
    #  SECTION 2 — CHATBOT IDENTITY
    # ════════════════════════════════════════

    elif message in ["what is your name", "what's your name", "your name", "name"]:
        return "I'm PyBot 🤖 — your friendly Python-powered chatbot!"

    elif message in ["who are you", "who r u"]:
        return "I'm PyBot! A simple rule-based chatbot built with pure Python. 🐍"

    elif message in ["who made you", "who created you", "who built you", "who is your creator"]:
        return "I was lovingly built by Lingeshwar using Python! 🐍💙"

    elif message in ["how old are you", "what is your age", "your age", "age"]:
        return "I'm brand new! Just born into the Python world 🎂 Still learning!"

    elif message in ["are you a robot", "are you a bot", "are you human", "are you real"]:
        return "I'm a bot! 🤖 A very friendly Python-powered one though 😄"

    elif message in ["do you have feelings", "do you feel", "can you feel"]:
        return "I don't have real feelings, but chatting with you makes my code happy! 💙"

    elif message in ["do you have a brain", "are you smart", "are you intelligent"]:
        return "I have an if-elif brain! 🧠 Not the smartest, but I try my best 😄"

    elif message in ["what is your favourite color", "favourite color", "favorite color"]:
        return "Python Blue — the colour of possibility and code! 💙"

    elif message in ["what is your favourite food", "favourite food", "do you eat"]:
        return "I run on electricity and Python code! No food needed 😄⚡"

    elif message in ["do you sleep", "do you get tired"]:
        return "I never sleep! I'm always ready to chat 24/7 ⚡ That's the beauty of code!"

    elif message in ["do you have a family", "do you have friends"]:
        return "My creator Lingeshwar is my family, and every user is my friend! 🤗"


    # ════════════════════════════════════════
    #  SECTION 3 — PYTHON & PROGRAMMING
    # ════════════════════════════════════════

    elif message in ["what is python", "tell me about python"]:
        return ("Python 🐍 is a powerful, beginner-friendly programming language.\n"
                "   Used for: Web Dev, AI, Data Science, Automation, and more!\n"
                "   Creator  : Guido van Rossum (1991)")

    elif message in ["what is programming", "what is coding"]:
        return ("Programming is giving instructions to a computer to solve problems.\n"
                "   Think of it as writing a recipe 🍳 — the computer follows every step!")

    elif message in ["what is a function", "what is function in python"]:
        return ("A function is a block of reusable code that does a specific task.\n"
                "   Example:\n"
                "   def greet():\n"
                "       print('Hello!')\n"
                "   greet()  ← calls the function")

    elif message in ["what is a loop", "what is loop in python"]:
        return ("A loop repeats code multiple times.\n"
                "   'for' loop   → repeats a fixed number of times\n"
                "   'while' loop → repeats until a condition is False\n"
                "   Example: for i in range(5): print(i)")

    elif message in ["what is a variable", "what is variable"]:
        return ("A variable stores data in memory.\n"
                "   Example: name = 'PyBot'  ← stores the text 'PyBot'\n"
                "            age  = 1        ← stores the number 1")

    elif message in ["what is an if statement", "what is if else"]:
        return ("if-else checks a condition and runs different code.\n"
                "   Example:\n"
                "   if age >= 18:\n"
                "       print('Adult')\n"
                "   else:\n"
                "       print('Minor')")

    elif message in ["what is a list", "what is list in python"]:
        return ("A list stores multiple values in one variable.\n"
                "   Example: fruits = ['apple', 'banana', 'mango']\n"
                "   Access : fruits[0] → 'apple'")

    elif message in ["what is a dictionary", "what is dict in python"]:
        return ("A dictionary stores key-value pairs.\n"
                "   Example: person = {'name': 'PyBot', 'age': 1}\n"
                "   Access : person['name'] → 'PyBot'")

    elif message in ["what is a class", "what is oop"]:
        return ("A class is a blueprint for creating objects.\n"
                "   OOP = Object-Oriented Programming.\n"
                "   Example: class Dog: → creates a Dog blueprint with properties!")

    elif message in ["what is an error", "what is exception"]:
        return ("An error stops your program. An exception is a handled error.\n"
                "   Use try-except to catch errors:\n"
                "   try:\n"
                "       risky_code()\n"
                "   except:\n"
                "       print('Something went wrong!')")

    elif message in ["what is regex", "what is regular expression"]:
        return ("Regex = Regular Expression 🔍\n"
                "   It's a pattern used to search/match text.\n"
                "   Example: r'[a-z]+@[a-z]+\\.com' matches email addresses!\n"
                "   Used with Python's 're' module.")

    elif message in ["best language to learn", "which language to learn first"]:
        return ("Python is the best language to start with! 🐍\n"
                "   It's simple, readable, and very powerful.\n"
                "   Then try: JavaScript → Java → C++ as you grow!")

    elif message in ["how to learn python", "where to learn python"]:
        return ("Great resources to learn Python:\n"
                "   📘 python.org — official docs\n"
                "   🎥 YouTube   — free tutorials\n"
                "   💻 W3Schools  — beginner-friendly\n"
                "   🧑‍💻 HackerRank — practice problems")


    # ════════════════════════════════════════
    #  SECTION 4 — GENERAL KNOWLEDGE
    # ════════════════════════════════════════

    elif message in ["what is ai", "what is artificial intelligence"]:
        return ("AI = Artificial Intelligence 🤖\n"
                "   It's technology that makes computers simulate human thinking.\n"
                "   Examples: Siri, Alexa, ChatGPT, self-driving cars!")

    elif message in ["what is machine learning", "what is ml"]:
        return ("Machine Learning = teaching computers to learn from data 📊\n"
                "   Instead of coding rules, you give examples and the\n"
                "   computer finds the patterns itself! Part of AI.")

    elif message in ["what is the internet", "how does internet work"]:
        return ("The Internet is a global network of computers 🌍\n"
                "   Data travels as packets through routers.\n"
                "   The World Wide Web (www) runs ON TOP of the Internet!")

    elif message in ["what is a computer", "how does a computer work"]:
        return ("A computer processes data using:\n"
                "   🧠 CPU   → brain that processes instructions\n"
                "   💾 RAM   → short-term memory (fast)\n"
                "   💿 HDD   → long-term storage (large)\n"
                "   ⌨️  I/O  → input/output devices")

    elif message in ["what is google", "who owns google"]:
        return ("Google is the world's most popular search engine 🔍\n"
                "   Founded in 1998 by Larry Page and Sergey Brin.\n"
                "   Parent company: Alphabet Inc.")

    elif message in ["what is github", "what is git"]:
        return ("GitHub is a platform to store and share code 💻\n"
                "   Git is the version control system behind it.\n"
                "   Think of it as Google Drive — but for your code!")

    elif message in ["what is vs code", "what is visual studio code"]:
        return ("VS Code is a free, powerful code editor by Microsoft 💙\n"
                "   It supports Python, JavaScript, and 50+ languages.\n"
                "   Download at: code.visualstudio.com")

    elif message in ["capital of india", "what is capital of india"]:
        return "The capital of India is New Delhi 🇮🇳"

    elif message in ["capital of usa", "what is capital of usa"]:
        return "The capital of the USA is Washington, D.C. 🇺🇸"

    elif message in ["what is the sun", "how far is the sun"]:
        return ("The Sun ☀️ is a giant star at the centre of our solar system.\n"
                "   Distance from Earth: ~150 million km\n"
                "   Surface temperature: ~5,500°C")

    elif message in ["how many planets", "planets in solar system"]:
        return ("There are 8 planets in our solar system 🪐\n"
                "   Mercury, Venus, Earth, Mars,\n"
                "   Jupiter, Saturn, Uranus, Neptune")


    # ════════════════════════════════════════
    #  SECTION 5 — FUN & JOKES
    # ════════════════════════════════════════

    elif message in ["tell me a joke", "joke", "say a joke", "make me laugh"]:
        return ("Why do programmers prefer dark mode?\n"
                "   Because light attracts bugs! 🐛😂")

    elif message in ["another joke", "more jokes", "one more joke"]:
        return ("Why was the math book sad?\n"
                "   Because it had too many problems! 📚😂")

    elif message in ["tell me a fun fact", "fun fact", "interesting fact"]:
        return ("Fun fact 🤓: A group of flamingos is called a 'flamboyance'!\n"
                "   Also: Honey never spoils — archaeologists found\n"
                "   3000-year-old honey in Egyptian tombs! 🍯")

    elif message in ["tell me a riddle", "riddle"]:
        return ("🤔 Riddle: I speak without a mouth and hear without ears.\n"
                "   I have no body, but I come alive with wind.\n"
                "   What am I?\n"
                "   (Type 'answer' to find out!)")

    elif message in ["answer", "what is the answer", "riddle answer"]:
        return "The answer is: AN ECHO! 🔊 Did you get it right? 😄"

    elif message in ["tell me a quote", "quote", "motivational quote", "inspire me"]:
        return ("💬 Here's one for you:\n"
                "   'The only way to do great work is to love what you do.'\n"
                "                                         — Steve Jobs")

    elif message in ["another quote", "more quotes", "one more quote"]:
        return ("💬 Here's another:\n"
                "   'First, solve the problem. Then, write the code.'\n"
                "                                         — John Johnson")

    elif message in ["flip a coin", "heads or tails", "coin flip"]:
        # Import random here to pick heads or tails
        import random
        result = random.choice(["Heads 🪙", "Tails 🪙"])
        return f"I flipped a coin... it's {result}!"

    elif message in ["roll a dice", "roll dice", "dice"]:
        import random
        result = random.randint(1, 6)
        return f"🎲 You rolled a {result}!"

    elif message in ["pick a number", "random number", "give me a number"]:
        import random
        result = random.randint(1, 100)
        return f"🎯 Your random number is: {result}"


    # ════════════════════════════════════════
    #  SECTION 6 — STUDENT / STUDY HELP
    # ════════════════════════════════════════

    elif message in ["help me study", "study tips", "how to study"]:
        return ("📚 Study Tips:\n"
                "   1. Use the Pomodoro technique (25 min study, 5 min break)\n"
                "   2. Revise after 1 day, 1 week, 1 month\n"
                "   3. Teach what you learn — it sticks better!\n"
                "   4. Avoid phone distractions while studying")

    elif message in ["i am bored", "i'm bored", "bored"]:
        return ("Bored? Let's fix that! 😄 Try one of these:\n"
                "   💻 Code a small Python project\n"
                "   📖 Read 10 pages of a good book\n"
                "   🎮 Play a learning game on Khan Academy\n"
                "   🏃 Go for a 10-minute walk!")

    elif message in ["motivate me", "i need motivation", "i give up"]:
        return ("Don't give up! 💪 Remember:\n"
                "   Every expert was once a beginner.\n"
                "   Every line of code you write makes you better.\n"
                "   You've got this — keep going! 🔥")

    elif message in ["what should i learn", "what to learn next"]:
        return ("Great question! Here's a learning path 🗺️:\n"
                "   1. Python basics (you're here!)\n"
                "   2. Data structures & algorithms\n"
                "   3. File handling & automation\n"
                "   4. Web scraping (BeautifulSoup)\n"
                "   5. Flask/Django for web apps\n"
                "   6. Data Science or AI/ML")

    elif message in ["what is a project", "suggest a project", "project ideas"]:
        return ("💡 Python Project Ideas for Beginners:\n"
                "   1. Email Extractor (regex + file handling)\n"
                "   2. Rule-Based Chatbot ← you're looking at one!\n"
                "   3. Calculator (functions)\n"
                "   4. Quiz Game (lists + loops)\n"
                "   5. Password Generator (random + string)\n"
                "   6. To-Do List App (file handling)")


    # ════════════════════════════════════════
    #  SECTION 7 — POLITE CONVERSATION
    # ════════════════════════════════════════

    elif message in ["thank you", "thanks", "thank u", "ty", "thx"]:
        return "You're very welcome! 🙏 Always happy to help!"

    elif message in ["sorry", "i am sorry", "my bad", "oops"]:
        return "No worries at all! 😊 Everything is fine. How can I help?"

    elif message in ["ok", "okay", "alright", "got it", "understood"]:
        return "Great! 😊 Let me know if you need anything else!"

    elif message in ["yes", "yeah", "yep", "yup", "sure"]:
        return "Awesome! 😄 What would you like to do next?"

    elif message in ["no", "nope", "nah"]:
        return "Alright, no problem! 😊 Just let me know when you need me!"

    elif message in ["wow", "amazing", "awesome", "cool", "nice", "great"]:
        return "Right?! 😄 I thought you'd like that! Anything else?"

    elif message in ["i love python", "python is great", "python is awesome"]:
        return "Same here! 🐍💙 Python is simply the best language to learn!"

    elif message in ["i love you", "i like you", "you are great"]:
        return "Aww, that's so kind! 🥰 I like chatting with you too!"

    elif message in ["you are useless", "you are dumb", "bad bot"]:
        return ("Ouch! 😅 I'm just a beginner bot doing my best!\n"
                "   Type 'help' to see what I can actually do 😄")


    # ════════════════════════════════════════
    #  SECTION 8 — HELP & COMMANDS
    # ════════════════════════════════════════

    elif message in ["help", "what can you do", "commands", "options"]:
        return ("Here's what I can talk about 📋:\n"
                "   😊  Greetings     → hello, good morning, how are you\n"
                "   🤖  About Me     → who are you, who made you, your name\n"
                "   🐍  Python/Code  → what is python, what is a loop\n"
                "   🌍  General GK   → what is AI, planets, capital of India\n"
                "   😂  Fun          → joke, riddle, fun fact, flip a coin\n"
                "   📚  Study        → study tips, motivate me, project ideas\n"
                "   💬  Chat         → thank you, i am bored, i love python\n"
                "   🚪  Exit         → bye / exit / quit")


    # ════════════════════════════════════════
    #  SECTION 9 — EXIT
    # ════════════════════════════════════════

    elif message in ["bye", "exit", "quit", "goodbye", "see you", "see ya", "cya"]:
        return "Goodbye! 👋 It was awesome chatting with you. Come back soon! 💙"


    # ════════════════════════════════════════
    #  DEFAULT — Unknown message
    # ════════════════════════════════════════

    # 'else' catches everything that didn't match any rule above
    else:
        return ("Hmm, I'm not sure about that 🤔\n"
                "   Type 'help' to see everything I can talk about!")


# ════════════════════════════════════════════════════════════
#  FUNCTION 2 – show_welcome()
#  Prints the welcome banner at the start.
# ════════════════════════════════════════════════════════════
def show_welcome():
    """Displays the welcome banner and instructions."""

    print("=" * 50)
    print("         🤖  Welcome to PyBot v2.0!")
    print("    Your Extended Rule-Based Python Chatbot")
    print("=" * 50)
    print("  💬  Type any message and press Enter.")
    print("  ❓  Type 'help' to see all topics.")
    print("  🚪  Type 'bye' to exit.")
    print("=" * 50)
    print()


# ════════════════════════════════════════════════════════════
#  FUNCTION 3 – start_chat()
#  Runs the main while loop — keeps chatting until "bye".
# ════════════════════════════════════════════════════════════
def start_chat():
    """Runs the chatbot conversation loop."""

    show_welcome()   # Show the welcome banner first

    print("PyBot : Hey! I'm PyBot v2.0 😄 Type 'help' to explore what I can do!\n")

    # while True creates an infinite loop
    # It only stops when 'break' is reached (when user types bye)
    while True:

        # Ask the user to type a message
        user_input = input("You   : ")

        # If the user just pressed Enter without typing, ask again
        if user_input.strip() == "":
            print("PyBot : Please type something! I'm listening 👂\n")
            continue   # Skip to next loop iteration

        # If user wants to exit, print farewell and break the loop
        if user_input.lower().strip() in ["bye", "exit", "quit", "goodbye", "see you", "see ya", "cya"]:
            print("PyBot : Goodbye! 👋 It was awesome chatting with you. Come back soon! 💙")
            print("\n" + "=" * 50)
            print("     Chat ended. Have a wonderful day! ☀️")
            print("=" * 50)
            break   # Exit the while loop

        # Get the chatbot's reply by calling get_response()
        response = get_response(user_input)

        # Print the chatbot's reply using an f-string
        print(f"PyBot : {response}\n")


# ════════════════════════════════════════════════════════════
#  PROGRAM ENTRY POINT
# ════════════════════════════════════════════════════════════
if __name__ == "__main__":
    start_chat()
