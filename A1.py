import re, random
from colorama import Fore, init

init (autoreset=True)

destination = {"beaches" : ["Maldives", "Bora Bora", "Maui"],
               "mountains" : ["Swiss Alps", "Rocky Mountains", "Himalayas"],
               "cities" : ["Paris", "Tokyo", "New York"]}

jokes = ["Why didn't programmers like nature? It has too many bugs.",
         "Why do programmers prefer dark mode? Because light attracts bugs.", "Why do Java developers wear glasses? Because they don't see sharp."]

def normalize_input(text):
    return re.sub(r"\s+", " ", text.strip().lower())

def recommend():
    print (Fore.YELLOW + "TravelBot : What type of destination do you prefer? (beaches/mountains/cities)")
    input_preference = input(Fore.YELLOW + "You : ")
    preference = normalize_input(input_preference)

    if preference in destination:
        suggestion = random.choice(destination[preference])
        print (Fore.CYAN + f"TravelBot : How about {suggestion} (yes/no)?")
        answer = input(Fore.YELLOW + "You : ").lower()

        if answer == 'yes':
            print (Fore.GREEN + f"TravelBot : Great! {suggestion} is a fantastic choice!")
        elif answer == 'no':
            print (Fore.RED + "TravelBot : No worries! Let's find another option.")
            recommend()
        else:
            print (Fore.RED + "TravelBot: I'll suggest again.")
            recommend()

    else:
        print (Fore.RED + "TravelBot: I'll suggest again.")
        recommend()

def packing_tips():
    print (Fore.CYAN + "TravelBot: Where to?")
    location = normalize_input(input(Fore.YELLOW + "You : "))
    print (Fore.CYAN + "TravelBot: How many days?")
    days = input(Fore.YELLOW + "You : ")
    print (Fore.YELLOW + f"TravelBot: For a trip to {location} for {days} days, I recommend packing:")

    if "beach" in location:
        print (Fore.GREEN + "- Swimwear")
        print (Fore.GREEN + "- Sunscreen")
        print (Fore.GREEN + "- Flip-flops")
    elif "mountain" in location:
        print (Fore.GREEN + "- Hiking boots")
        print (Fore.GREEN + "- Warm clothing")
        print (Fore.GREEN + "- Rain jacket")
    elif "city" in location:
        print (Fore.GREEN + "- Comfortable walking shoes")
        print (Fore.GREEN + "- Casual outfits")
        print (Fore.GREEN + "- Travel guidebook")
    else:
        print (Fore.YELLOW + "TravelBot: I'll suggest again.")
        packing_tips()

def tell_joke():
    print (Fore.YELLOW + f"TravelBot: {random.choice(jokes)}")

def show_help():
    print (Fore.MAGENTA + "\nI can:")
    print (Fore.GREEN + "- Suggest travel spots (say 'recommendation')")
    print (Fore.GREEN + "- Provide packing tips (say 'packing tips')")
    print (Fore.GREEN + "- Tell a joke (say 'joke')")
    print (Fore.CYAN + "Type 'exit' or 'bye' to end the chat.")

def chat():
    print (Fore.CYAN + "Welcome to TravelBot! How can I assist you today?")
    name = input(Fore.YELLOW + "You (name) : ")
    print (Fore.CYAN + f"TravelBot: Nice to meet you, {name}!")

    show_help()

    while True:
        user_input = input(Fore.YELLOW + f"{name} : ")
        user_input = normalize_input(user_input)

        if user_input in ['exit', 'bye']:
            print (Fore.MAGENTA + "TravelBot: Safe travels! Goodbye!")
            break

        elif 'recommendation' in user_input or 'suggest' in user_input:
            recommend()

        elif 'packing tips' in user_input or 'packing' in user_input:
            packing_tips()

        elif 'joke' in user_input or 'funny' in user_input:
            tell_joke()

        else:
            print (Fore.RED + "TravelBot: I'm not sure how to help with that. Please try again.")
            show_help()

if __name__ == "__main__":
    chat()






