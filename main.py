
import tkinter as tk
from tkinter import scrolledtext
import random

# ================= WINDOW =================

root = tk.Tk()
root.title("CodeAlpha  - Smart Chatbot")
root.geometry("750x700")
root.minsize(550, 550)
root.configure(bg="#F1F5F9")

# Main window layout
root.grid_columnconfigure(0, weight=1)
root.grid_rowconfigure(1, weight=1)

# ================= RESPONSES =================

def chatbot_response(message):
    message = message.lower().strip()

    if message in ["hello", "hi", "hey"]:
        return random.choice([
            "Hello! Nice to meet you! 😊",
            "Hey! How are you today?",
            "Hi there! Welcome to CodeAlpha!"
        ])

    elif "how are you" in message:
        return "I'm doing great! Thanks for asking. 😊"

    elif "your name" in message or "who are you" in message:
        return "I'm CodeApha, your friendly chatbot!"

    elif "joke" in message:
        return "Why was the computer cold? It left its Windows open! 😂"

    elif "thank" in message:
        return "You're always welcome! ❤️"

    elif "good morning" in message:
        return "Good morning! Have a wonderful day! ☀️"

    elif "good night" in message:
        return "Good night! Sweet dreams! 🌙"

    elif "music" in message:
        return "I love music! What's your favourite song? 🎵"

    elif "help" in message:
        return "Of course! Tell me what you need help with."

    elif "bored" in message:
        return "Let's talk! Or would you like to hear a joke? 😄"

    elif "happy" in message:
        return "That's wonderful! Keep smiling! 😊"

    elif message in ["bye", "goodbye", "see you"]:
        return "Goodbye! Take care! 👋"

    elif "how was your day" in message:
        return "My day is going great! How was yours?"

    elif "let's talk" in message:
        return "Sure! I'm listening. What would you like to discuss?"

    else:
        return random.choice([
            "That's interesting! Tell me more.",
            "I see! What else would you like to discuss?",
            "Interesting! I'm listening. 😊",
            "Can you explain that a little more?",
            "I'm still learning. Let's keep chatting!"
        ])


# ================= CHAT FUNCTIONS =================

def add_message(message, sender="bot"):
    chat_area.config(state=tk.NORMAL)

    if sender == "user":
        chat_area.insert(tk.END, "YOU  👤\n", "user_name")
        chat_area.insert(tk.END, message + "\n\n", "user_message")
    else:
        chat_area.insert(tk.END, "🤖 CodeAlpha\n", "bot_name")
        chat_area.insert(tk.END, message + "\n\n", "bot_message")

    chat_area.config(state=tk.DISABLED)
    chat_area.see(tk.END)


def send_message(event=None, custom_message=None):
    if custom_message is not None:
        message = custom_message.strip()
    else:
        message = message_entry.get().strip()

    if not message:
        message_entry.focus_set()
        return "break"

    add_message(message, "user")

    reply = chatbot_response(message)
    add_message(reply, "bot")

    message_entry.delete(0, tk.END)
    message_entry.focus_set()

    return "break"


def clear_chat():
    chat_area.config(state=tk.NORMAL)
    chat_area.delete("1.0", tk.END)
    chat_area.config(state=tk.DISABLED)

    add_message("Hello again! 👋 How can I help you?")
    message_entry.focus_set()


def exit_app():
    root.destroy()


# ================= HEADER =================

header = tk.Frame(root, bg="#172554", height=85)
header.grid(row=0, column=0, sticky="ew")
header.grid_propagate(False)

tk.Label(
    header,
    text="🤖  CodeAlpha",
    font=("Arial", 23, "bold"),
    bg="#172554",
    fg="white"
).pack(pady=(12, 0))

tk.Label(
    header,
    text="Your Friendly Chat Assistant  •  Online",
    font=("Arial", 10),
    bg="#172554",
    fg="#BFDBFE"
).pack()


# ================= CHAT AREA =================

chat_frame = tk.Frame(root, bg="#F1F5F9")
chat_frame.grid(
    row=1,
    column=0,
    sticky="nsew",
    padx=18,
    pady=12
)

