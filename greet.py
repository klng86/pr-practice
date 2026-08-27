import sys


def greet(name):
    return f"Hello, {name}! Welcome to the pr-practice repo."


if __name__ == "__main__":
    name = sys.argv[1] if len(sys.argv) > 1 else "friend"
    print(greet(name))
