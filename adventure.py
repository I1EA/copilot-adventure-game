print("The Lost Door")
print("You wake in a dark corridor with a locked front door.")
print()

room = "corridor"
won = False
lost = False

while not won and not lost:
    print(f"You are in the {room}.")
    print()

    if room == "corridor":
        print("1. Open the left door")
        print("2. Open the right door")
        choice = input("> ")
        room = "kitchen" if choice == "1" else "library" if choice == "2" else "corridor"

    elif room == "kitchen":
        print("A guard blocks the exit.")
        print("1. Offer him a sandwich")
        print("2. Attack the guard")
        choice = input("> ")
        if choice == "1":
            print("The guard lets you pass.")
            room = "garden"
        elif choice == "2":
            print("The guard defeats you.")
            lost = True
        else:
            print("The guard growls.")

    elif room == "library":
        print("A glowing key rests on a pedestal.")
        print("1. Take the key")
        print("2. Leave the key")
        choice = input("> ")
        if choice == "1":
            print("The key opens the garden gate.")
            room = "garden"
        elif choice == "2":
            print("The door slams shut. You are trapped.")
            lost = True
        else:
            print("Choose one of the options.")

    elif room == "garden":
        print("The exit shines ahead.")
        print("1. Escape")
        print("2. Search the bushes")
        choice = input("> ")
        if choice == "1":
            won = True
        else:
            print("A hidden beast catches you.")
            lost = True

    print()

if won:
    print("You win! You escaped the lost house.")
else:
    print("You lose! The house keeps you forever.")























































