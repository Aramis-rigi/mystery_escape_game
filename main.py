def show_intro():
    print("==============================")
    print(" MYSTERY ESCAPE GAME")
    print("==============================")
    print()
    print("You wake up in a locked room.")
    print("You need to find a way to escape.")


def play_room():
    has_key = False

    while True:
        print()
        print("What do you want to do?")
        print("1. Check the door")
        print("2. Look under the table")
        print("3. Look at the window")
        print("4. Get a hint")

        choice = input("Choose 1, 2, 3, or 4: ")

        if choice == "1":
            if has_key:
                print()
                print("You use the key.")
                print("The door opens!")
                print("Congratulations! You escaped!")

                return
            else:
                print()
                print("The door is locked.")

        elif choice == "2":
            if has_key:
                print()
                print("There is nothing else under the table.")
            else:
                print()
                print("You found a small key!")
                has_key = True

        elif choice == "3":
            print()
            print("The window is too high to reach.")

        elif choice == "4":
            if has_key:
                print("-----------------------------------")
                print("Hint: You already have the key!")
                print("Try using it on the door.")
                print("-----------------------------------")
            else:
                print("----------------------------------")
                print("Hint: Look carefully around the room.")
                print("Something might be hidden under the table.")
                print("-----------------------------------")

        else:
            print()
            print("Invalid choice! Please choose 1, 2, 3, or 4.")


def main():
    show_intro()
    play_room()


main()

