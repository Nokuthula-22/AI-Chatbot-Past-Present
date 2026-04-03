import re

def get_eliza_response(user_input: str) -> str:
    rules = [
        (r'hello', "Hello! How are you today?"),
        (r'my name is (.*)', "Nice to meet you, %s."),
        (r'i feel (.*)', "Why do you feel %s?"),
        (r'i am (.*)', "How long have you been %s?"),
        (r'because (.*)', "Is that the real reason?"),
        (r'my mother is (.*)', "Tell me more about your mother."),
        (r'i need (.*)', "Why do you need %s?"),
        (r'i am tired', "Rest is important. Have you been sleeping well?"),
        (r'quit', "Goodbye! Take care.")
    ]
    
    for pattern, response in rules:
        match = re.match(pattern, user_input.lower())
        if match:
            return response % match.groups()[0] if "%s" in response else response
    return "Tell me more..."

if __name__ == "__main__":
    print("ELIZA Chatbot")
    print("Type 'quit' to stop.\n")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "quit":
            print("ELIZA: Goodbye!")
            break
        print("ELIZA:", get_eliza_response(user_input))
