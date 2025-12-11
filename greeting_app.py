# Greeting App by Sudharshan

def greet_user(name):
    print(f"Hello {name}, welcome to my GitHub program!")
    print("Hope you're having a great day!")
    print("Here are some cool messages for you:\n")

    messages = [
        "Keep learning, keep growing!",
        "You're doing awesome!",
        "Success is on the way!",
        "Stay positive and keep coding!",
        "Your hard work will pay off soon!"
    ]

    for msg in messages:
        print("- " + msg)

def main():
    print("=== Greeting Application ===")
    user_name = input("Enter your name: ")
    greet_user(user_name)

if __name__ == "__main__":
    main()
