import random

def chatbot_response(message):

    message = message.lower()

    if "hello" in message or "hi" in message:
        return "Hello! I am your AI chatbot."

    elif "how are you" in message:
        return "I am fine! Thanks for asking."

    elif "job" in message:
        return "Some popular jobs are AI Engineer, Data Scientist, Cyber Security Analyst, and Software Developer."

    elif "chart" in message or "sales" in message or "graph" in message:
        return "chart"

    elif "python" in message:
        return "Python is a popular programming language used in AI, cybersecurity, and web development."

    else:
        replies = [
            "Interesting question!",
            "Tell me more.",
            "I am still learning but I will try to help.",
            "That sounds interesting."
        ]
        return random.choice(replies)