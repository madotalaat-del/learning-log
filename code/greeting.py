def greet(name):
    print(f"Hello, {name}!")

name = input("What's your name? ").strip().title()
greet(name)