chat_frame.grid_rowconfigure(0, weight=1)
chat_frame.grid_columnconfigure(0, weight=1)

chat_area = scrolledtext.ScrolledText(
    chat_frame,
    font=("Arial", 11),
    bg="white",
    fg="#1E293B",
    wrap=tk.WORD,
    padx=15,
    pady=15,
    relief=tk.FLAT,
    state=tk.DISABLED
)

chat_area.grid(row=0, column=0, sticky="nsew")

chat_area.tag_config(
    "user_name",
    foreground="#2563EB",
    justify="right",
    font=("Arial", 10, "bold")
)

chat_area.tag_config(
    "user_message",
    foreground="#1E293B",
    justify="right",
    rmargin=15
)

chat_area.tag_config(
    "bot_name",
    foreground="#15803D",
    justify="left",
    font=("Arial", 10, "bold")
)

chat_area.tag_config(
    "bot_message",
    foreground="#334155",
    justify="left",
    lmargin1=10
)

add_message("Hello! 👋 Welcome to CodeAlpha. How are you today?")


# ================= QUICK SUGGESTIONS =================

suggestion_frame = tk.Frame(root, bg="#F1F5F9")
suggestion_frame.grid(
    row=2,
    column=0,
    sticky="ew",
    padx=20,
    pady=5
)

tk.Label(
    suggestion_frame,
    text="QUICK SUGGESTIONS",
    font=("Arial", 9, "bold"),
    bg="#F1F5F9",
    fg="#64748B"
).pack(anchor="w", pady=(0, 7))

button_frame = tk.Frame(suggestion_frame, bg="#F1F5F9")
button_frame.pack(anchor="w")

for item in ["Hello", "How are you", "Tell me a joke", "Let's talk"]:
    tk.Button(
        button_frame,
        text=item,
        command=lambda value=item: send_message(custom_message=value),
        bg="#DBEAFE",
        fg="#1D4ED8",
        font=("Arial", 9),
        relief=tk.FLAT,
        padx=10,
        pady=7,
        cursor="hand2"
    ).pack(side=tk.LEFT, padx=(0, 6))


# ================= MESSAGE INPUT =================

input_frame = tk.Frame(root, bg="#F1F5F9")
input_frame.grid(
    row=3,
    column=0,
    sticky="ew",
    padx=20,
    pady=12
)

input_frame.grid_columnconfigure(0, weight=1)

message_entry = tk.Entry(
    input_frame,
    font=("Arial", 12),
    bg="white",
    fg="#172554",
    relief=tk.FLAT,
    insertbackground="#172554"
)

message_entry.grid(
    row=0,
    column=0,
    sticky="ew",
    ipady=13,
    padx=(0, 10)
)

message_entry.bind("<Return>", send_message)

send_button = tk.Button(
    input_frame,
    text="SEND ➤",
    command=send_message,
    bg="#2563EB",
    fg="white",
    font=("Arial", 10, "bold"),
    relief=tk.FLAT,
    padx=22,
    pady=11,
    cursor="hand2"
)

send_button.grid(row=0, column=1)


# ================= FOOTER =================

footer = tk.Frame(root, bg="#F1F5F9")
footer.grid(
    row=4,
    column=0,
    sticky="ew",
    padx=20,
    pady=(0, 15)
)

tk.Button(
    footer,
    text="Clear Chat",
    command=clear_chat,
    bg="#E2E8F0",
    fg="#334155",
    font=("Arial", 9, "bold"),
    relief=tk.FLAT,
    padx=15,
    pady=7,
    cursor="hand2"
).pack(side=tk.LEFT)

tk.Button(
    footer,
    text="Exit",
    command=exit_app,
    bg="#FEE2E2",
    fg="#B91C1C",
    font=("Arial", 9, "bold"),
    relief=tk.FLAT,
    padx=15,
    pady=7,
    cursor="hand2"
).pack(side=tk.RIGHT)


# ================= START APPLICATION =================

message_entry.focus_set()
root.mainloop()
