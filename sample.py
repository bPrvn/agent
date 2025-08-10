# sample.py
def greet(name: str) -> str:
    """Return a friendly greeting."""
    return f"Hello, {name}! Welcome to the project."

if __name__ == "__main__":
    user_name = input("Enter your name: ")
    print(greet(user_name))