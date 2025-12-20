import nltk
#nltk.download('punkt_tab')
#ltk.download('stopwords')
#from nltk.tokenize import word_tokenize
#print(word_tokenize("Hello. how are you today?"))
import random
import wikipedia

# Existing keyword-response pairs
responses = {
    "hello": ["Hi there!", "Hello!", "Hey! How can I help you today?"],
    "hi": ["Hi!", "Hello there!", "Hey!"],
    "how are you": ["I'm doing great, thanks for asking!", 
                    "I'm fantastic! How about you?", 
                    "All systems operational and feeling chatty!"],
    "what is your name": ["I'm Grokky, your friendly chatbot!", 
                          "You can call me Grokky 😊"],
    "joke": ["Why don't scientists trust atoms? Because they make up everything!",
             "What do you call a fake noodle? An impasta!",
             "Why did the scarecrow win an award? He was outstanding in his field!"],
    "thanks": ["You're welcome!", "Happy to help!", "Anytime!"],
    "thank you": ["You're very welcome!", "Glad I could assist!"],
    "bye": ["Goodbye! Have a wonderful day!", 
            "See you later!", 
            "Bye! Come back soon!"],
    "goodbye": ["Goodbye!", "Take care!"]
}

def get_keyword_response(user_input):
    user_input = user_input.lower().strip()
    for key in responses:
        if key in user_input:
            return random.choice(responses[key])
    return None

def get_wikipedia_response(user_input):
    try:
        # Try to get a direct page summary (2 sentences for brevity)
        summary = wikipedia.summary(user_input, sentences=3)
        return f"Here's what I found on Wikipedia:\n{summary}"
    except wikipedia.exceptions.DisambiguationError as e:
        # If ambiguous, suggest top options
        options = e.options[:5]  # Top 5 suggestions
        return f"Your query is ambiguous. Did you mean one of these?\n" + "\n".join(f"- {opt}" for opt in options)
    except wikipedia.exceptions.PageError:
        # No exact page, try searching
        search_results = wikipedia.search(user_input, results=3)
        if search_results:
            return f"I couldn't find an exact match, but here are related topics:\n" + "\n".join(f"- {result}" for result in search_results)
        return None
    except Exception:
        return None

def get_response(user_input):
    # First check keywords
    keyword_resp = get_keyword_response(user_input)
    if keyword_resp:
        return keyword_resp
    
    # Then try Wikipedia for factual questions
    wiki_resp = get_wikipedia_response(user_input)
    if wiki_resp:
        return wiki_resp
    
    # Fallback for unknown
    return random.choice([
        "I'm not sure about that. Can you rephrase?",
        "Hmm, that's a tough one! Try asking something else.",
        "I didn't quite get that. What else can I help with?"
    ])

def greet():
    print("🤖 Hello! I'm smartbot, your upgraded smart chatbot.")
    print("I can chat, tell jokes, and answer general knowledge questions using Wikipedia!")
    print("Type 'bye' to exit.\n")

def main():
    greet()
    
    while True:
        user_input = input("You: ").strip()
        
        if not user_input:
            continue
            
        if user_input.lower() in ["bye", "goodbye", "exit", "quit"]:
            print(f"Grokky: {random.choice(responses.get('bye', ['Goodbye!']))}")
            break
        
        response = get_response(user_input)
        print(f"smartbot: {response}\n")

if __name__ == "__main__":
    main()

