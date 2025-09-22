import random

# Step 1: Input number of pencils
while True:
    pencils = input("How many pencils would you like to use:\n")
    if not pencils.isdigit():
        print("The number of pencils should be numeric")
    elif int(pencils) == 0:
        print("The number of pencils should be positive")
    else:
        pencils = int(pencils)
        break

# Step 2: Choose first player
players = ["John", "Jack"]
while True:
    first = input("Who will be the first (John, Jack):\n")
    if first not in players:
        print("Choose between 'John' and 'Jack'")
    else:
        break

current = first

# Step 3: Game loop
while pencils > 0:
    print('|' * pencils)
    print(f"{current}'s turn:")

    if current == "Jack":
        # Bot strategy
        if pencils % 4 == 0:
            move = 3
        elif pencils % 4 == 3:
            move = 2
        elif pencils % 4 == 2:
            move = 1
        else:
            move = random.choice([1, 2, 3]) if pencils >= 3 else (
                random.choice([1, 2]) if pencils == 2 else 1
            )
        print(move)
    else:
        # User input
        while True:
            move = input()
            if move not in ['1', '2', '3']:
                print("Possible values: '1', '2' or '3'")
            elif int(move) > pencils:
                print("Too many pencils were taken")
            else:
                move = int(move)
                break

    pencils -= move
    if pencils == 0:
        winner = "Jack" if current == "John" else "John"
        print(f"{winner} won!")
        break

    # Switch player
    current = "Jack" if current == "John" else "John"
