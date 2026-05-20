# 🤖 Basic Rule-Based Chatbot
### Python Mini Project | Beginner Level

---

## 📌 GitHub Description (under 350 characters)

> A beginner-friendly rule-based chatbot built with Python. Uses if-elif logic,
> while loops, and functions to respond to predefined user messages.
> No external libraries needed — just pure Python. Great for learning
> input/output, string handling, and basic conversation flow.

---

## 📁 Folder Structure

```
project_folder/
│── chatbot.py    ← Only file needed! Run this to start the chatbot.
│── README.md     ← This documentation file
```

---

## ▶️ How to Run (Step-by-Step Guide)

### Prerequisites
- Python 3.x installed on your computer
- No extra libraries needed — uses only built-in Python

### Steps

**Step 1 — Place chatbot.py anywhere on your computer**

**Step 2 — Open terminal / command prompt**
```
Windows   : Press Win + R → type cmd → Enter
           OR open VS Code → View → Terminal
Mac/Linux : Open Terminal
```

**Step 3 — Navigate to the folder containing chatbot.py**
```bash
cd path\to\your\project_folder
```
Example (Windows):
```bash
cd C:\Users\YourName\Desktop\chatbot_project
```

**Step 4 — Run the script**
```bash
python chatbot.py
```
or on some systems:
```bash
python3 chatbot.py
```

**Step 5 — Start chatting!**
Type your message and press Enter. Type `bye` to exit.

---

## 💬 All Supported Commands

| You Type                    | Chatbot Replies                               |
|-----------------------------|-----------------------------------------------|
| `hello` / `hi` / `hey`      | Hi there! How can I help you today?           |
| `how are you`               | I'm doing great, thank you for asking!        |
| `what is your name`         | I am PyBot — your simple Python chatbot!      |
| `what can you do` / `help`  | Lists all available commands                  |
| `who made you`              | I was created by Lingeshwar using Python!     |
| `tell me a joke` / `joke`   | Why do programmers prefer dark mode?...       |
| `what is python`            | Python is a popular beginner-friendly...      |
| `how old are you`           | I was just born — I'm brand new!              |
| `favourite color`           | I love Python Blue!                           |
| `time to think`             | 🤔 ... Processing ... Done!                   |
| `thank you` / `thanks`      | You're welcome! Happy to help!                |
| `good morning`              | Good morning! Hope you have a wonderful day!  |
| `good evening`              | Good evening! How was your day?               |
| `good night`                | Good night! Sweet dreams!                     |
| `bye` / `exit` / `quit`     | Goodbye! See you soon!                        |
| *anything else*             | Sorry, I don't understand that.               |

---

## ✅ Expected Output

```
=============================================
       🤖  Welcome to PyBot!
   Your Simple Rule-Based Python Chatbot
=============================================
  💬  Type a message and press Enter.
  🚪  Type 'bye' to exit the chatbot.
  ❓  Type 'help' to see all commands.
=============================================

Chatbot : Hello! I am PyBot. Type 'bye' to exit.

You      : hello
Chatbot  : Hi there! How can I help you today? 😊

You      : how are you
Chatbot  : I'm doing great, thank you for asking! 😄

You      : what is your name
Chatbot  : I am PyBot — your simple Python chatbot! 🤖

You      : tell me a joke
Chatbot  : Why do programmers prefer dark mode?
   Because light attracts bugs! 🐛😂

You      : bye
Chatbot  : Goodbye! It was nice chatting with you. See you soon! 👋

=============================================
   Chat session ended. Have a great day!
=============================================
```

---

## 🧠 Key Concepts Used

| Concept           | Where Used in Code                                    |
|-------------------|-------------------------------------------------------|
| Functions         | `get_response()`, `show_welcome()`, `start_chat()`    |
| while loop        | Keeps chatting until user types 'bye'                 |
| if-elif-else      | Matches user message to correct reply                 |
| input()           | Reads what the user types                             |
| print()           | Displays messages on the screen                       |
| .lower()          | Converts message to lowercase for easy matching       |
| .strip()          | Removes extra spaces from user input                  |
| break             | Exits the while loop when user says bye               |
| continue          | Skips back to top of loop if input is empty           |
| f-strings         | `f"Chatbot: {response}"` — inserts variable into text |

---

## 🔍 Code Flow Diagram

```
START
  │
  ▼
show_welcome()  →  Print banner & instructions
  │
  ▼
start_chat()
  │
  ▼
 ┌──────────────────────────────────┐
 │         while True loop          │
 │                                  │
 │  user_input = input("You: ")     │
 │         │                        │
 │    Empty input?  → "Please type" │
 │         │                        │
 │    "bye"?  ──────────────────────┼──→ Print Goodbye → BREAK → END
 │         │                        │
 │    get_response(user_input)       │
 │         │                        │
 │    Print response                │
 │         │                        │
 │    ← loop back ──────────────────┘
```

---

## ❓ Viva Questions and Answers

**Q1. What is a Rule-Based Chatbot?**
A: A rule-based chatbot replies using predefined rules (if-elif conditions).
It does NOT learn — it only knows what we program into it.

**Q2. Which loop is used to keep the chatbot running?**
A: A `while True` loop — it runs infinitely until a `break` statement is reached.

**Q3. Why do we use `.lower()` on the user input?**
A: To make matching case-insensitive. "Hello", "HELLO", and "hello" all
become "hello", so they match the same condition.

**Q4. What does `break` do in the chatbot?**
A: `break` exits the `while True` loop immediately. We use it when the
user types "bye" to end the chat session.

**Q5. What does `continue` do in the chatbot?**
A: `continue` skips the rest of the loop body and goes back to the top.
Used when the user presses Enter without typing anything.

**Q6. What is the purpose of the `get_response()` function?**
A: It takes the user's message, checks it against all rules using if-elif,
and returns the correct reply string.

**Q7. What happens when no rule matches the user's input?**
A: The `else` block at the end of `get_response()` runs and returns the
default message: "Sorry, I don't understand that."

**Q8. Why do we use `.strip()` on the user input?**
A: `.strip()` removes any leading or trailing spaces from the input.
So "  hello  " becomes "hello" before matching.

**Q9. What is `if __name__ == "__main__"` used for?**
A: It ensures `start_chat()` runs only when the file is executed directly,
not when it's imported as a module by another Python file.

**Q10. How would you add a new rule to the chatbot?**
A: Add a new `elif` block inside `get_response()`:
```python
elif message == "your new question":
    return "Your new answer"
```

---

## 🚀 Possible Improvements (for Advanced Students)

- Use a **dictionary** instead of if-elif to store rules → cleaner code
- Add **NLP** using the `nltk` library → partial matching like "hi there"
- Connect to a **database** to store conversation history
- Add a **GUI** using `tkinter` for a window-based chatbot
- Make it a **voice chatbot** using `pyttsx3` and `speech_recognition`
- Read rules from a **JSON file** → easy to update without changing code

---

*Built with ❤️ using Python 3 | Beginner Mini Project | By Lingeshwar*
